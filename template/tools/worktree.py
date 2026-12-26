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

`remove` deletes no file. It first moves the questions that wait in that worktree's work/HUMAN.md to the main
checkout, then moves the whole folder in one step to ../<repo>-removed/ and says where it is. Git still knows
the folder there, so its commits and staged work stay reachable; only its branch is let go, and deleted when
it is merged. When the folder cannot be moved, it stays as it is, also with --force.
To empty that place, a person looks through a folder in it and then runs, for that folder,
`git worktree remove --force <folder>`. That deletes it for good, with every private file and every commit
that only it held.
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import question  # noqa: E402
from _lib import file_lock, find_item, read_fm, repo_root, worktree_entries  # noqa: E402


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
    item = find_item(root, query)
    return create_for_id(root, item.id, custom_path)


def removed_path(entries: list[dict[str, str]], name: str) -> Path:
    """A free place for a removed worktree, beside the main checkout. A path that Git still knows is not free."""
    main = Path(entries[0]["worktree"]).resolve()
    place = main.parent / f"{main.name}-removed"
    known = {e["worktree"] for e in entries}
    target, number = place / name, 1
    while os.path.lexists(target) or str(target) in known:
        number += 1
        target = place / f"{name}-{number}"
    return target


def _refuse_unmovable(entries: list[dict[str, str]], wt_path: Path, target: Path) -> None:
    """Raise when the folder cannot be moved in one step. Runs before anything is changed."""
    main = Path(entries[0]["worktree"]).resolve()
    if wt_path == main:
        raise ValueError(f"nothing removed: {wt_path} is the main checkout")
    for entry in entries:
        path = Path(entry["worktree"]).resolve()
        if path == wt_path and "locked" in entry:
            raise ValueError(f"nothing removed: {wt_path} is locked {entry['locked']}".rstrip() + "; `git worktree unlock` lifts that")
        if wt_path in path.parents:
            raise ValueError(f"nothing removed: another worktree lies inside it, {path}")
    if not (wt_path / ".git").is_file():
        raise ValueError(f"nothing removed: {wt_path} is not there or is no worktree. If a removal was cut off, the folder is in "
                         f"{target.parent}: run `git worktree repair <folder>` with it and remove again. Do not run "
                         "`git worktree prune` before")
    place = target.parent if target.parent.exists() else main.parent
    if place.stat().st_dev != wt_path.stat().st_dev:
        raise ValueError(f"nothing removed: {wt_path} is on another disk than {place}, so it cannot be moved there in one step")
    for folder in (wt_path, wt_path.parent, place):
        if not os.access(folder, os.W_OK | os.X_OK):
            raise ValueError(f"nothing removed: no permission to change {folder}")
    res = _git(wt_path, "ls-files", "--stage", "-z")
    if res.returncode != 0:
        raise ValueError(f"nothing removed: {res.stderr.strip()}")
    for line in res.stdout.split("\0"):
        info, _, rel = line.partition("\t")
        if info.startswith("160000 ") and os.path.lexists(wt_path / rel / ".git"):
            raise ValueError(f"nothing removed: {wt_path / rel} is a submodule, and Git cannot move a worktree that holds one")


def discard(root: Path, item_id: str) -> None:
    """Remove a worktree and branch created for an item that was never written. Best effort."""
    wt_path = registered_worktree(root, item_id)
    if wt_path is not None:
        _git(root, "worktree", "remove", "--force", str(wt_path))
    if branch_exists(root, item_id):
        _git(root, "branch", "-D", branch_name(item_id))


def remove(root: Path, query: str, force: bool = False) -> str:
    item_id, record = _resolve_item(root, query)
    status = str(read_fm(record).get("status") or "") if record.exists() else ""
    if not force and status not in ("done", "canceled"):  # the second from an earlier version
        raise ValueError(f"{item_id} is '{status}'; only a done item should have its worktree removed (pass --force to override)")
    with file_lock(question._checkouts(root)[1] or root, "worktree-remove"):
        return _move_away(root, item_id, force)


def _move_away(root: Path, item_id: str, force: bool) -> str:
    branch = branch_name(item_id)
    wt_path = registered_worktree(root, item_id)
    if wt_path is None:
        raise ValueError(f"no registered worktree for branch {branch}")
    entries = worktree_entries(root)
    main = Path(entries[0]["worktree"])  # `root` may be the folder that goes
    target = removed_path(entries, wt_path.name)
    _refuse_unmovable(entries, wt_path, target)
    if not force:
        res = _git(wt_path, "--no-optional-locks", "status", "--porcelain")
        if res.returncode != 0 or res.stdout:
            raise ValueError(f"nothing removed: {wt_path} holds work that is not committed. Commit it, or pass --force to move it "
                             f"away with the folder\n{res.stderr or res.stdout}".rstrip())
    question.rescue(root, wt_path)
    target.parent.mkdir(exist_ok=True)
    res = _git(main, "worktree", "move", str(wt_path), str(target))
    if res.returncode != 0:
        where = f"{wt_path} is still there" if wt_path.exists() else f"look for the folder in {target.parent}"
        raise RuntimeError(f"not removed, {where}; any waiting questions are in the main checkout now: {res.stderr.strip()}")
    result = f"moved worktree {wt_path} to {target}, with everything in it; nothing was deleted"
    # Let the branch go, so that it can be deleted or checked out again. Files and staged work stay as they are.
    res = _git(target, "update-ref", "--no-deref", "HEAD", "HEAD")
    if res.returncode != 0:
        return f"{result}; branch {branch} is still checked out there: {res.stderr.strip()}"
    if _git(main, "branch", "-d", branch).returncode == 0:
        return f"{result}; deleted the merged branch {branch}"
    return f"{result}; branch {branch} kept because it is not merged (merge it, then run: git branch -D {branch})"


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

    p_remove = sub.add_parser("remove", help="move a work item's sibling worktree to ../<repo>-removed/")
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
