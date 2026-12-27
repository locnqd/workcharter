---
title: Faults and when patching stops
type: decision
status: superseded
summary: Only a real fault stops a merge. It comes with when it is closed, whether the part is needed and whether it can be solved. A confirmed "no", or a second round with a real fault, ends the patching, and the level says who picks the way on. The user may accept a known fault, a serious one with a yes that names it.
date: 2026-12-27
decision_makers: human
supersedes: ["0085"]
superseded_by: ["0104"]
---
# 0100: Faults and when patching stops

## What changed and why

This record replaces [ADR 0085](0085-faults.md). A verdict said that something was wrong, but not whether it could be repaired at all or whether anybody needed that part. A builder could take a reviewer's suggestion as an order, and a user could hear of a fault too late to see that their own idea was the problem. The figures behind the stop rule move here from the page on faults.

## Decision

The owner decided these points by 2026-12-27 (paraphrase).

- **Only a real fault stops a merge.** Missing paperwork, wording, length and a part that seems superfluous do not.
- **What comes with it:** when it counts as closed; whether the smallest part it sits in is needed for what was asked; whether it can be solved while that part stays. "Cannot" means by nobody, or only at a cost out of proportion. An approach that falls short, while another could work, is no "cannot".
- **A "no" lowers no fault and removes nothing.** A Tier 2 reviewer's counts as confirmed. An ordinary reviewer's is confirmed once, by a fresh session of a strong model or by the user.
- **A suggested repair** is optional and one candidate among others. The builder looks for the cause, takes away before adding, and never drops what the user asked for. A security review owes a direction, where to refuse and what must hold, or says that it sees none and what it looked at; the hole is reported first either way. A finished patch is not asked for: whoever broke in knows one path, and closing needs all of them.
- **The lead passes faults on word for word** and marks its own idea as a suggestion. From `thorough` on, the user hears at once what a review found, while the work goes on.
- **A finding that rests on a wilful misreading** counts as nothing, once its reviewer withdraws it or a second reader agrees. It never covers a limit or something shown with a run.
- **A quality level** moves the line between fixing and noting. It never moves a limit. At `polished` only the user, or the advisor where it decides, may drop a remark.
- **After two reviews** with a real fault, a fresh session says whether the approach is right. Whether the idea is worth it, the user decides. Then another approach and one more review.
- **Who picks the way on** after that, or after a confirmed "no": at `normal` whoever leads, who may change the approach, split a part off or note a limit, and asks before the user gets less than they asked for or loses a part. Under a grant or in handed-over work the agreed plan or the user's own words may settle that instead; at `thorough` the lead for the technical way, the user for "not needed" and for less than promised; at `hardcore` the user, all faults of one review together; at `extreme` the same, after a fresh session tried to refute each "no" and the faults were held against the plan. While the user is away, such a part waits as a draft with its question unless the grant covers it, nothing is merged in its place as if it were whole, and the rest goes on. When to ask at `normal`, and this waiting, are the lead agent's decision, not the owner's. Ordinary faults are repaired without a question at every level.
- **Faults left over** go into the report. A line in the project's limits ([ADR 0102](../0102-merging.md)) says whether agents may also open issues for them: ordinary ones only, at most three at a time, never security or lost data. In somebody else's repository each one is asked, with its text. It starts unanswered, and an agent asks when the first one comes up; at `normal` it only offers it in the report. In this repository agents may.
- **The user may accept a known fault.** The agent stops, says it once and merges on the user's word. The status says that the user accepted it. Before leaving, the user can tick in a grant that a part with a fault that could not be repaired goes in. The tick never covers possible data loss, a security hole, a fault that breaks what worked before, or a part that goes public with the merge. A serious fault needs a yes of its own that names it. In a project that chose so, the user merges that one by hand.
- **No yes covers** a leaked secret, a false report, deliberate harm to others or breaking the law.

## Evidence

In this repository's own history, 21 of 58 faults found in later rounds came from a fix, and a third of the rounds after the second still found something new: more rounds alone do not help.

## Considered and rejected

- A block that stays a block for good, and only the owner's hands for ordinary faults: the owner then does by hand what they just asked for.
- Ten situations agreed before the first review, and a third verdict of the same kind: more paper, same faults.
- Demanding a worked-out repair for every fault: the builder then stops thinking, and the reviewer judges its own work.
- Judging the whole approach at the first fault: the smallest part comes first, the approach when repairs keep failing.

## Consequences

- A green status can mean "accepted with a fault". The description and the merge message say so.
- "Out of proportion" is a judgement. The reviewer gives the reason, and an ordinary reviewer's is confirmed before anybody acts on it.
- Under a grant or in handed-over work a part can still wait unfinished when the user is back, because neither the plan nor their words settled what to give up.

## Where it runs

- [Faults](../../../template/agents/components/faults.md), [finishing a review](../../../template/agents/components/finish-review.md), [review work](../../../template/agents/skills/review-work/SKILL.md) and the briefs for the [builder](../../../template/agents/skills/orchestrate-work/assets/builder-brief.md) and the [reviewer](../../../template/agents/skills/orchestrate-work/assets/reviewer-brief.md)
- The line in the [root file](../../../template/AGENTS.md.jinja) and the page on [how careful](../../../template/agents/cases/how-careful.md)
