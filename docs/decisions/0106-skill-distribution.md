---
title: Skill distribution
type: decision
status: accepted
summary: The skills are maintained in the repository conductory and nowhere else. This repository and the generated mirror are archived with a note that points there, and keep the copies they have.
date: 2026-12-28
decision_makers: human
supersedes: ["0034"]
---
# 0106: Skill distribution

## What changed and why

This record replaces [ADR 0034](superseded/0034-skill-distribution.md). There the skills lived in the template, and a generated mirror published them. Now the skills are what people use, and the template is no longer developed further. A repository that holds only the skills is easier to understand and to install, and needs no generator between the text and the people who use it.

## Decision

The owner decided the first two points by 2026-12-28 (paraphrase). The rest was chosen by an agent.

- **One source.** The skills are maintained in [conductory](https://github.com/nguyenquocduyloc/conductory), a new repository, not a rename. Three have a new name there: `advisor-quick` was `advisor-associate`, `work-while-away` was `grant-authority`, and `define-terms` was `model-domain`. `write-skill` became its page for contributors. `tailor-template` stays behind.
- **The two old repositories are archived,** this one and `workcharter-skills`. Both stay public and readable, each with a note that points to conductory.
- **The copies in `template/agents/skills/` and in the mirror stay as they are** at v0.20.0. They get no repairs. Whoever wants repairs changes over to conductory.
- **The mirror's daily run is switched off.**

## Considered and rejected

- **Go on with the template as the source and a mirror:** every change passes two repositories and a release, for a template that is not developed further.
- **Rename the mirror:** GitHub would forward the old address, but the history of a generated copy would become the history of the skills.
- **Leave the old repositories open:** people would report faults and send changes where nobody works.

## Consequences

- A change to a skill needs one pull request in one repository.
- New projects from this template get skills that grow older.
- Whoever installed from the mirror has to install once more. What they have keeps working.
- The history of a sentence before the move is found here, not in conductory.
- Archiving can be undone in the settings of each repository.
