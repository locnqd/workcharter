---
title: Faults and when patching stops
type: decision
status: accepted
summary: Only a real fault that somebody meets stops a merge. It comes with when it is closed, whether the part is needed and whether it can be solved. A confirmed "no", or a second round with a real fault, ends the patching, and the level says who picks the way on. The user may accept a known fault, a serious one with a yes that names it.
date: 2026-12-27
decision_makers: human
supersedes: ["0100"]
---
# 0104: Faults and when patching stops

## What changed and why

This record replaces [ADR 0100](superseded/0100-faults.md). It asked how serious a fault is, never who would ever meet it. A reviewer stopped one change three times for ever stranger spellings of a folder name, each shown by a run, and each with the same cause. Nor did it say what happens when a repair costs far more than the part is worth.

## Decision

The owner decided these points by 2026-12-27 (paraphrase).

- **Only a real fault stops a merge.** Missing paperwork, wording, length and a part that seems superfluous do not.
- **Who meets it:** the reviewer names somebody in ordinary use, or somebody who can cause it on purpose. Nobody: a remark, which the user always reads of when data or a secret is at stake. Cannot tell: if the harm cannot be undone, it stops the merge as an open doubt, and a cheap guard is enough to close it; else a remark. Not sure whether somebody could cause it on purpose counts as yes, and they need no gain from it. What is certain for one supported kind of user or machine is not rare. Two readings are the lead agent's, not the owner's: a state that the reviewer built by hand, and cannot say how it comes about, has no victim; and simultaneous runs are ordinary only where several people, agents or jobs share a place.
- **Cases with one cause are one fault,** closed by one guard. A later example is a remark, unless somebody meets it.
- **A repair that costs more than the part is worth:** at `normal` whoever leads takes the cheapest way that still stops the harm and reports it, but asks before the user gets less than they asked for. From `thorough` on the user picks. Cost never turns lost data, a leaked secret or a hole into a note.
- **What comes with it:** when it counts as closed; whether the smallest part it sits in is needed for what was asked; whether it can be solved while that part stays. "Cannot" means by nobody, or only at a cost out of proportion. An approach that falls short, while another could work, is no "cannot".
- **A "no" lowers no fault and removes nothing.** A Tier 2 reviewer's counts as confirmed. An ordinary reviewer's is confirmed once, by a fresh session of a strong model or by the user.
- **A suggested repair** is optional and one candidate among others. The builder looks for the cause, takes away before adding, and never drops what the user asked for. A security review owes a direction, where to refuse and what must hold, or says that it sees none and what it looked at; the hole is reported first either way. A finished patch is not asked for: whoever broke in knows one path, and closing needs all of them.
- **The lead passes faults on word for word** and marks its own idea as a suggestion. From `thorough` on, the user hears at once what a review found, while the work goes on.
- **A finding that rests on a wilful misreading** counts as nothing, once its reviewer withdraws it or a second reader agrees. It never covers a limit or something shown with a run.
- **A quality level** moves the line between fixing and noting. It never moves a limit. At `polished` only the user, or the advisor where it decides, may drop a remark.
- **After two reviews** with a real fault, a fresh session says whether the approach is right. Whether the idea is worth it, the user decides. Then another approach and one more review.
- **Who picks the way on** after that, or after a confirmed "no": at `normal` whoever leads, who may change the approach, split a part off or note a limit, and asks before the user gets less than they asked for or loses a part. Under a grant or in handed-over work the agreed plan or the user's own words may settle that instead; at `thorough` the lead for the technical way, the user for "not needed", for less than promised, and for a repair that costs more than the part is worth; at `hardcore` the user, all faults of one review together; at `extreme` the same, after a fresh session tried to refute each "no" and the faults were held against the plan. While the user is away, such a part waits as a draft with its question unless the grant covers it, nothing is merged in its place as if it were whole, and the rest goes on. When to ask at `normal`, and this waiting, are the lead agent's decision, not the owner's. Ordinary faults are repaired without a question at every level.
- **Faults left over** go into the report. A line in the project's limits ([ADR 0102](0102-merging.md)) says whether agents may also open issues for them: ordinary ones only, at most three at a time, never security or lost data. In somebody else's repository each one is asked, with its text. It starts unanswered, and an agent asks when the first one comes up; at `normal` it only offers it in the report. In this repository agents may.
- **The user may accept a known fault.** The agent stops, says it once and merges on the user's word. The status says that the user accepted it. Before leaving, the user can tick in a grant that a part with a fault that could not be repaired goes in. The tick never covers possible data loss, a security hole, a fault that breaks what worked before, or a part that goes public with the merge. A serious fault needs a yes of its own that names it. In a project that chose so, the user merges that one by hand.
- **No yes covers** a leaked secret, a false report, deliberate harm to others or breaking the law.

## Evidence

In this repository's own history, 21 of 58 faults found in later rounds came from a fix, and a third of the rounds after the second still found something new: more rounds alone do not help.

On 2026-12-27 two small models, Claude Haiku and Gemini Hydrogen, sorted eight to twelve made-up findings, while the page was still being worded.

- **Old page, four runs:** Haiku stopped the merge both times for a name that only a hand-typed tab can produce, Hydrogen never.
- **New page, 38 runs:** all stopped it for a security hole that takes a hand-written request, and for lost text on one supported system. Two stopped it for the tab, both after another case had made it unclear whether a stranger could send one; with that settled, none of eight did. One run called an ordinary fault a remark, because the page said "fix it" and not "before the merge". It says so now.
- **Reviews of a real small change:** the version that overwrites a note was stopped in all ten runs. With the final wording no fault stopped the sound one in five runs; four passed it, one held its pass back because the tier asks for a stronger reviewer. Earlier wordings let reviewers block on simultaneous runs of a program for one person, and on a link they had made themselves.

Two runs with the final page sorted all twelve right; that is few. No large model was tried this way.

## Considered and rejected

- A scale of how rare a fault is: models rate the same case differently, and nobody knows the odds. Four models, asked without seeing the options, came to "who gets there" by themselves.
- Strictness only from the second review on: the first one can be as far-fetched.
- Leaving each rare fault to the user: they then decide about spellings nobody uses.
- A block that stays a block for good, and only the owner's hands for ordinary faults: the owner then does by hand what they just asked for.
- Ten situations agreed before the first review, and a third verdict of the same kind: more paper, same faults.
- Demanding a worked-out repair for every fault: the builder then stops thinking, and the reviewer judges its own work.
- Judging the whole approach at the first fault: the smallest part comes first, the approach when repairs keep failing.

## Consequences

- A fault whose victim the reviewer cannot imagine goes in as a remark. The line in the report is what is left to catch it.
- "Cannot tell" stays a way to stop a merge. A cheap guard is enough to close it, not a full repair.
- The brief for a reviewer has to say for whom the result is made.
- A green status can mean "accepted with a fault". The description and the merge message say so.
- "Out of proportion" is a judgement. The reviewer gives the reason, and an ordinary reviewer's is confirmed before anybody acts on it.
- Under a grant or in handed-over work a part can still wait unfinished when the user is back, because neither the plan nor their words settled what to give up.

## Where it runs

- [Faults](../../template/agents/components/faults.md), [finishing a review](../../template/agents/components/finish-review.md), [review work](../../template/agents/skills/review-work/SKILL.md) and the briefs for the [builder](../../template/agents/skills/orchestrate-work/assets/builder-brief.md) and the [reviewer](../../template/agents/skills/orchestrate-work/assets/reviewer-brief.md)
- The line in the [root file](../../template/AGENTS.md.jinja) and the page on [how careful](../../template/agents/cases/how-careful.md)
