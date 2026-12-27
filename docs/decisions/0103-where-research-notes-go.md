---
title: Where research notes go
type: decision
status: accepted
summary: A project's own place comes first. Without one, and for somebody's own note in a shared repository, the note stays private in a folder of its own that Git ignores, and one question afterwards settles whether it goes into Git.
date: 2026-12-27
decision_makers: human
---
# 0103: Where research notes go

## What changed and why

The skill wrote into the project's research folder, or else into the folder it stood in. A stray note could reach a pull request, and in a repository of many people nothing told the team's research from somebody's own. Folder frames for new projects leave research out, because there are too many kinds, so the skill says itself where a note goes.

## Decision

The owner decided these points on 2026-12-27 (paraphrase).

- **The project's place and form come first.**
- **No place:** `research/SHORT_NAME/` in the main worktree, under a name that Git has never held, with a `.gitignore` of its own that is checked before the note is written. Nobody is asked before. Such folders never count as the project's place.
- **A repository that others read:** a note for the team or about the project goes to the project's place. Somebody's own note, or one that cannot be told apart, stays private as above.
- **One question afterwards:** keep it private, put it into Git, or, in a project of one person, always do so. "Keep it private" comes first, so that nobody lets a note out by habit.
- **Form:** a small question is one `README.md`; many findings or sources add `findings.md` and `sources.md`.
- Files of numbers, reports of a company and decisions have places of their own.

## Considered and rejected

- Outside the project, in a folder of the user: safest against a leak into Git or a build. It is hard to find, and an agent in a sandbox often cannot write there. Two of four models asked preferred it.
- Always asking first: a beginner cannot answer it yet, and a background agent has nobody to ask.
- Asking first only at the higher levels of the advisor: at that moment nobody knows what the note will hold.
- Deciding by the number of people: somebody's only repository may be public.
- One ignore line for all of `research/`: a yes to one note would let out every other.

## Consequences

- A private note has no history and no copy. `git clean -x` deletes it, a branch that later brings the same path overwrites it, and a container takes it along when it ends. So the answer always stands in the reply, and the question says that there is no copy.
- An owner whose repository is about research pays one yes.
- A build that copies the whole folder can still take a private note along.

## Where it runs

- [Where a note goes](../../template/agents/skills/research-question/references/where-a-note-goes.md) and [research](../../template/agents/skills/research-question/SKILL.md)
