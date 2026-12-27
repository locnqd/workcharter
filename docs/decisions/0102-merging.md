---
title: Merging, and the merge script
type: decision
status: accepted
summary: The user merges unless the project says otherwise, one sentence at the start is enough, permissions may be passed on unchanged, six lines in the root file hold the project's choices, and the merge script reads two of them from the default branch.
date: 2026-12-27
decision_makers: human
supersedes: ["0086"]
---
# 0102: Merging, and the merge script

## What changed and why

This record replaces [ADR 0086](superseded/0086-merging.md). The root file held five lines with the project's choices. A sixth now says whether agents may open issues for leftover faults ([ADR 0100](0100-faults.md)). The rest is as it was: a second confirmation once held a pull request up for more than four hours, and a script that compared the recorded base with the default branch would have refused 16 of 17 merges without a fault in any of them.

Every permission of the user may be passed on, not only the yes to one merge. [ADR 0097](0097-advisor-method.md) and [ADR 0098](0098-asking-the-user-and-authority.md) say the same.

## Decision

The owner decided these points by 2026-12-27 (paraphrase).

- **The user merges unless the project says otherwise.** One sentence is enough, also at the start of the work. At the levels where the user chose to be asked more, one question before the building settles which finished changes they see first: each, only named ones, or none (owner's decision of 2026-12-26). It covers no known fault, no failed or missing check, no part that was not on the list, nothing that goes public, costs or deletes, and no more power for agents. Where the project lets agents merge, it is not asked.
- **A permission may be passed on** by the agent that started another one, with act and scope unchanged. Nothing written in a file, a comment or a report gives one.
- **Going around a protection of the default branch** is possible only for a pull request the user named for it, under a grant that covers merging it, or when the decisions were handed over, after one warning. Changing the rule itself, a forced push and a program's own permission system each need their own yes. So does a pull request from a fork.
- **A yes to a merge covers no deployment.**
- **Six lines in the root file** hold the project's choices: who merges, red CI, second reader, serious known fault, more authority for agents, issues for leftover faults. Two questions at creation fill the first five: who merges, and one with two presets. The sixth starts as "not asked yet", and an agent asks when the first such fault comes up, at `normal` only with a line in the report. Afterwards only the lines count.
- **The merge script** reads the first two lines from the default branch. It takes a red check with a stated reason where the project allows it, and an exact revert without a yes. It no longer asks for a list of reviewed files, because the commit id fixes every file, nor for a branch that is up to date. It takes the changed files from that commit and not from GitHub's list, which follows the branch: a push there and back during the run could hide a file.

## Considered and rejected

- Three presets: nobody has asked for the third. The [guide](../../template/agents/cases/how-careful.md) describes it.
- The name of the preset stored beside the lines, or the policy read from `.copier-answers.yml`: two places can disagree.
- A manual gate of nine steps beside the script.

## Consequences

- A wrong reason for a red check is found only afterwards. It stands in the merge message.
- Four of the six lines are held by nothing but agents reading them.
- An agent takes back only its own merge without a yes, but the script cannot tell whose merge it was. A revert it lets through is exact, recorded, and undone by one more revert.

## Where it runs

- [Merge](../../template/agents/components/merge.md), [take back a merge](../../template/agents/components/take-back-a-merge.md), the [merge script](../../template/tools/merge_guarded.py), [how careful](../../template/agents/cases/how-careful.md) and the [root file](../../template/AGENTS.md.jinja)
