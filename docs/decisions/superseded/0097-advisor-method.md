---
title: Advisor method
type: decision
status: superseded
summary: Two advisors with one short entry page each and the same level names, normal and thorough, and hardcore and extreme for the partner. Each box ends with one question on what to explain or give to another AI first, ideas get a skill of their own, and a second opinion has a brief for ideas and one for decisions.
date: 2026-12-27
decision_makers: human
supersedes: ["0093"]
superseded_by: ["0105"]
---
# 0097: Advisor method

## What changed and why

This record replaces [ADR 0093](0093-advisor-method.md). In use, the advisors asked and narrowed down but never opened new ideas. The middle level had another name in each advisor. Every box ended with an open question that gave no way to ask for an explanation or another view, and what the advisor had settled itself passed by silence.

## Decision

The owner decided these points by 2026-12-27 (paraphrase).

- **Two skills, one short entry page each.** The associate is for everyday work, the partner for large, uncertain or costly decisions. The five limits are binding, the rest is a suggestion. A page opens only when its case comes up, and every skill works installed alone.
- **The user picks how much is asked,** with the same names in both. `normal` (default) asks very little and settles nearly everything. `thorough` asks in detail what the user wants and settles the technical part. The partner also has `hardcore`, which asks about the technical part too, and `extreme`, which plans together with the user and looks for whatever could make the plan fail. The middle level of the partner had a name of its own for one release; there is no alias.
- **At `thorough`** the user decides real choices about what people see, pay, agree to, must do or lose, and what binds them later. Where a source settles a point, the advisor follows it and asks only about an effect that is the user's. One part is the lead agent's decision, not the owner's: no opening question that the request already answers.
- **From `hardcore` on,** the advisor looks a technical point up and still asks, and says what it looked at. The first technical question offers once to settle all technical choices. What `thorough` asks, and everything that touches a limit, money, private data, access or permanent loss, is still asked. Up to six options, as two questions, because a box holds four.
- **At `normal`** a clear request is done without a box, and the advisor's own choices are shown. For a vague task it weighs at least three directions and names the dropped ones in one line.
- **A tick always means yes.** Each box ends with one question: which points to explain first, and whether to ask another AI about them. A ticked point is only a leaning until it was asked again. The second part is always offered from `thorough` on to users who filled in a table of models, otherwise only for a choice that is costly or hard to undo.
- **The last box before the work goes by topic,** and each question carries what it asks about: what will be done, what could go wrong, the advisor's own choices, start and merging. A box hides the text before it, so a list there could be confirmed unread.
- **"The advisor chooses"** is one more answer when there is room beside the real options. A test is promised only where one can run.
- **The advisor's own choices** are one question: all, all but some, or one by one. Skipped, they are asked once more and wait ([ADR 0098](../0098-asking-the-user-and-authority.md)). A limit, a change to an idea the user named, and anything hard to change later are asked alone.
- **The opening line** asks the user for their own ideas and to check a recommendation. It claims nothing about AI or people.
- **Ideas have a skill of their own,** `brainstorm`, that anybody may open. It starts with one question on the way of working: ideas at once, the user's own first, or clarify first with choices; from an advisor it is always the last. Each idea comes from another direction, with what it works through and what it depends on. Except in the first way, nothing is recommended before the pick; then come the weakest point and one way to save it. Other models are asked about once, at the end of the first round. Advisors offer it from `thorough` on, once, when a wish is vague or one way is in sight.
- **A second opinion has two sides,** the one who asks and the one who answers. The limits "decide, build, merge and edit nothing" bind only the second. Ideas and decisions have a brief each, one topic gets one session, the user's own ideas are left out of the first round, and the lists of the second round are rewritten in one style and another order for each model. One model is the default.
- **Looking things up** follows [ADR 0101](../0101-looking-things-up.md).
- **Fresh reader, trial, plan file and other advisors** are used when they pay, not at fixed points. Below `hardcore` other advisors come only on clear words.
- **The user can hand over the work.** Then the advisor settles what is left and asks one joint question about going public, cost, private data and deletion when one comes up.
- **Permissions** may be passed on unchanged ([ADR 0102](../0102-merging.md)), also to an orchestrator that an advisor started.

## Considered and rejected

- One advisor skill instead of two: the light one is the cheaper habit for small work.
- Other names for the middle level: six small models each ordered the four names and matched them to descriptions, one run for each name. Beside `normal`, five of six got `thorough` and `intense` fully right, four `extended` and `long`, three the old name, none `rough`.
- An alias for the old name: hardly anybody can have used it, and it is one more sentence on every page.
- Models that only return decisions in place of a second opinion: they give no reasons to compare.
- Criticism beside the ideas before the pick: it can put people off picking at all.
- Keeping every gate and shortening the words: the number of steps is the cost.
- A plan tool that refuses a plan for its form: it made agents fill in forms.

## Consequences

- More depends on judgement. It goes wrong when the user finds a choice about data, access or money only in the result, or when a permission is taken from a file.
- A box has room for three questions of the work beside the closing one.
- Nobody has shown that a brainstorming skill beats none. In one side-by-side reading of a real wish, one run each, a first version that only talked in free text did not win: questions with choices read more easily. Hence the three ways. The reader may have guessed which text was which, so this is taste, no proof.
- Text tests on these pages are gone. They cannot show that an agent keeps a rule. A test on the five limits in the entry pages stays.

## Where it runs

- [Partner](../../../template/agents/skills/advisor-partner/SKILL.md), [associate](../../../template/agents/skills/advisor-associate/SKILL.md), [brainstorm](../../../template/agents/skills/brainstorm/SKILL.md), [second opinion](../../../template/agents/skills/second-opinion/SKILL.md) and [research](../../../template/agents/skills/research-question/SKILL.md)
- [Plan page](../../../template/agents/components/advisor-plan.md) and its [tool](../../../template/agents/components/scripts/advisor-plan-tool.py)
- [Limits test](../../../tests/test_rules_installed_alone.py)
