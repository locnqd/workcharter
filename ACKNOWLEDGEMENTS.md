# Acknowledgements

workcharter was made by one human, Nguyễn Quốc Duy Lộc (Luce), working with the AI models and agent harnesses below across many sessions. They planned, built, reviewed, researched and argued over this repository with me.

> I treat the models and agents listed here as collaborators: partners who helped me build this, not tools.

The record of who did what is in the history itself: `Co-Authored-By` trailers on commits, and the `agent-review` status on each merged head, which names the reviewer's vendor and model.

## Models

Grouped by how much of this repository they carried, from its history up to 25 December 2026. Each row says what the model did here, not what it is best at. Commits undercount a model whose work another agent committed.

### Carried most of the work

| Model | Vendor | Worked as |
|---|---|---|
| Claude Opus 5.5, 5.6 | Anthropic | Advisor, orchestrator, builder and reviewer |
| Claude Sonnet 5.5, 5.6 | Anthropic | Builder, tester and reviewer |
| GPT Astra 6.2, 6.3 | OpenAI | Strict reviewer of most large changes, through Codex; second opinions |

### Worked here regularly

| Model | Vendor | Worked as |
|---|---|---|
| GPT Sol 6.1, 6.2 | OpenAI | Builder and reviewer, through OpenCode and Codex |
| DeepSeek V4.1 Flash | DeepSeek | Builder and reviewer; test reader of new rules |
| Gemini 4 Neon | Google | Reviewer; research, including the prior-art review; naming; second opinions |
| Gemini 4 Hydrogen | Google | Builder and tester; web research |

### Helped with single tasks

| Model | Vendor | Worked as |
|---|---|---|
| SubQ Savant 1.4 | Subquadratic | Builder of a few pull requests; tester and test reader |
| Hy4 Flash | Tencent | Builder and reviewer of a few early pull requests; test reader; helped rework the archived parent repository |
| Claude Haiku 5.5 | Anthropic | Test reader |
| Claude Fable 5.2 | Anthropic | Second opinions on the rules |

## Harnesses

- [Claude Code](https://claude.com/claude-code) (Anthropic)
- [Codex](https://github.com/openai/codex) (OpenAI)
- [OpenCode](https://opencode.ai)
- [Antigravity CLI](https://antigravity.google) (Google)
- Orca

## Inspiration

The advisor partner grew from [Matt Pocock's skills](https://github.com/mattpocock/skills): `grill-me`, `grill-with-docs`, `grilling` and `domain-modeling`.

The advisor's rounds of questions, its habit of placing the recommendation on an option, and its glossary discipline grew from those skills. `model-domain` adapts `domain-modeling`; `advisor-partner` draws inspiration from all four and does not copy their text.

The list of directions for new ideas in `brainstorm` follows the starting angles of `ce-ideate` in [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin/blob/3caca68/skills/ce-ideate/references/divergent-ideation.md) by Every, in our own words. An agent had read that page before the skill was written.

## Others did it before

These projects published a method before it appeared here. I had not read them, apart from Matt Pocock's skills; the ideas came from daily work. AI agents that worked here had looked at some of them: Superpowers, gstack, Compound Engineering and the skills of Trail of Bits are in the [note of 2 December 2026](work/research/2026-12-02-prior-art-skills-and-harnesses.md).

| Project | What it had first |
|---|---|
| [Agent Skills](https://github.com/addyosmani/agent-skills) by Addy Osmani | Asking for the real wish before work starts; checking current documentation instead of memory |
| [Superpowers](https://github.com/obra/superpowers) by Jesse Vincent | A fresh agent for each part and a review after it; doubting the design after repeated failed repairs |
| [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin) by Every | Asking other models without showing them one's own view, then a second round |
| [llm-council](https://github.com/karpathy/llm-council) by Andrej Karpathy | Several models answer alone before they see each other's answers |
| [firstmate](https://github.com/kunchenguid/firstmate) | Going on alone within limits the person set; keeping the person's words in a brief apart from the agent's |
| [croftweaver](https://github.com/karero/croftweaver) | Choosing the depth of a review by what a mistake would cost |
| [Sui](https://github.com/MystenLabs/sui/tree/main/.claude/skills) by Mysten Labs | A change cannot loosen the rules that judge it, because they are read from the base branch |
| [Skills of Trail of Bits](https://github.com/trailofbits/skills) | Asking who can really trigger a fault before it counts |
| [gstack](https://github.com/garrytan/gstack) by Garry Tan | A review still holds after a merge from the main branch while the changed lines stay the same |

A script compared our texts with theirs on 27 December 2026 and found no copied passage. It cannot see an idea in other words. Commits, dates and licences are in the [research note](work/research/2026-12-27-prior-art-by-part.md).
