---
title: "Prior art by part: who had our methods first"
type: research
status: active
date: 2026-12-27
summary: Part-by-part search for earlier sources of the methods in workcharter's skills, with commits, dates, licences and a comparison of the texts.
---
# Research: Prior art by part

Date: 2026-12-27. Compares the skills and shared pages of workcharter at `7ec866be` with public projects at the commits named below. It renews the skills part of the [note of 2 December 2026](2026-12-02-prior-art-skills-and-harnesses.md), which compared whole projects and pinned no commits. The template and its tools were only looked at briefly.

## Question

Which methods in our skills did somebody publish earlier, was any text taken over, and which own parts are not needed because a maintained project does the same?

## Answer

**Confidence: high** that the methods below were published earlier, because each source was opened and dated. **Medium** on what looks new, because a search can miss things.
*What would change this:* an earlier source for a part listed as new, or a rewritten history in one of the projects.

1. **Most single methods are older than ours,** often by months. The table names the nearest sources.
2. **One list was taken over as an idea.** The starting angles in `brainstorm` follow the frames of `ce-ideate` in Compound Engineering. An agent had read that page on 27 December, before the skill was written. The wording is our own. Matt Pocock's skills were credited before.
3. **No copied passage was found.** See "Comparison of the texts".
4. **Found nowhere else, in two separate searches:** advisors for single topics whose questions are merged and asked once by one voice; permission questions that carry no recommendation and put "no" first; a brainstorm whose way the person picks; four named levels that move only who decides; a check of quota, logins and account before the person leaves.
5. **Better kept by others:** adapters for agent tools ([rulesync](https://github.com/dyoshikawa/rulesync)), installing skills ([`npx skills`](https://github.com/vercel-labs/skills)), trials of skills (`claude plugin eval`, and [`skill-creator`](https://github.com/anthropics/skills/tree/main/skills/skill-creator)).

**What was known here before.** The owner had not read these projects, apart from Matt Pocock's skills. AI agents had: the note of 2 December surveyed Superpowers, gstack, Compound Engineering and Trail of Bits. On 27 December an agent read the pages on finding ideas of Superpowers, Compound Engineering, gstack and BMAD-METHOD. For the other sources in the table, a search of the project's files and history found no mention before this note. That is no proof that an agent did not know them, since models learn from public text.

## Evidence

"Theirs" is the date on which the method first stood in the file, "ours" the date in our history. Every source was opened on 2026-12-27.

| Our part | Ours | Source | Theirs | Licence |
|---|---|---|---|---|
| Interview before work | November 2026 | [Addy Osmani, `interview-me`](https://github.com/addyosmani/agent-skills/blob/702dac3/skills/interview-me/SKILL.md) | 2026-05-10 | MIT |
| Look it up | 2026-12-24 | [Addy Osmani, `source-driven-development`](https://github.com/addyosmani/agent-skills/blob/702dac3/skills/source-driven-development/SKILL.md) | 2026-04-08 | MIT |
| Leading several agents | November 2026 | [Superpowers, `subagent-driven-development`](https://github.com/obra/superpowers/blob/522986d/skills/subagent-driven-development/SKILL.md) | 2025-10-16 | MIT |
| Stop patching and question the part | 2026-12-27 in its present form | [Superpowers, `systematic-debugging`](https://github.com/obra/superpowers/blob/522986d/skills/systematic-debugging/SKILL.md) | 2025-10-16 | MIT |
| Second opinion that does not see the options first | 2026-12-07 | [llm-council](https://github.com/karpathy/llm-council/blob/92e1fcc/README.md) | 2025-11-22 | none |
| | | [Compound Engineering, `ce-pov`](https://github.com/EveryInc/compound-engineering-plugin/blob/3caca68/skills/ce-pov/references/cross-model-panel.md) | 2026-07-16 | MIT |
| Starting angles in `brainstorm` | 2026-12-27 | [Compound Engineering, `ce-ideate`](https://github.com/EveryInc/compound-engineering-plugin/blob/3caca68/skills/ce-ideate/references/divergent-ideation.md), read at `afdbf85c` | 2026-06-22 (this file) | MIT |
| Going on alone with permissions | 2026-12-11 | [firstmate, `afk`](https://github.com/kunchenguid/firstmate/blob/04c33bb/.agents/skills/afk/SKILL.md) | 2026-06-22 | MIT |
| Brief: the person's words apart from the agent's | 2026-12-26 | [firstmate, `fm-brief.sh`](https://github.com/kunchenguid/firstmate/blob/04c33bb/bin/fm-brief.sh), commit `28fb5aca` | 2026-09-03 | MIT |
| Review by what a mistake costs | 2026-12-02 | [croftweaver, `independent-review`](https://github.com/karero/croftweaver/blob/a13ebb14/skills/independent-review/SKILL.md) | 2026-09-26 | MIT |
| Author names the tier; rules come from the base branch | December 2026 | [Sui, `review-author`](https://github.com/MystenLabs/sui/blob/d2d2839/.claude/skills/review-author/SKILL.md) and [`review-approver`](https://github.com/MystenLabs/sui/blob/d2d2839/.claude/skills/review-approver/SKILL.md) | 2026-11-05 | Apache-2.0 |
| Who meets the fault? | 2026-12-27 | [Trail of Bits, `fp-check`](https://github.com/trailofbits/skills/blob/c8b8821/plugins/fp-check/skills/fp-check/SKILL.md), for security | 2026-03-03 | CC-BY-SA-4.0 |
| | | [bhagyamudgal/skills, pull request 139](https://github.com/bhagyamudgal/skills/pull/139), for any code | 2026-12-10 | none |
| A verdict holds while the lines are the same | 2026-12-26 | [gstack, `ship-receipt.ts`](https://github.com/garrytan/gstack/blob/61a22f7/lib/ship-receipt.ts) | 2026-10-26 (changelog, 1.91.256.0) | MIT |
| | | [GitLab, approval settings](https://docs.gitlab.com/user/project/merge_requests/approvals/settings/) | not looked up | product documentation |
| Domain words | 2026-12-07 | [Matt Pocock, `domain-modeling`](https://github.com/mattpocock/skills/blob/b2fb44151ea2afdfc7a15b5928eff495285e2dc4/skills/engineering/domain-modeling/SKILL.md), credited | earlier | MIT |

### Comparison of the texts

A script looked for the longest runs of equal words, without regard to capitals, punctuation and Markdown signs. Ours: all 2,631 versions of the 210 Markdown files on agents and skills in Git history. Theirs: all Markdown files of the nine projects in the acknowledgements and of Matt Pocock's skills and `dileep-kishore/zendots`, at the commits above, and again as they stood on 2 December 2026. For Sui only the two skills named, in their present form.

| Project | Longest common run | What it is |
|---|---|---|
| Matt Pocock (credited) | 11 words | "a decision that is hard to reverse, surprising without context and" |
| zendots | 10 | "the goal is ambiguous in a way that changes the" |
| Superpowers, Addy Osmani | 9 | "what the skill does and when to use it" |
| Compound Engineering, gstack, Trail of Bits | 8 | the like, and Git commands |
| croftweaver | 8 | a `gh` command; besides that 163 words of the MIT licence, which both sides reproduce |
| firstmate, llm-council, Sui | under 8 | |

The nearest pages were also compared pair by pair, 15 pairs in all: the longest common run was five words. As a test, a paragraph of ours in capitals was planted among the others; the script found it.

## Gaps and risks

- The script finds equal wording. It does not find an idea in other words: it missed the starting angles in `brainstorm`, which came out only by reading. There may be more such cases.
- Nobody compared the texts line by line. Text in scripts and in other languages was not compared.
- Projects without a licence are named for the idea only. Nothing may be copied from them. Text changed from Trail of Bits would have to stay under CC-BY-SA-4.0.
- Private and paid collections were not searched, and small public ones may be missing.
- Nothing outside was installed or run.
