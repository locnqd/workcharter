---
title: Looking things up
type: decision
status: accepted
summary: Agents look things up at three moments, in the version the project uses, as guidance and without a gate. A real run counts more than the documentation, and an old finding is looked at again by what changed and how fast its field moves. Two points stay firm, public names only in searches, and no outside package without a look.
date: 2026-12-27
decision_makers: human
supersedes: ["0095"]
---
# 0101: Looking things up

## What changed and why

This record replaces [ADR 0095](superseded/0095-looking-things-up.md). It did not say what counts when the documentation and a real run disagree, what to do without an official source, or how old a finding may be.

## Decision

The owner decided these points by 2026-12-27 (paraphrase).

- **Three moments:** before building something new, before relying on how an outside tool behaves, and after one failed fix.
- **Order:** the project and its history, also in hidden folders and those that Git ignores, what is installed, the official source for the version in use, then how others solve it. About three searches and three pages for one question, then say what is open.
- **The documentation and a real run disagree:** the run counts and the difference is noted. Where data could be lost or it is hard to undo, the agent stops and asks.
- **No official source:** named experience with its date counts, with low certainty, and is tried when possible.
- **An old finding** is looked at again when its subject changed, always for money, law, security and what cannot be undone, and otherwise after 1, 6 or 24 months by the speed of the field. The months are estimates. Over the limit it is a lead, not wrong, and a decision of the user never expires by age.
- **Firm:** only public names and cleaned error text go into a search. No outside package without the look, and from `hardcore` on also a yes. No copied outside code without a yes.
- **The page carries its date,** because outside tools change.

## Considered and rejected

- One fixed age for every finding: a price and a method do not age alike.
- A line of proof that a review demands for every look-up: agents then write lines instead of looking.
- No page at all: agents state from memory what a tool can do.

## Consequences

- Nobody can see from the paperwork alone whether something was looked up. A reviewer looks up what its verdict rests on.

## Where it runs

- [Look it up](../../template/agents/components/look-it-up.md), [research](../../template/agents/skills/research-question/SKILL.md) and [adding a package](../../template/agents/cases/add-a-package.md)
