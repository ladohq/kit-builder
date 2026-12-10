# Blueprint: kit-builder

A kit of the official LADO marketplace that helps a LADO user build a kit for their own
work, from "I know nothing about LADO" to a released tag, and evaluate any kit, theirs or
someone else's, before they put it to work. Users are anyone who runs LADO sessions; the
human talks only to the supervisor.

## 1. Requirements

What kit-builder must do, from its specification (`docs/spec.md`, stage 1 "MVP" and
v0.2.0), the experiment on lado-dev for 0.3.0 (`BACKLOG.md`), the flow diagram (R12),
the self-evaluation for 0.4.0 (`kit-reports/kit-builder-0.4.0-2026-10-06.md`) and the
format of LADO 0.27 for 0.5.0 (R13) and the brief "kit-builder must be simple for
inexperienced users", stage 1, for 0.10.0 (R14, R15). Later
stages (trial runs, session metrics, `extend`) are not requirements of this version.

- **R1** Create a kit: take the human from an interview to a kit in their repository,
  released with a local tag `vX.Y.Z`, with the human approving the design and the release.
  *Source:* spec 1 "create", 4 flow `create`, 8 stage 1.
- **R2** Interview in rounds (question, context, recommendation), starting with "Do you
  already have a process you want to bring over?" and following the branch: transfer an
  existing process (read the human's CLAUDE.md, skills, process description, tracker
  statuses and map them to roles, steps and gates) or start from scratch. *Source:* spec 2,
  4 `design`, skill `kit-interview` in 4.
- **R3** Offer known team shapes when starting from scratch: nine archetypes with their
  roles, flow, when to take them and complexity; Solo is offered first; a group chat or a
  leaderless swarm only when the human asks. *Source:* spec 7.
- **R4** Write `BLUEPRINT.md` at the root of the built kit: requirements, starting point,
  traceability of every part to a requirement, complexity budget, change log. It is the one
  place that says why each part exists, and the author and critic work from it.
  *Source:* spec 5.
- **R5** Measure complexity: a script counts the measures of the budget table (worker roles,
  work steps and gates per flow, words per role prompt, own skills, MCP servers) with a
  green, yellow or red zone each (the lead's prompt with a higher limit), plus similar
  paragraphs across roles and steps. The zones are a hint for the author: never a reason
  to send a kit back, never shown to the human, since the limits were never tested on how
  kits do in use. *Source:* spec 6a; the simplicity brief, stage 1, item 3.
- **R6** Evaluate any kit, own or installed, given as a folder or an installed name:
  layer a (`lado kits check` and the budget) and layer b (a 12-criterion rubric, three
  passes, only repeated findings or one-pass findings the critic confirmed in the files,
  each with a quote). Every pass reads the dependency skills the roles list and checks a
  list of known holes by name. Findings are candidates for the human, not pass/fail. Given
  a previous report, the critic re-evaluates only the change: marks the previous findings,
  checks that no cut rule is lost, keeps findings in unchanged text apart and says whether
  the stop rule (no high or medium finding in the change) holds. The first question is
  whether the kit does what the human asked (its requirements). In `create` and `improve`
  the critic works in rounds (R15). *Source:* spec 2 S5, 4 flow `evaluate`, 6a, 6b; the human's notes on
  re-evaluating lado-dev 0.9.1–0.9.3 (13 → 7 → 7 findings, rules lost in cuts, confirmed
  findings dropped by the vote); the experiment 0.1.0 against 0.2.0 on lado-dev (the same
  critic found 11 and 20 findings on near-equal kits; a high found on one and not the
  other; "approved" with "stop rule not met").
- **R7** Report an evaluation as one file `kit-reports/<kit>-<version>-<date>.md`: a card
  (budget, result per layer, what the count covers), findings with quotes and files, "Fix
  first" with at most 5 items. *Source:* spec 6 "Report"; the experiment on lado-dev (a
  re-evaluation's 9 findings read against a full evaluation's 11).
- **R8** Release safely: set the version, pass `lado kits check . --tag vX.Y.Z`, commit and
  tag locally; push and a marketplace pull request only after the human's explicit yes,
  with the pull request text ready. A failure the environment causes (network, a missing
  tool, an existing tag, a dirty checkout, another branch checked out) goes to the human,
  never to the author, and is retried a bounded number of times; kit text that the merge
  of the start branch brings in goes back through the critic; a run that only adds a
  report is merged without a yes only when it touches nothing but `kit-reports/`. A
  release stopped by the environment stays in `release` until the human settles it,
  finishes by hand or cancels. *Source:* spec 4 `release`, 10;
  `kit-reports/kit-builder-0.4.0-2026-10-06.md` F3.1, F3.2, F4.1, F12.1 and the human's
  answers to its questions 3 and 5; its re-evaluation, F3.5 and question 1.
- **R9** Simplicity: the simplest kit that solves the task. A part enters a built kit only
  when a requirement needs it, and kit-builder itself stays within its own budget.
  *Source:* spec 1 "main principle", 4 "kit-builder passes its own budget".
- **R10** A marketplace user installs and starts it from the README (`lado kits add
  kit-builder -m official`, `lado start . --kit kit-builder`); the kit is in English and
  runs under any agent CLI LADO supports. *Source:* spec 3, 8 stage 1 "instructions";
  decisions in `docs/mvp-brief.md`.
- **R11** Improve an existing kit in a run, never by hand: from the critic's report of its
  current version (or a report of that version the human names), every finding goes into
  the plan and the human decides only on fixes that change what the kit does and answers
  the critic's questions; a kit without `BLUEPRINT.md` gets one restored from its roles and flows, asking
  the human only about what the kit cannot tell;
  the plan of changes passes a gate, the
  critic checks the result and the release goes through the same gate and step as in R8.
  The first assessment is a full evaluation of the whole kit, since later checks read only
  the change.
  *Source:* spec 4 flow `improve`, 8 v0.2.0; the human's notes on improving the kit
  lado-dev 0.9.1–0.9.4 (fixes assembled outside a run, tags outside `release`, "nothing
  justifies the yellow measures" in every report); the experiment on lado-dev (findings
  the first assessment missed were never looked for again in the run).
- **R12** Show each flow as a graph: the blueprint holds a skeleton of every flow (its
  states, agents, gates, outcomes and `max_visits`), drawn as SVG and committed next to it;
  the human approves a plain outline instead (R14); the critic draws the built
  flows into its report, and a script lists every difference between the flows and the
  skeletons, which blocks the critic's approval, so drift from the approved plan is
  visible. In `improve` every blueprint without skeletons gets them. *Source:* the
  supervisor's task for the flow diagram (2026-10-06); the drawing is ported from the
  Tessera kit-builder's `scripts/render_workflow_diagram.py`; the human's answers to
  questions 1 and 2 of `kit-reports/kit-builder-0.4.0-2026-10-06.md`.
- **R13** The result of every step is an artifact the human reads, also from another
  machine in LADO's UI: the flow names it in `produces` of the state that writes it and
  the inputs of a step or gate in `reads`; a result that is also a file of the repository
  (`BLUEPRINT.md`, a report) stays the source and its artifact is written from the
  committed file. The knowledge kit-builder gives the user teaches the same by rules, not
  by names: a kit it writes or checks names its artifacts from the user's own process.
  Archetypes stay practices to take, combine or depart from. *Source:* LADO 0.27, which
  replaces `needs` with `reads` (`docs/design/artifacts.md` of LADO, "Flows"); the brief
  `kits-artifacts.md` of LADO, section kit-builder; the human's decisions in the design of
  the run `feature/artifacts-format` (files stay the source, the names of kit-builder's
  own artifacts, diagrams attached, version 0.5.0 for LADO 0.27 only, archetypes as a
  reference).

- **R14** Plain words for the human: whatever the human reads (a gate's card, a question,
  the chat, a report's summary) is in plain words in their language, short, and carries no
  finding, requirement or state codes; a question is one line with the recommendation and
  each option's effect. The design and plan gates show a step-by-step outline of the kit,
  the release gate what the kit does, its known limits and at most 3 questions only the
  human can decide. The blueprint, the plan and the critic's report stay the agents'
  documents. *Source:* the simplicity brief, stage 1, item 2; the human's note that even
  cards with questions were hard to read.
- **R15** Small findings without the human: the critic's first round in a run searches in
  full; the author fixes every finding, whatever its level; later rounds check only the
  fixes and report only high findings in the changed text; a smaller one seen there and
  everything else left open goes to the kit's `BACKLOG.md`, and the release summary says
  how many, so nothing is lost without a trace. A human's decision of this run that did
  not work blocks like a high finding; a question for the human goes to the human, never
  to the author; a stale line of the blueprint that only lags a decision it records is the
  author's to fix. Target: at most 2 critic rounds and 1 rejection per run. *Source:* the
  simplicity brief, stage 1, item 1; the session kit-cv-checker (2026-12-07/08, 1 create
  and 4 improve runs): 12 rejections at gates, 9 at release, mostly "fix F5.3, F3.1 and the
  lows"; `approved` with 5–14 open findings; rounds of 10 → 12 → 14 → 8 findings; `build`
  visited up to 6 times in a run; the replay of that session under 0.10.0 (`replay-report`,
  2026-12-10): medium findings that fixes introduced vanished without a trace, a gate
  decision that did not work went to the backlog, the author would answer the critic's
  questions, three plan gates only to fix a stale blueprint line.

## 2. Starting point

Archetype 2, **Feature with design gate** (3 / 3 / 2), adapted:

- The designer is the supervisor, not a worker role: the design is the interview, and only
  the lead talks to the human in the chat. The supervisor also releases, because tagging and
  asking for the push are the human's conversation.
- The implementer is the `author`, the reviewer is the `critic`, which reviews with the
  budget script and the rubric instead of a code review.
- The work steps are four (`design`, `build`, `evaluate`, `release`) rather than three,
  because the release is a step of its own after the human's release gate.

Evaluating a kit alone is the **Solo** archetype (1 / 1 / 0): the flow `evaluate` with the
critic and no gate, since it changes nothing but a report file.

Improving a kit, the flow `improve`, is the same shape as `create` with five work steps and
two gates: `assess` (critic) and `triage` (supervisor) take the place of `design`.

### Flow skeletons

Drawn into `blueprint-flows/` by the `kit-budget` flow script; `--compare` checks
`flows/` against them.

```yaml
name: create
start: design
states:
  design:
    agent: supervisor
    outcomes: {ready: design_ok}
  design_ok:
    gate: approval
    outcomes: {approved: build, rejected: design}
  build:
    agent: author
    outcomes: {done: evaluate, blocked: design}
  evaluate:
    agent: critic
    max_visits: 3
    outcomes: {approved: release_ok, changes: build}
  release_ok:
    gate: approval
    outcomes: {approved: release, rejected: build}
  release:
    agent: supervisor
    outcomes: {released: done, failed: build}
  done:
    end: true
```

![create](blueprint-flows/create.svg)

```yaml
name: improve
start: assess
states:
  assess:
    agent: critic
    outcomes: {done: triage}
  triage:
    agent: supervisor
    outcomes: {ready: plan_ok, nothing: done}
  plan_ok:
    gate: approval
    outcomes: {approved: build, rejected: triage}
  build:
    agent: author
    outcomes: {done: evaluate, blocked: triage}
  evaluate:
    agent: critic
    max_visits: 3
    outcomes: {approved: release_ok, changes: build}
  release_ok:
    gate: approval
    outcomes: {approved: release, rejected: build}
  release:
    agent: supervisor
    outcomes: {released: done, failed: build}
  done:
    end: true
```

![improve](blueprint-flows/improve.svg)

```yaml
name: evaluate
start: evaluate
states:
  evaluate:
    agent: critic
    outcomes: {done: done}
  done:
    end: true
```

![evaluate](blueprint-flows/evaluate.svg)

## 3. Traceability

| Element | Kind | Covers | Why it exists / why nothing simpler |
|---|---|---|---|
| `supervisor` | role (lead) | R1, R2, R3, R4, R6, R8, R11, R12, R13, R14 | Holds the conversation with the human: starts the run named after the kit, interview, blueprint, gates explained in plain words (the release summary's questions answered before the human decides), release with the critic's backlog and the push question; writes `blueprint`, `plan` and `outline` from the run's worktree. LADO gives the chat to the lead only. |
| `author` | role | R1, R8, R11, R12, R13, R15 | Writes the kit's files and changes them by an approved plan, and fixes every finding of the critic's first round without the human; after a failed release reruns the failing command and sends merged kit text that contradicts the blueprint to the human; writes `blueprint` again after it updates section 4. A separate role so the critic's check is independent of the writer, and the supervisor stays the human's partner rather than a coder. |
| `critic` | role | R5, R6, R7, R11, R12, R13, R14, R15 | Read-only evaluation with its own rights (writes only the report, its diagrams and their artifacts) and a fresh look; not `read_only` in LADO's sense (0.34), since it commits its report to `kit-reports/`, and neither is the supervisor, which spawns workers and starts runs; the same role serves all three flows and holds the verdict rule the flows' critic steps point to; writes the release summary the human approves the release from. |
| `create` | flow | R1, R4, R8, R13 | The path interview → approved blueprint → kit → check → approved release → tag. |
| `create.design` | work step | R2, R3, R4, R12, R13, R14 | Interview and blueprint; produces `blueprint`, `BLUEPRINT.md` as committed, and `outline`, the kit in plain words. |
| `create.design_ok` | gate | R1, R4, R13, R14 | The design is the human's decision: nothing gets built that they did not approve; reads `outline`. |
| `create.build` | work step | R1, R13 | The author writes the kit; on a later visit fixes the critic's findings; reads `blueprint`, produces `build-report`. |
| `create.evaluate` | work step | R6, R9, R13, R15 | Independent check before release in rounds, `max_visits: 3` so the loop with `build` ends (two rounds, one in reserve); reads `blueprint`, `build-report`, produces `evaluation` and `release-summary`. |
| `create.release_ok` | gate | R1, R8, R13, R14 | Tagging is the human's call; on reject the work goes back to the author; reads `release-summary`. |
| `create.release` | work step | R8, R13, R15 | Version and the critic's backlog in `BACKLOG.md`, `lado kits check --tag`, merge onto the start branch, local tag, then the push question; a failure the environment causes goes to the human; reads `blueprint`, `evaluation`, produces nothing (a failure goes into the note). |
| `improve` | flow | R4, R8, R11, R13 | The path report → approved plan (and blueprint) → changed kit → check → approved release → tag. A separate flow rather than a branch of `create`: each step has one job and the interview is not carried into every fix. |
| `improve.assess` | work step | R6, R11, R13 | The fact the plan starts from: always a full evaluation of the whole current version, or the human's full report of it, so it is not evaluated twice; produces `assessment`. |
| `improve.triage` | work step | R4, R11, R12, R13, R14 | The human's decisions on the report and the restored or updated blueprint; reads `assessment`, produces `plan`, `blueprint` and `outline` (also on `nothing`: a plan that changes nothing). |
| `improve.plan_ok` | gate | R11, R13, R14 | The changes are the human's decision, as the design is in `create`; reads `outline`. |
| `improve.build` | work step | R11, R13 | The author changes the kit by the plan; on a later visit fixes the critic's findings; reads `plan`, `blueprint`, produces `build-report`. |
| `improve.evaluate` | work step | R6, R9, R11, R13, R15 | Independent check of the change in rounds, starting from the plan's findings; `max_visits: 3`; reads `plan`, `assessment` (the base report of the first visit), `blueprint`, `build-report`, produces `evaluation` and `release-summary`. |
| `improve.release_ok` | gate | R8, R11, R13, R14 | Tagging is the human's call, as in `create`; reads `release-summary`. |
| `improve.release` | work step | R8, R11, R13 | The release of `create` with the plan's version; the procedure lives in `lado-kit-format` ("Releasing"), so both release steps point to it and the lead's prompt stays short; reads `plan`, `evaluation`. |
| `evaluate` | flow | R6, R7, R13 | Evaluation alone, for a kit the human did not build here. |
| `evaluate.evaluate` | work step | R6, R7, R8, R13 | The one critic step; no gate, since it only adds a report file, which the supervisor merges when the run's diff touches only `kit-reports/`; produces `evaluation`. |
| `kit-interview` | skill | R2, R4, R11, R12, R13 | Round format (one `ask_human` per question, with context, recommendation and choices; independent questions in one round, answered in one card; dependent ones one by one), branches (with "Existing kit": restoring a blueprint, going through a report, the plan's form), question bank (with which results are read later, and by whom), mapping the human's material (with where a skill from outside the kit goes, and who must not change the repository), the blueprint template with its flow skeletons and what each step produces and reads, and the outline template the human approves. |
| `kit-archetypes` | skill | R3, R9, R13 | The nine shapes, Solo first, as practices to take, combine or depart from, and the checks every shape passes. |
| `lado-kit-format` | skill | R1, R6, R8, R10, R13 | The format, the rules `lado kits check` does not prove (provider neutrality, skills from outside the kit in `dependencies.skills` or `expects.skills`, commands every project needs in `expects.commands`, read-only roles with `read_only` and what they cost, paths, one lead, artifacts with `produces`, `reads` and "artifact or note", gates, `max_visits`), the release procedure (with a report-only run, which takes only its own report files, and the author's fix of a failed release), the one rule for telling an environment failure from a kit fault, which every role points to, and what a marketplace pull request needs; every role writes or reads kits, and the author reruns the release's failing command. The artifact rules are here, not in each role: every role writes and reads artifacts, and the user's kits follow the same rules. |
| `kit-budget` | skill | R5, R9, R12 | The budget table and the script `scripts/kit_budget.py`; used by the author before reporting, the critic in layer a and the supervisor for the planned budget. Also `scripts/flow_diagram.py`, which draws the skeletons and the flows and compares them (R12), and refuses `needs`: in this skill rather than a sixth one, since both are scripts over the kit's shape that every role already runs, and a sixth skill makes the kit yellow. |
| `kit-rubric` | skill | R6, R7, R8, R12, R13, R14, R15 | Criterion 0 (the kit does what the human asked), the 12 criteria, the known holes, where to read dependency and expected skills, the finding format, the three-pass rule, re-evaluation against a previous report, the rounds and the one verdict rule of `create` and `improve` (a flow differing from its skeleton blocks; a check failing for an environment cause gives no verdict; the budget never decides), the stop rule of `evaluate`, the one rule for writing for the human, and the report and release summary templates (in the run's human language). On the critic, and on the author and the supervisor, who fix and weigh findings named by its criteria. |
| `mattpocock-skills` (`grilling`, `writing-for-agents`) | skill dependency | R1, R2 | `grilling` finds what is still the human's to decide in the interview, with `kit-interview`'s round format and scope winning where they differ; `writing-for-agents` makes the blueprint and the kit's prompts readable by agents that never saw the interview. Shared, so not copied (decision in `docs/mvp-brief.md`). `kit.yaml` cannot list the kit's own skills (LADO finds them in `skills/`), so the rule is: every skill from outside the kit that a role uses is declared, a published one in `dependencies.skills` by its own folder, one another kit of the session brings in `expects.skills` (`lado-kit-format`); kit-builder expects no skill, and `folders` names only these two, so no unused skill is installed. |
| `uv` | command (expects) | R5, R9, R12 | `kit-budget`'s scripts run with `uv run --script` on every kit and every project, so a session without `uv` fails at the first budget or diagram; in `expects.commands`, LADO refuses to start the session instead. `lado` and `git` need no entry: LADO itself runs them. |
| — | MCP server | — | None: the work is files and the `lado` and `git` commands. |

Reverse check:

- R1: `supervisor`, `author`, `create`, `create.design_ok`, `create.build`,
  `create.release_ok`, `lado-kit-format`, `writing-for-agents`.
- R2: `supervisor`, `create.design`, `kit-interview`, `grilling`.
- R3: `supervisor`, `create.design`, `kit-archetypes`.
- R4: `supervisor`, `create`, `create.design`, `create.design_ok`, `improve`,
  `improve.triage`, `kit-interview`.
- R5: `critic`, `kit-budget`, `uv`.
- R6: `supervisor`, `critic`, `create.evaluate`, `improve.assess`, `improve.evaluate`,
  `evaluate`, `evaluate.evaluate`, `lado-kit-format`, `kit-rubric`.
- R7: `critic`, `evaluate`, `evaluate.evaluate`, `kit-rubric`.
- R8: `supervisor`, `author`, `create`, `create.release_ok`, `create.release`, `improve`,
  `improve.release_ok`, `improve.release`, `evaluate.evaluate`, `lado-kit-format`,
  `kit-rubric`.
- R9: `create.evaluate`, `improve.evaluate`, `kit-archetypes`, `kit-budget`, and this
  blueprint's budget below.
- R10: `lado-kit-format` (provider neutrality); the README and `dependencies.lado: ">=0.37"`
  in `kit.yaml` (not kit elements in the sense of section 3). No role of kit-builder is
  `read_only`, so it runs on Codex CLI too and needs no LADO 0.34.
- R11: `supervisor`, `author`, `critic`, `improve` and its seven states, `kit-interview`.
- R12: `supervisor`, `author`, `critic`, `create.design`, `improve.triage`,
  `kit-interview`, `kit-budget`, `kit-rubric`.
- R13: `supervisor`, `author`, `critic`, the three flows and every work state and gate in
  them (each produces or reads an artifact; the gates read what they ask about),
  `lado-kit-format`, `kit-rubric`, `kit-interview`, `kit-archetypes`, and
  `dependencies.lado: ">=0.37"` in `kit.yaml` (0.27 brought the artifacts).
- R14: `supervisor`, `critic`, `create.design`, `create.design_ok`, `create.release_ok`,
  `improve.triage`, `improve.plan_ok`, `improve.release_ok`, `kit-rubric`, `kit-interview`.
- R15: `author`, `critic`, `create.evaluate`, `create.release`, `improve.evaluate`,
  `improve.release`, `kit-rubric`, `lado-kit-format`.

## 4. Complexity budget

Output of `uv run --script skills/kit-budget/scripts/kit_budget.py .` at the repository
root (exit status 0), for 0.7.0: after the changes for 0.3.0 (known holes, dependency skills, the full
pass and one verdict rule in `kit-rubric`; `kit-rubric` on the author and the supervisor),
the flow diagram (R12), the fixes of `kit-reports/kit-builder-0.4.0-2026-10-06.md` and
the artifacts of LADO 0.27 (R13), for 0.6.0 `expects.skills` of LADO 0.29 (no measure changed), for 0.7.0 `expects.commands` of LADO 0.30 (the author and critic prompts grew), for 0.8.0 the read-only roles of LADO 0.34 (the critic's prompt grew; the author's pointer was reworded to stay green), for 0.8.1 the flow script on a kit without flows and the marketplace's naming rule (no measure changed), for 0.9.0 the interview's rounds as separate `ask_human` calls (no measure changed), and for 0.10.0 the critic's rounds, plain words for the human and the budget as a hint (the critic's prompt grew to 800 words and the author's to 800 with the fixes from the replay of kit-cv-checker, each kept green by cutting restatements; the lead's grew to 898). The zones are a hint (R5), so this section is for the authors of kit-builder, not a condition of release:

```
# Complexity budget: kit-builder 0.10.0

| Measure | Where | Value | Green / yellow up to | Zone |
|---|---|---|---|---|
| Worker roles (not supervisor) | kit | 2 | 3 / 5 | green |
| Work steps in a flow | flows/create.yaml | 4 | 5 / 8 | green |
| Work steps in a flow | flows/evaluate.yaml | 1 | 5 / 8 | green |
| Work steps in a flow | flows/improve.yaml | 5 | 5 / 8 | green |
| Gates in a flow | flows/create.yaml | 2 | 2 / 3 | green |
| Gates in a flow | flows/evaluate.yaml | 0 | 2 / 3 | green |
| Gates in a flow | flows/improve.yaml | 2 | 2 / 3 | green |
| Words in a role prompt | agents/author.md | 800 | 800 / 1500 | green |
| Words in a role prompt | agents/critic.md | 800 | 800 / 1500 | green |
| Words in the lead's prompt | agents/supervisor.md | 898 | 1000 / 1500 | green |
| Own skills | kit | 5 | 5 / 10 | green |
| MCP servers | kit | 0 | 2 / 4 | green |

## Similar paragraphs (one rule, one place; 55% similar or more)

none

Overall: green
```

No measure is over green, so none needs a reason. Six sit at the edge of green, each
kept because a requirement needs it and nothing simpler covers it; the lead's prompt, last
below, was near it until 0.4.0:

- Work steps in `improve` (5 of 5): `assess` and `triage` are what `improve` adds to the
  shape of `create` (R11). `assess` is the critic's (the plan must start from an
  independent report, R6) and `triage` the supervisor's (only the lead talks to the human),
  so they cannot be one step; `build`, `evaluate` and `release` are those of `create`.
  Another step makes the kit yellow and needs a reason here.
- Gates in `create` and in `improve` (2 of 2 each): the human approves what gets built (the
  blueprint, the plan) and what gets tagged (R1, R8, R11); neither can be folded into the
  other, since the critic's check sits between them.
- Own skills (5 of 5): each holds what more than one role needs or what would bloat a
  prompt (section 3); a sixth makes the kit yellow.
- Words in the author's prompt (800 of 800): the author writes, fixes by plan and report,
  and handles a failed release. Its release and failure rules point to `lado-kit-format`
  rather than restate them; for 0.5.0 its `build-report` and the rewrite of `blueprint`
  pushed the fix of a failed release (merge conflict, merged kit text) into
  `lado-kit-format` ("Releasing"), and for 0.7.0 how `expects` comes from the blueprint
  went there too, leaving a one-line pointer, which for 0.8.0 covers `read_only` as well. A rule added to it should push another one into a skill.
- Words in the critic's prompt (800 of 800): the critic serves three flows, the rounds
  and the release summary of 0.10.0; the rules themselves live in `kit-rubric`, and the
  role only points to them. A rule added to it should move into `kit-rubric`.
- Words in the lead's prompt (898 of 1000): the supervisor runs three flows, the interview
  and the gates' conversation, and from 0.5.0 writes `blueprint` and `plan` from the run's
  worktree with the diagrams attached (section "Artifacts and notes"). Rules it alone needs
  stay in it; shared ones are in skills, and the release procedure moved into
  `lado-kit-format` ("Releasing") with the fixes for 0.4.0. A rule added to it should push
  another one into a skill rather than make it yellow.

## 5. Change log

Filled by `improve`, newest first.

| Date | Version | Change | ← Fact (session, run, metric or report) |
|---|---|---|---|
| 2026-12-09 | 0.10.0 | Simple for inexperienced users, stage 1 (R5, R6, R11, R12, R14, R15): the critic's `evaluate` of `create` and `improve` runs in rounds (`kit-rubric`, "Rounds and verdict"): round 1 searches in full, `changes` on any finding, and the author fixes all of them without the human; later rounds check only the diff of the fixes and report only high findings in the changed text; no full pass before `approved`; what is left goes under "Backlog", which the supervisor adds to the kit's `BACKLOG.md` at release; criterion 0, whether the kit does what the human asked, comes first. The gates show plain artifacts instead of the agents' documents: `outline` (supervisor, `kit-interview` "The outline") at `design_ok` and `plan_ok`, `release-summary` (critic) at `release_ok`; the flow diagrams are no longer attached to gates. One rule for every text the human reads, `kit-rubric` "For the human": the human's language, no codes, short, a question in one line with the recommendation and each option's effect, at most 3 questions on a card. The budget is a hint: it decides no verdict, is no question to the human and is not shown to them (`kit-budget`). `triage` puts every finding into the plan and asks the human only about fixes that change what the kit does. The report of `evaluate` starts with a plain "Summary"; its stop rule and "Missed earlier" stay. Test `tests/test_texts.py` for the gates' artifacts and codes. Then, from the replay of the kit-cv-checker session under these rules: a new medium or low finding seen in a later round goes under "Backlog" too; an open finding that carries the human's decision of this run blocks; high has examples (an agent waits with no way out, the human's answers or decisions are lost, an approved artifact shows a stale state); a finding the report's questions ask about is the human's (the author reports `blocked`), and the critic's `changes` note lists the questions; the author fixes a blueprint line that only lags a decision it records; the release summary's "Checked" says what the round looked for and "Limits" counts the backlog; the supervisor sends the report when the human asks for detail | The brief "kit-builder must be simple for inexperienced users" (stage 1); the session kit-cv-checker (2026-12-07/08): 12 rejections at gates, 9 at release, rounds of 10 → 12 → 14 → 8 findings, `build` up to 6 visits a run; the human's note that cards with questions were hard to read |
| 2026-12-07 | 0.9.0 | The interview's round as separate `ask_human` calls: `kit-interview` ("Round format") asks each decision of a round in its own call, `question` the question, `details` the context with where it was found and the recommendation with why, `choices` the options with the recommended one first and the free answer on, instead of one message of numbered blocks answered as "1 yes, 2 as you recommend"; LADO shows the round in one card with buttons and one Send, and the supervisor ends its turn after the round. Independent questions still share a round, dependent ones wait, each answer is written down at once. `dependencies.lado` rises from `">=0.30"` to `">=0.37"`, the README says why | LAD-376; LAD-368 (LADO's `ask_human` description says a round of questions is answered in one card, ladohq/lado#420); LADO 0.37.0 (2026-10-13, LAD-28 waiting card: an agent's open questions in one card, answered together, `POST /api/sessions/{name}/answers`) |
| 2026-10-11 | 0.8.1 | Two fixes from the session kit-tracker-jira-server (`BACKLOG.md`): `kit-budget`'s `flow_diagram.py` reads flows only from a kit's `flows/` (or a folder named `flows`), never `kit.yaml` or another file of the kit root; a kit without `flows/` (a skill-only kit) and a blueprint without skeletons have no flows, and `--out` and `--compare` then print `no flows in …` and exit 0; a kit with flows against a blueprint without skeletons still exits 2 (fixture tests). `lado-kit-format` ("Publishing") quotes the official marketplace's rule for naming the repository whole, with its exception: kits of the ladohq organisation are named `kit-<name>` | Session kit-tracker-jira-server, 2026-10-08: run create/tracker-jira-server, where the script exited 2 with `error: kit.yaml: states must be a non-empty mapping` and the supervisor ruled the diagram not applicable; run improve/tracker-jira-server, where the critic's F12.4 asked to rename `ladohq/kit-tracker-jira-server` and the human withdrew it at release; the marketplace's README, "Propose a kit" 4 (ladohq/marketplace 623296c) |
| 2026-10-11 | 0.8.0 | Read-only roles of LADO 0.34 for the kits kit-builder writes and checks: `lado-kit-format` ("Read-only roles") gives `read_only: true` to a role that only reads, runs checks and reports through artifacts and notes, never to one that writes or commits a file or a lead that spawns workers or starts runs; no effect on a supervisor that does not lead; no sandbox, so the role's text still says what it must not change; the kit no longer runs on Codex CLI and its README says so; "The LADO a kit with `expects` or `read_only` needs" asks `>=0.34`, which `lado kits check` does not warn about. `kit-interview` asks who must not change the repository and maps it to `read_only`, the blueprint template has "role (read-only)"; `kit-rubric` known hole 7 (a checking role not read-only, criterion 12; read-only on a role that edits, commits or spawns, criterion 5; `>=0.34` missing, by hand, criterion 10; README silent on Codex CLI, criterion 11), the report quotes the check's `read-only roles: …` line; the author takes `read_only` from section 3, the critic quotes that line; `kit-budget` does not count `read_only` (fixture test). kit-builder's own roles stay without `read_only` (the critic commits its reports, the supervisor leads and spawns), so it stays on `lado: ">=0.30"` and runs on Codex CLI | LADO 0.34 (unreleased; read-only roles, LADO commits 34ba5ce..259e1e5): `kits.AGENT_KEYS`, LADO's README and AGENTS.md "Read-only roles"; `lado kits check` of LADO main on a fixture kit prints `read-only roles: reviewer` and no warning for a missing `dependencies.lado` |
| 2026-10-09 | 0.7.0 | `expects.commands` of LADO 0.30 for the kits kit-builder writes and checks: `lado-kit-format` ("Commands from outside the kit") puts a CLI every project needs in `expects.commands` and a project-dependent one (e.g. `gh` with the host from settings) in the project's settings, which the kit's text checks; "The LADO a kit with `expects` needs" (`>=0.30` with commands, `>=0.29` with only skills) and how the author takes `expects` from blueprint section 3 and keeps README in step; a kit expects no skill it declares; the `0.27` bindings say "from 0.27 on". `kit-interview` maps the **Tools** answer, the blueprint template has "command (expects)" and "skill of another kit (expects)"; `kit-rubric` known hole 6 (a command run but not expected, one expected that only some projects need, `>=0.30` missing), criterion 10 and known hole 6 quote `lado kits check` for a skill of another kit not expected and for `dependencies.lado` below what `expects` needs; the critic quotes the check's `expects …` lines; `kit-budget` does not count `expects.commands`. kit-builder itself expects `uv` and needs `lado: ">=0.30"` | LADO 0.30 (`expects.commands`, LADO commit dce4397); the human's requirements K1–K6 (2026-10-08) and decision on K6 (2026-10-09); the run `fix/expects-commands` |
| 2026-10-08 | 0.6.0 | `expects.skills` of LADO 0.29 for the kits kit-builder writes and checks: `lado-kit-format` says a published skill goes in `dependencies.skills` and one another kit of the session brings (a companion kit without agents, e.g. a tracker) in `expects.skills`, which needs `lado: ">=0.29"` and a README that names the bringing kit with its `lado start` command; `kit-rubric` criterion 10 finds an expected skill with no kit named, one that is a published package, and `expects` under `>=0.29`, and a pass reads an expected skill from the kit the README names; the blueprint template and `kit-interview` map a skill of another kit to `expects.skills`; `kit-budget` does not count it. kit-builder itself stays on `>=0.27` | LADO 0.29 (`expects` in `kit.yaml`, LADO commit 68b5a10); the human's task "kit-builder: поддержка `expects`"; the run `fix/expects` (review: 9 of 9 ACs, no findings) |
| 2026-10-08 | 0.5.0 | The format of LADO 0.27 (R13), for LADO 0.27 only (`dependencies.lado: ">=0.27"`): the flows name artifacts in `produces` and `reads` instead of `needs` (`blueprint`, `plan`, `assessment`, `build-report`, `evaluation`; `improve.evaluate` reads `assessment` as the base of its first re-evaluation); `BLUEPRINT.md` and the reports stay files and their artifacts are written from the committed file, by whoever commits a change to it (the author after section 4); the lead passes the file by its absolute path in the run's worktree; the blueprint's diagrams (`blueprint-<flow>.svg`) and the built flows' (`built-<flow>.svg`) are attached on every report; notes are short. `lado-kit-format` replaces "Notes and `needs`" with "Artifacts" (artifact or note, names from the user's process) and takes the author's fix of a failed release; `kit-rubric` criteria 2, 4, 8 in artifacts, `needs` a high finding with its migration; `kit-interview` asks which results are read later and by whom, the template names each step's `produces` and `reads`; `kit-archetypes` are practices to take, combine or depart from; `flow_diagram.py` refuses `needs` | LADO 0.27 replaces `needs` with `reads` (`docs/design/artifacts.md` of LADO, "Flows"; the brief `kits-artifacts.md` of LADO, section kit-builder); the design of the run `feature/artifacts-format` and the human's six decisions in it, with the architect's review |
| 2026-10-06 | 0.4.0 | Flow diagram (R12): `kit-budget/scripts/flow_diagram.py` draws each flow as SVG and compares `flows/` with flow skeletons in `BLUEPRINT.md` section 2 (template in `kit-interview`); the supervisor commits the drawn skeletons in `blueprint-flows/` and points the human to them at `design_ok` and `plan_ok`; the author compares before reporting; the critic draws the built flows into its report and lists each difference under "Not traced". In `kit-budget`, not a sixth skill, to keep "Own skills" green. Then the fixes of the self-evaluation of 0.4.0 (R8, R11, R12): the release procedure moved from the supervisor into `lado-kit-format` ("Releasing"), where a failure the environment causes goes to the human with bounded retries and only a kit fault goes to the author, a refused fast-forward is read by its cause, kit text the start branch brings in at release goes back through `evaluate`, and a report-only run is merged only when it touches `kit-reports/` alone (else the report alone, or the human's yes); the verdict blocks on a `--compare` difference, counts a similar pair as a criterion-6 finding and gives no verdict on an environment failure; `triage` gives skeletons to every blueprint without them, shows a restored one whole at `plan_ok` and starts a revised plan with what changed; `kit-interview` wins over `grilling` on round format and scope; a red measure goes to the human through the lead; repeats cut in the critic and history in `kit-budget` | The supervisor's task for the flow diagram; ported from the Tessera kit-builder's `render_workflow_diagram.py`; `kit-reports/kit-builder-0.4.0-2026-10-06.md`: F3.1 high, F2.1, F2.2, F3.2, F3.3, F4.1, F4.2, F5.1, F5.2, F12.1 medium, F3.4, F6.1, F7.1, F9.1 low, and the human's answers to its five questions. Round 2, from the re-evaluation: the rule for a failure from outside the kit's files is one section of `lado-kit-format` ("When a check or command fails") that the author, the critic (every check, `assess` included) and the release point to, with no copy in `kit-rubric`; a release stopped by the environment or at the retry bound stays in `release` (finish by hand with `lado flow-set … done`, or cancel); an existing tag sends the version back to step 1; the merged-text test uses `kit-rubric`'s kit text; a report-only run takes only its own report paths and commits only those, and a conflict there goes to the human; "Changed since the plan the author last built"; the author changes no merged kit text and reports `blocked` when it contradicts the blueprint; the supervisor looks facts up itself, never through a sub-agent; README's `evaluate` merge; R8 on `author` and `evaluate.evaluate` | `kit-reports/kit-builder-0.4.0-2026-10-06.md` (re-evaluation of 2bc37d1): F2.2 still open, F3.5, F3.6, F3.8, F5.3, F7.2, F12.2 medium, F3.7, F6.2 low, F3.9, F3.10, F12.3 missed earlier, the R8 trace note, and the human's answers to its three questions |
| 2026-10-06 | 0.3.0 | Critic recall and one verdict rule (R6, R7, R11): every pass reads the dependency skills the roles list and checks five known holes by name; `improve.assess` is always a full evaluation; before `approved` one full pass over every file the diff touched; one verdict rule in `kit-rubric`, where the stop rule is advice for the release gate, not a block; the card says what the count covers. Also `kit-rubric` on the author and the supervisor, `mattpocock-skills` narrowed to `grilling` and `writing-for-agents`, a blueprint names its archetype without the skill's name; `lado-kit-format` states that every skill from outside the kit a role uses is declared in `dependencies.skills` by its own folder | `BACKLOG.md`, "Experiment: kit-builder 0.1.0 against 0.2.0 on lado-dev": 11 and 20 findings by the same critic on near-equal kits, the `brainstorming` high found on 0.9.1 and not on 0.9.4, five fixed findings missed by the first assessment, `approved` with "stop rule not met: 1 medium", 9 changed-text findings read against 11 full ones; "Skills kit-builder 0.2.0 uses" |
| 2026-10-06 | 0.2.0 | Fixes of the self-evaluation (R6, R8, R11): `improve.build` takes later visits, section 4 and a revised plan; the author resolves a release conflict; the re-evaluation base is in the plan; `improve` starts from the last report of the kit's content; the human's own changes have a place in the plan; the options at the loop limit; the publishing convention and "what is left" back | `kit-reports/kit-builder-0.2.0-2026-10-06.md` (re-evaluation against 0.1.0): F5.1 high, F2.1, F2.2, F2.3, F7.1, F7.2, F8.1 medium, the cut-rule check |
| 2026-10-06 | 0.2.0 | `kit-budget` (R5): the lead's prompt gets its own limit (1000 words), similar paragraphs by content-word Jaccard (55%) instead of exact repeats; the author's "cut → where the rule is now" table | The human's notes on lado-dev 0.9.1–0.9.4: roles squeezed to 799 words broke text, the duplicate detector dodged by rewording |
| 2026-10-06 | 0.2.0 | Re-evaluation in `kit-rubric` (R6): review of the diff against the previous report, cut-rule check, "Missed earlier", stop rule; one-pass findings confirmed by the critic kept; the report in the run's human language | The human's notes on lado-dev 0.9.1–0.9.3: 13 → 7 → 7 findings with no end in sight, "with the log outside the tree" and fix F5.3 lost in cuts, two confirmed findings dropped by "2 of 3", the first report in English in a `ru` run |
| 2026-10-06 | 0.2.0 | Flow `improve` (R11), the branch "Existing kit" of `kit-interview`; the shared rules of build, evaluate and release moved into the roles | The human's notes on the session over the kit lado-dev 0.9.1–0.9.4: fixes assembled outside a run, tags outside `release`, "nothing justifies the yellow measures" in every report |
