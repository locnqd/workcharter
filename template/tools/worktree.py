#!/usr/bin/env python3
"""Manage isolated sibling git worktrees for parallel agent work items.

Usage:
  python3 tools/worktree.py create <item-id-or-unique-fragment> [--path DIR]
  python3 tools/worktree.py remove <item-id-or-unique-fragment> [--force]
  python3 tools/worktree.py list

Creates a sibling worktree at ../<repo>-<item-id> on branch item/<item-id> so parallel
building agents never share a working directory or step on each other's index. When the
first worktree is created and the folder that holds the clone also holds other git repos, it
prints one warning (it never blocks): the owner should keep the project in its own folder,
<name>/<name>, so its worktrees stay together.

`remove` deletes nothing. It moves the whole folder to ../<repo>-removed/ in one `git worktree move` and says where
it is. Its branch stays checked out there, and `question.py list` still finds the questions that wait in it.
How to bring a folder back or delete it for good: "Worktrees" in docs/dev/reference/commands.md.
"""
from __future__ import annotations

import argparse
import contextlib
import shlex
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import question  # noqa: E402
from _lib import file_lock, find_item, read_fm, repo_root, worktree_entries  # noqa: E402

PAGE = '"Worktrees" in docs/dev/reference/commands.md'


def _git(root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", "-C", str(root), *args],
        capture_output=True, text=True, timeout=60,
    )


def default_wt_path(root: Path, item_id: str) -> Path:
    return root.parent / f"{root.name}-{item_id}"


def branch_name(item_id: str) -> str:
    return f"item/{item_id}"


def branch_exists(root: Path, item_id: str) -> bool:
    return _git(root, "rev-parse", "--verify", f"refs/heads/{branch_name(item_id)}").returncode == 0


def registered_worktree(root: Path, item_id: str) -> Path | None:
    """Return the worktree currently checked out on item/<id>, wherever it lives."""
    wanted = f"refs/heads/{branch_name(item_id)}"
    for entry in worktree_entries(root):
        if entry.get("branch") == wanted:
            return Path(entry["worktree"]).resolve()
    return None


def waiting_place(root: Path, wt_path: Path) -> Path:
    """Where removed worktrees wait: beside the worktree, so normally on its disk. In it, each has a folder of its own."""
    name = f"{Path(worktree_entries(root)[0]['worktree']).name}-removed"
    around = wt_path.parent.parent
    return around if around.name == name else wt_path.parent / name


def _whose(folder: Path) -> tuple[Path | None, str]:
    """The repository of a folder and the branch checked out there, as Git says it, or (None, "") when it cannot."""
    res = _git(folder, "rev-parse", "--git-common-dir", "--symbolic-full-name", "HEAD")
    lines = res.stdout.splitlines()
    return ((folder / lines[0]).resolve(), lines[1]) if res.returncode == 0 and len(lines) == 2 else (None, "")


def _lost(root: Path, item_id: str, *places: Path) -> str:
    """What to do about a folder that a cut-off removal may have left, or nothing. Its name does not say whose it is."""
    ours = _whose(root)[0]
    for folder in (found.parent for place in places for found in place.glob(f"{item_id}.*/*/.git")):
        owner, branch = _whose(folder)
        if owner == ours and branch == f"refs/heads/{branch_name(item_id)}":
            return (f"{folder} holds it, but Git does not list it there. Run this before any `git gc` or `git worktree prune`, which "
                    f"make Git forget its staged work: {shlex.join(['git', '-C', str(root), 'worktree', 'repair', str(folder)])}")
        if owner in (None, ours):  # not surely another repository's
            return f"{folder} may hold it, but Git does not confirm that. Look whose it is before you change anything there"
    return ""


def _gone(root: Path, item_id: str, wt_path: Path) -> str:
    """Why a registered worktree is not in use any more, or nothing."""
    place = waiting_place(root, wt_path)
    try:
        wt_path.stat()
    except FileNotFoundError:
        return f"{wt_path} is not there. " + (_lost(root, item_id, place) or "Look where it went. Only if you deleted it yourself, let Git "
                                              f"forget it: {shlex.join(['git', '-C', str(root), 'worktree', 'remove', str(wt_path)])}")
    except OSError as exc:
        return f"{wt_path} cannot be read: {exc}"
    return f"{wt_path} was removed before and waits there; to move it back, see {PAGE}" if place in wt_path.parents else ""


def crowded_parent(root: Path) -> int:
    """Count the other git repos in the folder that holds the clone, until the clone has a worktree.

    Returns 0 once the clone has any worktree: moving the clone then breaks it, so the advice would be
    wrong, and repeating it on every create would only cost the agent tokens. The clone itself does not
    count. Any trouble reading the folder counts as none: the warning is a courtesy and must never stop
    a worktree from being created."""
    try:
        me = root.resolve()
        if {Path(e["worktree"]).resolve() for e in worktree_entries(root)} - {me}:
            return 0
        count = 0
        for child in root.parent.iterdir():
            if child.is_dir() and (child / ".git").exists() and child.resolve() != me:
                count += 1
        return count
    except (OSError, RuntimeError):
        return 0


def _warn_if_crowded(root: Path) -> None:
    others = crowded_parent(root)
    if others:
        print(
            f"warning: {root.parent} also holds {others} other git repo{'' if others == 1 else 's'}, "
            f"so this worktree will sit among them. Tell the owner: the project belongs in a folder of its own "
            f"({root.name}/{root.name}); do not move the clone yourself",
            file=sys.stderr,
        )


def _resolve_item(root: Path, query: str) -> tuple[str, Path]:
    """Find an item in the main checkout or, failing that, in a registered worktree."""
    try:
        item = find_item(root, query)
        return item.id, item.record
    except LookupError as original:
        prefix = "refs/heads/item/"
        matches: list[tuple[str, Path]] = []
        for entry in worktree_entries(root):
            ref = entry.get("branch", "")
            if not ref.startswith(prefix):
                continue
            item_id = ref[len(prefix):]
            if item_id == query or query in item_id:
                matches.append((item_id, Path(entry["worktree"]).resolve()))
        exact = [m for m in matches if m[0] == query]
        candidates = exact or matches
        if len(candidates) > 1:
            raise LookupError("'" + query + "' is ambiguous: " + ", ".join(i for i, _ in candidates)) from original
        if not candidates:
            raise original
        item_id, wt_path = candidates[0]
        items = wt_path / "work" / "items"
        record = items / item_id / "brief.md"
        if not record.exists() and (items / f"{item_id}.md").exists():
            record = items / f"{item_id}.md"
        return item_id, record


def create_for_id(root: Path, item_id: str, custom_path: str | None = None) -> Path:
    wt_path = Path(custom_path).resolve() if custom_path else default_wt_path(root, item_id)
    if wt_path == root or root in wt_path.parents:
        raise ValueError("worktree path must be outside the repository root (prefer a sibling folder)")
    known = registered_worktree(root, item_id)
    if known is not None:
        raise ValueError(_gone(root, item_id, known) or f"{item_id} already has a worktree: {known}")
    lost = _lost(root, item_id, waiting_place(root, wt_path), waiting_place(root, default_wt_path(root, item_id)))
    if lost:
        raise ValueError(f"no new worktree for {item_id}: {lost}")
    if custom_path is None:  # an explicit --path is the person's own choice of place
        _warn_if_crowded(root)
    branch = branch_name(item_id)
    if branch_exists(root, item_id):
        res = _git(root, "worktree", "add", str(wt_path), branch)
    else:
        res = _git(root, "worktree", "add", str(wt_path), "-b", branch)
    if res.returncode != 0:
        raise RuntimeError(res.stderr.strip() or res.stdout.strip() or "git worktree add failed")
    return wt_path


def create(root: Path, query: str, custom_path: str | None = None) -> Path:
    return create_for_id(root, _resolve_item(root, query)[0], custom_path)


def discard(root: Path, item_id: str) -> None:
    """Remove a worktree and branch created for an item that was never written. Best effort."""
    wt_path = registered_worktree(root, item_id)
    if wt_path is not None:
        _git(root, "worktree", "remove", "--force", str(wt_path))
    if branch_exists(root, item_id):
        _git(root, "branch", "-D", branch_name(item_id))


def remove(root: Path, query: str, force: bool = False) -> str:
    item_id, record = _resolve_item(root, query)
    with file_lock(question._checkouts(root)[1] or root, "worktree-remove"):
        return _move_away(root, item_id, record, force)


def _move_away(root: Path, item_id: str, record: Path, force: bool) -> str:
    wt_path = registered_worktree(root, item_id)
    if wt_path is None:
        raise ValueError(f"no registered worktree for branch {branch_name(item_id)}. "
                         f"{_lost(root, item_id, waiting_place(root, default_wt_path(root, item_id)))}".rstrip())
    trees = [Path(e["worktree"]).resolve() for e in worktree_entries(root)]
    main, place = trees[0], waiting_place(root, wt_path)
    inside = [str(p) for p in trees if wt_path in p.parents]
    status = str(read_fm(record).get("status") or "") if record.exists() else ""
    why = (f"{wt_path} is the main checkout" if wt_path == main else _gone(root, item_id, wt_path) or
           (f"another worktree lies inside it, {inside[0]}; `git worktree move` takes that one out" if inside else "") or
           (f"{place} is a link or a checkout, so nothing can wait there" if place.is_symlink() or (place / ".git").exists() else ""))
    if not why and not force and status not in ("done", "canceled"):  # the second from an earlier version
        why = f"{item_id} is '{status}'; only a done item should have its worktree removed (pass --force to override)"
    if why:
        raise ValueError(f"nothing removed: {why}")
    if not force:
        res = _git(wt_path, "--no-optional-locks", "status", "--porcelain", "--untracked-files=normal")
        if res.returncode != 0 or res.stdout:
            raise ValueError(f"nothing removed: {wt_path} holds work that is not committed. Commit it, or pass --force to move it "
                             f"along\n{res.stderr or res.stdout}".rstrip())
    queue = wt_path / (question._git(root, "rev-parse", "--show-prefix") or "") / question.QUEUE_FILE
    made = []  # what this run made, and may take away again
    try:
        waiting = len(question._read(queue.parents[1]))
        with contextlib.suppress(FileExistsError):
            place.mkdir()
            made.append(place)
        made.insert(0, Path(tempfile.mkdtemp(prefix=f"{item_id}.", dir=place)))  # new, so nothing can be in the way
    except (OSError, ValueError) as exc:
        raise ValueError(f"nothing removed: {place} or {queue} cannot be used: {exc}") from exc
    target = made[0] / wt_path.name
    repair = shlex.join(["git", "-C", str(main), "worktree", "repair", str(target)])
    print(f"moving {wt_path} to {target}\nif this is cut off, run this before any `git gc` or `git worktree prune`: {repair}", flush=True)
    # No timeout: it could cut the move off. No force: Git itself refuses what is locked or cannot move.
    res = subprocess.run(["git", "-C", str(main), "worktree", "move", str(wt_path), str(target)], capture_output=True, text=True)
    said = res.stderr.strip() or f"git worktree move ended with exit code {res.returncode}"
    if not target.exists():
        for folder in made:
            with contextlib.suppress(OSError):  # only an empty one goes
                folder.rmdir()
        raise RuntimeError(f"nothing removed, {wt_path} is where it was: {said}" if wt_path.exists() else
                           f"{wt_path} is gone, and this run did not move it: {said}")
    known = None
    with contextlib.suppress(OSError, RuntimeError, subprocess.SubprocessError):
        known = registered_worktree(main, item_id)
    if res.returncode != 0 or known != target.resolve():
        raise RuntimeError(f"{wt_path} moved to {target} with every file, but Git did not fully record that: {said}\n"
                           f"Clear the cause, then run: {repair}\nDo not run `git gc` or `git worktree prune` before: they make Git forget the staged work there")
    questions = f"\nquestions that wait there: {waiting}; run `python3 tools/question.py list` next" if waiting else ""
    return (f"moved {wt_path} to {target}; nothing was deleted, and branch {branch_name(item_id)} stays checked out there{questions}\n"
            f"to move it back or delete it for good, see {PAGE}")


def list_worktrees(root: Path) -> str:
    res = _git(root, "worktree", "list")
    if res.returncode != 0:
        raise RuntimeError(res.stderr.strip() or "git worktree list failed")
    return res.stdout.strip()


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p_create = sub.add_parser("create", help="create a sibling worktree for a work item")
    p_create.add_argument("item")
    p_create.add_argument("--path", help="custom worktree path (default: ../<repo>-<item-id>)")

    p_remove = sub.add_parser("remove", help="move a work item's worktree to ../<repo>-removed/")
    p_remove.add_argument("item")
    p_remove.add_argument("--force", action="store_true", help="also when the item is not done or has uncommitted changes, which move along")

    sub.add_parser("list", help="list active git worktrees")

    args = ap.parse_args(argv)
    root = repo_root()
    try:
        if args.cmd == "create":
            print(create(root, args.item, args.path))
        elif args.cmd == "remove":
            print(remove(root, args.item, args.force))
        else:
            print(list_worktrees(root))
    except (ValueError, LookupError, OSError, RuntimeError, subprocess.SubprocessError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
