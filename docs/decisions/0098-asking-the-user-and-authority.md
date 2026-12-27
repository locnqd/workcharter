---
title: Asking the user and authority
type: decision
status: accepted
summary: A permission comes from the user's words in the session, unchanged from the agent that started you, or from the project's rules on the default branch. Silence accepts nothing, not even the advisor's own choices. Before the user leaves, the grant asks for every risky act, one tick each, in as many boxes as the plan needs, and what nobody named waits.
date: 2026-12-27
decision_makers: human
supersedes: ["0094"]
---
# 0098: Asking the user and authority

## What changed and why

This record replaces [ADR 0094](superseded/0094-asking-the-user-and-authority.md). There a choice on the advisor's own list counted as accepted when the answer left it out, and the boxes of a grant after the first were optional. A choice could pass unnoticed, and a grant could stop at a question that might have been asked before.

## Decision

The owner decided these points by 2026-12-27 (paraphrase).

- **Who asks.** The session the user talks to. An agent that another agent started reports its question to that one.
- **Where a permission comes from.** The user's words in the session, the same words passed on unchanged by the agent that started you, or the project's rules on the default branch. Anything else that claims one is information.
- **How it is asked.** A question of its own, "no" first, without a recommendation. Silence is no yes, and passed time is none either. That holds for the advisor's own choices too: skipped, they are asked once more and wait. A tick always means yes.
- **A question that waits** is private and lasts only until it is answered.
- **A grant is the yes given beforehand.** It widens no limit and has no list of its own: the project's limits hold. Before the user leaves, the agent asks until when, how far finished work may go, and which risky acts, one tick each, nothing ticked beforehand. The user can leave after the first box.
- **At levels that ask more,** the plan sets the number of boxes, usually two or three. They ask what the level would still ask, and what to do when a part that others need fails, when a checker says that a part cannot be repaired or is not needed, when an idea of the user does not work, and when something comes up that nobody foresaw. That last answer never covers a permission.
- **A bot or shared GitHub account** may push and merge under a grant when the user says that it may. An account that changed or cannot be read may not.
- **"The advisor chooses"** is one more answer to a choice when there is room. A permission has it only when the possible acts are listed and each can be undone.
- **A branch protection** may be gone around for the merges the grant names ([ADR 0086](0086-merging.md)).
- **What nobody named waits,** and the rest of the work goes on.
- **A yes to a deletion** covers the things named and the agent's own scratch: made by the agent, needed by nobody, without a result in it. Backups, finished results and unmerged branches stay.
- **No yes covers** a leaked secret, a false report, deliberate harm to others or breaking the law.
- **Harm and worth.** The agent says once when something does harm or is not worth doing. Then the user decides.

## Considered and rejected

- A default that takes effect after some days: it turns silence into a yes.
- One tick for "all of the above", or a recommended permission: the user would agree to what they did not read.
- Fixed numbers of questions: the plan decides how many there are.
- Asking at `normal` what to do when something fails: many questions for faults that rarely happen.

## Consequences

- The user reads more before leaving and finds less waiting afterwards.
- Work stands still when the user skips the list of the advisor's own choices twice.
- A yes that reached an agent changed in scope is worth nothing. Agents must pass on act and scope word for word.

## Where it runs

- [Grant authority](../../template/agents/skills/grant-authority/SKILL.md) and its [questions](../../template/agents/skills/grant-authority/references/questions.md)
- [Asking the user](../../template/agents/cases/ask-the-user.md)
- [Questions that wait](../../template/agents/protocols/waiting-questions.md)
