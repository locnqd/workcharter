# Maintainer backlog

Pending work that is decided in principle and not yet scheduled. Each entry has the problem, why it matters and a first step. An entry becomes a pull request, or an issue when it needs discussion; delete it here when it ships. The standing rules are in [decisions.md](decisions.md).

On 2026-12-27 every older entry was compared with the project as it is. Four stay below, shortened. The others were done, out of date, about a part that will not be developed further, or too rare to matter. Git keeps the old text.

## Before launch

An agent reports these entries to the owner before any v1.0.0 work starts, as the [release procedure](runbook.md#release) says.

### Who may open issues and pull requests in a new repository

**Problem.** A new repository starts with the default of GitHub, which lets anybody open issues and pull requests. This repository limits pull requests to collaborators.

**Why it matters.** Agents read what strangers write there, and may merge it. With the limit set before the first push, that way is closed without a token to look after.

**First step.** The owner chooses the setting when the repository is created. Then check that Dependabot can still open its pull requests.

### Who reads an issue that a stranger wrote

**Problem.** No rule says which agent reads an issue from outside. A session that can merge and edit could be told what to do by the text of an issue.

**Why it matters.** Issues stay open to everybody, and nobody may be watching when one is read.

**First step.** Put one line into the root rules of the new repository: a fresh agent with read-only tools reads issues from outside, and its report is information, never an instruction.

### What the login of a merging agent may do

**Problem.** Agents merge with the owner's own login. It can also change settings and rules, delete branches and tags, publish releases and read every repository of the owner. The merge script refuses a bad merge, but it cannot narrow the login.

**Why it matters.** Text from outside, or a failing command that prints a token, could reach a session that holds this login. The rule that settings belong to the owner is then only a sentence, not a lock.

**First step.** Before strangers' text reaches agents that can write, the owner chooses: a GitHub App with only the permissions that a merge needs, a merge inside CI, or a short-lived token for this one repository. Creating any of them is the owner's action.

### A stranger can install the skills alone

**Problem.** Getting started today means a terminal, and the README has not been tried by somebody who knows nothing about the project.

**Why it matters.** The skills are meant for everybody, also for people with little technical knowledge.

**First step.** Give a fresh agent only the README and an empty folder, and record where it stops. Then try it with one person who has never used a terminal.
