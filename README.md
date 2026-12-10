# kit-builder

A LADO kit that builds and evaluates LADO kits.

- **Create** a kit for your own work. A supervisor interviews you, either about a process you
  already have or from scratch with a gallery of proven team shapes. It writes a
  `BLUEPRINT.md` that says why each part of the kit exists. An author writes the kit, and a
  critic checks that it does what you asked, then reviews it against a 12-criterion rubric;
  the author fixes the small things without you. You approve a short description of the
  kit and the release, and the supervisor tags it.
- **Improve** a kit you already have, from the critic's report to a new tag. The small
  findings are fixed without you; you decide what changes what the kit does. A kit without a `BLUEPRINT.md` gets one
  restored from its roles and flows on the way.
- **Evaluate** any kit, yours or someone else's, before you put it to work. The critic runs
  `lado kits check` and the budget script and reviews the text against the rubric, with
  the text of the skills each role depends on and a checklist of holes earlier reviews
  missed. It writes a report that starts with a plain summary and the few things to fix
  first, followed by the quoted findings.

The rule behind all three is the simplest kit that solves your task. A role, step, gate or
skill goes into the kit only when one of your requirements needs it.

Everything kit-builder shows you is in plain words, without the codes its agents use: at
the design gate a step-by-step description of the kit, at the release gate what the kit
does, its known limits and at most three questions only you can answer. The blueprint, the
plan and the critic's report stay in the repository for the agents and for you to read
when you want.

Each step's result (the blueprint, the plan, the author's report, the critic's report and
the flow diagrams) is an artifact you read in LADO's UI, also from another machine; the
blueprint and the reports are files of the repository as well.

Requires LADO 0.37 or newer: the interview asks each round as separate questions with
choice buttons, which LADO shows in one card from 0.37 on and you answer with one Send.
kit-builder also declares `expects.commands: [uv]` (LADO 0.30), which LADO checks at every
session start, since the budget and flow scripts run with `uv run --script`. A kit
kit-builder writes or checks uses the same format, up to the read-only roles of LADO 0.34
(`read_only: true` on a reviewer or checker that changes no file): kit-builder gives them
to a kit that needs them, with `lado: ">=0.34"` and a README that says such a kit does not
run on Codex CLI. kit-builder's own roles are not read-only (its critic commits its
reports), so it runs on every CLI LADO supports.

Required on the agents' PATH: `uv` (LADO refuses to start the session without it).

## Install and start

```bash
lado kits add kit-builder -m official
mkdir my-kit && cd my-kit && git init && git commit --allow-empty -m init
lado start . --kit kit-builder
```

Then talk to the supervisor in LADO's UI or terminal. Its first question is whether you
already have a process you want to bring over.

In a fresh repository the agent CLI may first ask whether you trust the folder. If
`lado ls` shows the supervisor in `starting` for long, run `lado attach` and confirm.

### Evaluate someone else's kit

Start a session in any repository and name the kit, either its installed name or the
absolute path to its folder:

```bash
lado start . --kit kit-builder
# then tell the supervisor: "evaluate the kit lado-dev" (or "... the kit in ~/src/my-team")
```

The report lands in `kit-reports/<kit>-<version>-<date>.md` of that repository and as an
artifact in LADO's UI.

To check a kit again after changes, name its previous report ("evaluate lado-dev again
against kit-reports/lado-dev-0.9.1-2026-10-06.md"). The critic then reviews only what
changed since that report: it marks the old findings resolved or still open, checks that
no rule was lost in cut text, lists findings in untouched text apart as "Missed earlier",
and says whether the stop rule holds (no high or medium finding in the changed text). When
it holds, another round would mostly find what earlier rounds missed. The report's card says what its count covers, the whole
kit or only the change, so compare counts only between reports of the same coverage.

## Flows

**`create`**: from interview to a release tag. The kit's repository is the session's
repository.

```
design (supervisor) → design_ok (gate: approval)
  → build (author) → evaluate (critic, max_visits 3; changes → build)
  → release_ok (gate: approval) → release (supervisor) → done
```

- `design`: the interview in rounds (a short question, a recommendation, the options) and
  `BLUEPRINT.md`. At `design_ok` you approve a step-by-step description of the kit;
  rejecting it sends it back with your reason.
- `build`: the author writes the kit from the blueprint and, on later visits, fixes the
  critic's findings, all of them, small ones included, without asking you.
- `evaluate`: `lado kits check`, whether the kit does what you asked, and the rubric (the
  complexity budget is only a hint to the author). The first round searches the whole kit
  and sends every finding back to the author; later rounds check only the fixes and send
  back only a serious problem or a decision of yours that did not work, so a run takes
  about two rounds. Smaller things left open go to the kit's `BACKLOG.md` at release, and
  the release card says how many. At most three rounds: if the loop hits its limit, the
  supervisor tells you what is still wrong and you answer the loop gate: `continue` (the
  critic checks once more) or `cancel`; to release as it is, run `lado flow-set <session>
  <run> release_ok --reason "<why>"`.
- `release_ok`: you see what the kit does, its known limits and at most three questions;
  ask the supervisor for the critic's report when you want the detail.
  Rejecting it with what to change sends it to the author; only that change is checked
  again.
- `release`: sets the version, checks `lado kits check . --tag vX.Y.Z`, merges the run's
  branch and tags locally. Pushing and a marketplace pull request happen only after you say
  yes, and the supervisor gives you the pull request text.

**`improve`**: change a kit in the session's repository and release it. Take it when you
want an existing kit better, or when an `evaluate` report has findings you want fixed (name
the report, so the same kit is not evaluated again). Every change to a kit goes through a
run, so the critic's check and your gates come before the tag.

```
assess (critic) → triage (supervisor) → plan_ok (gate: approval)
  → build (author) → evaluate (critic, max_visits 3; changes → build)
  → release_ok (gate: approval) → release (supervisor) → done
```

- `assess`: a full evaluation of the whole current version, or the full report you named
  for it. Later checks review only the change, so this one sets what the run looks at.
- `triage`: every finding goes into the plan; the supervisor asks you only about a fix
  that changes what the kit does, the critic's questions and any change you want that no
  finding covers. It restores `BLUEPRINT.md` if the kit has none and writes the plan. At
  `plan_ok` you approve a plain list of the changes; rejecting it sends it back with your
  reason.
- `build`, `evaluate`, `release_ok`, `release`: as in `create`, by the plan; the plan names
  the version, and the first round of `evaluate` reviews the change against the report.

**`evaluate`**: one step: the critic evaluates the kit the task names and writes the report.
The supervisor merges the run's branch when it adds only the report; anything more needs
your yes.

## Where things are

- `BLUEPRINT.md`: kit-builder's own blueprint, with its requirements, the trace of every
  role, step, gate and skill to them, and its complexity budget (green limits: 800 words
  for a worker role, 1000 for the lead, five work steps and two gates per flow; a hint, not
  a limit). A kit built with kit-builder gets its own `BLUEPRINT.md` in the same shape, for
  its agents.
- `blueprint-flows/`: the flow skeletons of `BLUEPRINT.md` drawn as SVG graphs; the critic
  draws the flows the author built into its report and lists every difference from the
  skeletons.
- `kit-reports/`: evaluation reports, including kit-builder's evaluation of itself.
- `agents/`, `flows/`, `skills/`: the roles, the three flows and the kit's own skills
  (`kit-interview`, `kit-archetypes`, `lado-kit-format`, `kit-budget`, `kit-rubric`).
  `grilling` and `writing-for-agents` come from
  [mattpocock/skills](https://github.com/mattpocock/skills) as a dependency.

## Tests

The complexity budget script (`skills/kit-budget/scripts/kit_budget.py`) and the flow
diagram script (`skills/kit-budget/scripts/flow_diagram.py`) have tests on small fixture
kits and flows. `tests/test_texts.py` checks that the gates of `create` and `improve`
show only the plain artifacts and that their texts carry no finding or requirement codes. Run them from the repository root with `uv`:

```bash
uv run --with pyyaml python -m unittest discover -s tests -v
```

Run the script itself on any kit folder:

```bash
uv run --script skills/kit-budget/scripts/kit_budget.py <kit folder>
uv run --script skills/kit-budget/scripts/flow_diagram.py <kit folder> --out <folder>
uv run --script skills/kit-budget/scripts/flow_diagram.py <kit folder> --compare <kit folder>/BLUEPRINT.md
```
