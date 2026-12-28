# Changelog

## [Unreleased]

## [0.20.0] - 2026-12-28

What to do by hand: [release notes](docs/maintainers/release-notes/v0.20.0.md).

### Breaking

- **The middle level of `advisor-partner` is called `thorough`,** as in `advisor-associate`. `guided` is gone and nothing translates it: update saved commands, plans and your own pages.

### Added

- **The skill `brainstorm`.** Pick one of three ways: ideas at once, your own ideas first, or clarify first with choices. Your ideas are developed, not judged, until you pick. From `thorough` on, the advisors offer it once when a wish is vague or only one way is in sight.
- A sixth line under the limits in `AGENTS.md`, "Issues for leftover faults". It starts as `not asked yet`. From `thorough` on, an agent asks at the first ordinary fault that is left over; at `normal` it offers it in a line at the end of its report. Without your yes nothing changes, and security and lost data never go into an issue. `copier update` brings the line to an existing project.
- `ACKNOWLEDGEMENTS.md` names nine projects that had one of our methods first, and `brainstorm` says where its list of starting angles comes from.

### Changed

- **What the advisors ask.** From `thorough` on, each box ends with one short question: is there anything else you want to say? You can go on, ask for an explanation, ask for another AI, or type a thought. At `normal` there is no such question. From `thorough` on, `advisor-partner` asks its last boxes before the work topic by topic, each question holding the list it is about, and the advisor's own choices are numbered: you answer all, all but some, or one by one, and silence no longer accepts them. "The advisor chooses" stands beside a choice only when there is room, and a trial that is free, can be undone, touches no limit or private data and needs no new package adds "The advisor tests, then chooses".
- **What a review says about a fault that stops a merge:** when it counts as closed, whether the part is needed, and whether it can be solved at all. A "no" to the last two stops the repair of that part; one from an ordinary reviewer is confirmed first. A suggested repair is one candidate, not an order, and a builder that takes over a reviewer's repair, beyond a trifle, has that part checked by somebody else. From `thorough` on, the advisor tells you at once what a review found.
- **A fault stops a merge only when the reviewer can name who meets it,** in ordinary use or on purpose. One that nobody meets is a remark, and you still read of it when data or a secret is at stake. A doubt about a security hole or harm that cannot be undone still stops it. Cases with one cause are one fault. When a repair costs more than the part is worth, `normal` takes the cheap way and says so, but asks before you get less than you asked for; from `thorough` on you pick.
- **When a repair does not hold,** at `normal` the agent that leads picks the other way itself and names it in the report. It deletes nothing, and it asks before you get less than you asked for or a part is dropped.
- **For a vague task,** both advisors at `normal` think of at least three directions and say which one they dropped and why.
- `advisor-associate thorough` now waits, before it starts, for your answer on how good the result has to be and on its own choices. Before, it started without waiting.
- At `hardcore` and `extreme`, a box where you may tick several holds up to six options, so "Where should I look hardest?" offers up to six risks instead of four. Each technical choice says what was looked up.
- Work handed over with "stop asking and do it" covers a merge only when the plan you agreed to names it.
- **Before you leave,** `grant-authority` asks in as many boxes as the plan needs. From `thorough` on, also what to do when a part cannot be repaired, when an idea of yours does not work, and when something comes up that nobody foresaw.
- `second-opinion` has two briefs, one for ideas and one for a decision, and one session for each topic. Where people see, do or may lose something, the asked model first speaks as several different users. `research-question` looks in the project first and says how old a finding may be. It uses the project's place for notes. Without one, or for your own note in a repository that others read, it writes to `research/SHORT_NAME/`, which Git ignores, and asks once afterwards whether the note goes into Git.
- Before your own ideas first go to a model of another company, `second-opinion` asks.
- Where the documentation and a real run disagree, the agent follows the run and says so; when data could be lost, it asks. A page on medicine, law or safety from `write-doc` goes to a qualified person.
- When a new project starts, `advisor-partner` can offer the public [templates](https://github.com/nguyenquocduyloc/template-draft).
- A skill that brings its own list of limits, for a project without one, now also asks before it deletes a branch that is not merged. `merge-work` also names production, another company's model and outside packages there.
- From `thorough` on, the advisor asks one question before it builds: which finished changes you want to see before they are merged. Before, it asked at each one. Where the project lets agents merge, nothing changes.
- `grant-authority` offers a tick: a finished part with an ordinary fault that could not be repaired goes in and is named in the report. Without the tick it waits. With it, it still waits when data could get lost, somebody could see or change what they should not, something that worked breaks, or the fault would go public.
- A yes to a deletion covers what you named and the agent's own scratch, no other thing that the agent made.
- Progress reports count a merged pull request whose red check is no real fault, with the reason written down, and name the check. Where the plan or the project asks for green, it still has to be green.
- `write-doc` starts with who reads the page and what they must get done, then with the facts whose absence would harm or stop them. Is one missing, it asks, and the page says openly that it is not known. One type of page is now the usual case, no longer a must.

### Fixed

- `write-doc` said both to split a page of two types and to stop and ask. Now pages for different reader needs are split, and a form or leaflet may mix types. `research-question` no longer expects a file from a subagent that was not asked for one, and `progress-report` finds the advisor's own choices under their present name.
- `worktree.py remove` no longer deletes anything. It moves the whole folder to `../<repo>-removed/`, with its private files, staged work and branch, and says where. The questions that wait in it are kept, as 0.17.0 promised, but they now stay in the moved folder until `question.py list` collects them. Merged branches are no longer deleted for you, and `create` refuses an item whose folder waits there. "Worktrees" in `docs/dev/reference/commands.md` says how to move a folder back or delete it for good.
- Pages that contradicted each other now say the same: on known faults in a grant, the list for projects without a "Limits" section, a machine that nothing may leave, taking a merge into your folder while another branch is checked out, CI on other forges, and what removing a module deletes.

## [0.19.0] - 2026-12-26

What to do by hand: [release notes](docs/maintainers/release-notes/v0.19.0.md).

### Breaking

- The advisor skills, `second-opinion`, `grant-authority` and `record-decision` are rewritten: one short entry page each, and pages that open only when their case comes up.
- **New levels.** `advisor-partner` has `normal` (the new default: it asks little, where the old default `long` asked a lot), `guided` (new: asks in detail what you want and settles the technical part), `hardcore` and `extreme`. `advisor-associate` has `normal` (default) and `thorough` (called `long` before). `long` is no level any more: update saved invocations. A plan that names it can still be read.
- **The skill `case-breakdown` is gone,** from the published copy too. Use `advisor-partner`, `advisor-associate` or `review-work` instead: they carry its short successor, the page "What can go wrong". If you installed the skill on its own, delete its folder by hand.
- `grant-authority` asks before you leave what it would otherwise stop at: until when, how far finished work may go, and one tick for each risky act. It has no list of its own any more that you cannot lift: the limits of the project count, and your yes covers what it names.
- The plan tool of the advisors no longer refuses a plan for its form. `check` lists what a reader would miss and exits 0. It still refuses a place that Git would commit, a link or an alias, a file that changed since it was read, and an update that would lose an answer.
- The root `AGENTS.md` is new. Its section "Limits" holds five limits and five lines that you can change: who merges, red CI, second reader, serious known fault, more authority for agents. Everything else in the project is guidance, and a table says when to open which page. The numbered hard rules, the line `Quality security setting` and the sentence on the merge policy are gone. `copier update` fills the lines from your answers; if you had edited the old rules, you get a conflict there: keep the new text and put your own rule under "Limits".
- Who merges is now the line `Who may merge` in `AGENTS.md`, no longer the Copier answer. To change it later, edit the line. The merge script reads it from the default branch, and without a readable line the user merges.
- `tools/merge_guarded.py` no longer takes a file with the reviewed paths: leave out the third argument. `tools/reviewed_files.py` is gone, and so is `review_tier.py --plain-repository`.
- The question `strictness` is new: "Just me" (default) or "Real people use it". With "Just me" a red check may be merged with a written reason and the shipped ruleset no longer requires `check`. For the old behaviour set the line `Red CI` to `must be green` and keep your ruleset.
- `agents/models.md` has new rows, by kind of work, and the `strict-reviewer` row is gone. If you had filled in models, the update shows a conflict there: put them into the new rows, your review model into `Review`.
- `agents/protocols/parallel-work.md` is gone. What to do with several agents at once stands in `orchestrate-work`, in `references/several-parts.md`.
- Work items are one file with three states: `todo`, `doing`, `done`. `python3 tools/transition.py <id> doing --next "..." --who <name> --pr <link>` sets what you name and refuses no move. `tools/item_file.py`, the skill `new-work-item`, the states `review`, `blocked` and `canceled`, and the fields for builder, reviewer, tier and evidence are gone ([ADR 0092](docs/decisions/0092-work-items-questions-and-records.md)). Your old items stay as they are: `python3 tools/check.py --verbose` says what to run for each.
- The update deletes files that the template no longer has, also when you had changed them: seven templates in `work/_templates/` (`brief`, `design`, `light-item`, `plan`, `review`, `security-review`, `tasks`), the skill `new-work-item`, `tools/item_file.py`, `.githooks/pre-commit` and the pages named here. Before you commit the update, `git diff HEAD --diff-filter=D --name-only -- . ":(exclude).claude"` lists them, and `git show HEAD:./<file>` shows what you had.
- `python3 tools/check.py` turns red only for a real fault. Everything else is a note that stops nobody, and `--strict` does nothing any more ([ADR 0090](docs/decisions/0090-project-checks.md)). If your own CI relied on `--strict` for the form of pages, that stop is gone.
- The folder `.githooks/` and the recipes `just hooks` and `just check-strict` are gone. If you had switched the old hook on and `.githooks/` is gone after the update, run `git config --unset core.hooksPath` once in each clone. If the folder still holds hooks of your own, leave the setting. Without the setting, the next `check.py` adds the new hook, which looks only for secrets.
- `python3 tools/check.py` turns red for a private key, a GitHub or AWS key, and any `.env` file in Git, also one without secrets. The release notes say how to clear each.
- `agents/sensitive-paths.txt` is shorter. Add the paths that hold passwords, money, customer data or access in your project. If you had edited the file, compare it after the update.

### Added

- The README opens with what you can type for which wish, and [eight situations](docs/situations.md) show whole runs: what you type, what you decide, what you hold at the end.
- `python3 tools/check.py` looks for private keys, GitHub and AWS keys and `.env` files, in files and in commits that you have not pushed. Its first run in a clone adds a hook that does the same before each push. Hooks you already have stay as they are. `--secrets` runs only this. Nothing found is no proof.
- `python3 tools/check.py` makes the generated copies again by itself, except in CI. A copy that you edited by hand is kept and named; `--force` on the sync tools replaces it.
- Pages that say what to do in one case: `agents/cases/` (ask the user, how careful, change a limit, red CI, add a package).
- The merge script takes a red check with a stated reason (`--accept-red`), where the project allows it, and an exact revert without a yes (`--revert-of`). Where agents merge, it asks for a second agent's look at files that steer agents.

### Changed

- `python3 tools/new_adr.py` writes `agent` as the one who decided, unless you name somebody. Such a record is a suggestion that a new one may replace.
- `write-doc` suggests that a fresh small model reads text for people outside the project first.
- `progress-report`, `write-doc`, `model-domain`, `research-question`, `record-decision` and `plan-work` say what to do where a project tool is missing, and `write-skill` is 40 percent shorter.
- The checks on paths inside skills run only in the template's own tests. A project no longer hears about them for its own skills ([ADR 0091](docs/decisions/0091-shared-skill-components-and-explicit-paths.md)).
- Who checks a change follows from what a mistake could cost, no longer from its size ([ADR 0084](docs/decisions/superseded/0084-who-checks-a-change.md)). A small code change needs no second reader when its test was seen failing without it and an ordinary case was tried. After a push only the difference is read again.
- You can accept a known fault, and the agent then merges. A serious fault needs a yes that names it ([ADR 0085](docs/decisions/superseded/0085-faults.md)).
- One sentence at the start is enough for a merge, and an agent may pass your permissions on to the agents it starts, unchanged ([ADR 0086](docs/decisions/superseded/0086-merging.md)).
- A new project tells you to start working right away. Tailoring it (`docs/dev/how-to/bootstrap-from-template.md`) can wait until you want it.
- `ACKNOWLEDGEMENTS.md` names every model that worked here, by what it did.
- `python3 tools/new_adr.py --supersedes NNNN` now does the repeated work of restating a decision: the new record starts as a copy of the old one with a "What changed and why" section to fill in, the old one moves to `docs/decisions/superseded/`, links and indexes follow, and the command lists the places that still name the old number. Records superseded earlier stay where they are.
- `orchestrate-work` is one short entry page with pages that open when a case comes up: several parts, waiting changes, work without GitHub ([ADR 0089](docs/decisions/0089-leading-several-agents.md)). An agent may open it by itself for three or more parts that must be coordinated, after one line that says how many agents it uses.
- The brief templates are much shorter, with an add-on for long and one for risky work. They keep apart what you said, what the lead decided and what is only suggested. If you keep your own copies, compare them again.
- The four role charters have about 200 words each. No role owns folders or files any more, and the orchestrator has no modes ([ADR 0088](docs/decisions/0088-roles.md)). The tools no longer read `owner_role` in folder pages, nor `item_files` and `writes_files` in charters: delete them from your own files when you like.
- An advisor for one topic of `advisor-partner` has the main advisor's rights inside that topic: it decides, builds, leads others or starts an orchestrator. The main advisor joins the questions and results. You choose who merges, and your yes is passed on unchanged. Separate advisor sessions are now the fallback.

## 0.18.0 and earlier

This file had no section per release before 0.19.0. What each version brought stands in its [release notes](docs/maintainers/release-notes/), and the older entries are in the [changelog as of v0.18.0](https://github.com/nguyenquocduyloc/workcharter/blob/v0.18.0/CHANGELOG.md).
