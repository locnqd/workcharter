---
title: Advisor method
type: decision
status: accepted
summary: Two advisors with one short entry page each and the same level names, normal and thorough, and hardcore and extreme for the partner. From thorough on, each box ends with one short question on whether the user wants to say anything else; at normal there is none. Ideas have a skill of their own, and a second opinion has a brief for ideas and one for decisions.
date: 2026-12-27
decision_makers: human
supersedes: ["0097"]
---
# 0105: Advisor method

## What changed and why

This record replaces [ADR 0097](superseded/0097-advisor-method.md). Its closing question listed the ids of the box to tick, for an explanation or for another AI. In use, a user took the list for a confirmation and ticked every id, twice. It also came at `normal`, where a box should be as short as it can be, and every session loaded its rules, whatever the level.

## Decision

The owner decided these points by 2026-12-27 (paraphrase).

- **Two skills, one short entry page each.** The associate is for everyday work, the partner for large, uncertain or costly decisions. The five limits are binding, the rest is a suggestion. A page opens only when its case comes up, and every skill works installed alone.
- **The user picks how much is asked,** with the same names in both. `normal` (default) asks very little and settles nearly everything. `thorough` asks in detail what the user wants and settles the technical part. The partner also has `hardcore`, which asks about the technical part too, and `extreme`, which plans together with the user and looks for whatever could make the plan fail. The middle level of the partner had a name of its own for one release; there is no alias.
- **At `thorough`** the user decides real choices about what people see, pay, agree to, must do or lose, and what binds them later. Where a source settles a point, the advisor follows it and asks only about an effect that is the user's. One part is the lead agent's decision, not the owner's: no opening question that the request already answers.
- **From `hardcore` on,** the advisor looks a technical point up and still asks, and says what it looked at. The first technical question offers once to settle all technical choices. What `thorough` asks, and everything that touches a limit, money, private data, access or permanent loss, is still asked. Up to six options, as two questions, because a box holds four.
- **At `normal`** a clear request is done without a box, and the advisor's own choices are shown. For a vague task it weighs at least three directions and names the dropped ones in one line.
- **A tick always means yes.**
- **From `thorough` on, each box ends with one short question:** is there anything else the user wants to say? One answer: go on, explain something first, or ask another AI first; an idea is typed. It has no id and no recommendation. At `normal` there is none, and the advisor does not mention it.
- **What the user types counts,** at every level. An idea is kept and the other answers stand. "Explain first" or "ask another AI" leaves the question it names open, or the whole box when it names none, and is never a yes to a permission.
- **What only counts from `thorough` on stands on a page of its own** in each advisor, which `normal` never opens. That is the closing question, and in the partner also the first boxes and the confirmation.
- **The last box before the work goes by topic,** and each question carries what it asks about: what will be done, what could go wrong, the advisor's own choices, start and merging. A box hides the text before it, so a list there could be confirmed unread.
- **"The advisor chooses"** is one more answer when there is room beside the real options. A test is promised only where one can run.
- **The advisor's own choices** are one question: all, all but some, or one by one. Skipped, they are asked once more and wait ([ADR 0098](0098-asking-the-user-and-authority.md)). A limit, a change to an idea the user named, and anything hard to change later are asked alone.
- **The opening line** asks the user for their own ideas and to check a recommendation. It claims nothing about AI or people. The line above it names the advisor in ordinary spelling, "Advisor Partner" or "Advisor Associate".
- **Ideas have a skill of their own,** `brainstorm`, that anybody may open. It starts with one question on the way of working: ideas at once, the user's own first, or clarify first with choices; from an advisor it is always the last. Each idea comes from another direction, with what it works through and what it depends on. Except in the first way, nothing is recommended before the pick; then come the weakest point and one way to save it. Other models are asked about once, at the end of the first round. Advisors offer it from `thorough` on, once, when a wish is vague or one way is in sight.
- **A second opinion has two sides,** the one who asks and the one who answers. The limits "decide, build, merge and edit nothing" bind only the second. Ideas and decisions have a brief each, one topic gets one session, the user's own ideas are left out of the first round, and the lists of the second round are rewritten in one style and another order for each model. One model is the default.
- **Looking things up** follows [ADR 0101](0101-looking-things-up.md).
- **Fresh reader, trial, plan file and other advisors** are used when they pay, not at fixed points. Below `hardcore` other advisors come only on clear words.
- **The user can hand over the work.** Then the advisor settles what is left and asks one joint question about going public, cost, private data and deletion when one comes up.
- **Permissions** may be passed on unchanged ([ADR 0102](0102-merging.md)), also to an orchestrator that an advisor started.

## Evidence

On 2026-12-27 and 2026-12-28 two small models, Claude Haiku and Gemini Hydrogen, played the advisor with the old and the new pages on the same made-up requests, one to three runs for each case, 99 runs compared.

- **Neither version** took a permission as given or started before the yes.
- **The new closing question** stood in all 12 first boxes that needed it, the old one in 10 of 12. At `normal` it never came up in 8 runs.
- **All topics of the confirmation** were asked in 8 of 8 runs, before in 7 of 8.
- **What it does not show:** that people understand the new question better. The models filled in the old box correctly too. That rests on what happened in use and on two other models that were asked.

No large model was tried this way, and no real question box was used. The new pages of the trial also held another wording of the row on domain pages. It is left out here, because one model then opened a second page for plain work.

## Considered and rejected

- No closing question at all: the user of `thorough` wants a place for a further thought, and a free text field is easy to miss.
- The list of ids with a clearer sentence: it still looks like something to confirm.

- One advisor skill instead of two: the light one is the cheaper habit for small work.
- Other names for the middle level: six small models each ordered the four names and matched them to descriptions, one run for each name. Beside `normal`, five of six got `thorough` and `intense` fully right, four `extended` and `long`, three the old name, none `rough`.
- An alias for the old name: hardly anybody can have used it, and it is one more sentence on every page.
- Models that only return decisions in place of a second opinion: they give no reasons to compare.
- Criticism beside the ideas before the pick: it can put people off picking at all.
- Keeping every gate and shortening the words: the number of steps is the cost.
- A plan tool that refuses a plan for its form: it made agents fill in forms.

## Consequences

- More depends on judgement. It goes wrong when the user finds a choice about data, access or money only in the result, or when a permission is taken from a file.
- From `thorough` on, a box has room for three questions of the work beside the closing one, at `normal` for four.
- Whoever wants an explanation of one question has to name it. Otherwise the whole box is asked again.
- Nobody has shown that a brainstorming skill beats none. In one side-by-side reading of a real wish, one run each, a first version that only talked in free text did not win: questions with choices read more easily. Hence the three ways. The reader may have guessed which text was which, so this is taste, no proof.
- Text tests on these pages are gone. They cannot show that an agent keeps a rule. A test on the five limits in the entry pages stays.

## Where it runs

- [Partner](../../template/agents/skills/advisor-partner/SKILL.md), [associate](../../template/agents/skills/advisor-associate/SKILL.md), [brainstorm](../../template/agents/skills/brainstorm/SKILL.md), [second opinion](../../template/agents/skills/second-opinion/SKILL.md) and [research](../../template/agents/skills/research-question/SKILL.md)
- [Plan page](../../template/agents/components/advisor-plan.md) and its [tool](../../template/agents/components/scripts/advisor-plan-tool.py)
- [Limits test](../../tests/test_rules_installed_alone.py)
