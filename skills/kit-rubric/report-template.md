# Kit report: <kit> <version>

- Date: <YYYY-MM-DD>
- Kit: <folder>, <how it was found: path given, or `lado kits show <name>`>
- Commit: <the commit evaluated, or "not a git repository">
- Evaluated by: kit-builder critic (layers a and b)
- Mode: <full, or re-evaluation against <previous report>, `git diff <base>`>
- Passes: <how the three passes ran>; <n> one-pass findings dropped, <k> kept as confirmed

## Summary

<!-- For the human (kit-rubric, "For the human"): plain words, no ids or codes, in the
run's human language. A few lines: what the kit is for and does, how it stands, the main
problems, then the list below. -->

Fix first:
1. <at most 5, most harmful first: what to change and why, in one plain line each>

The rest of the report is the detail behind this summary: findings are candidates to
weigh, not a pass/fail grade.

## Card

| Layer | Result |
|---|---|
| a. `lado kits check` | <OK, or the number of errors>; <n> warnings |
| a. Budget | <overall zone>; <each yellow or red measure with its value> |
| a. Flows | <n> drawn; <same as the blueprint's skeletons, <n> differences, or "no skeletons in BLUEPRINT.md" or "no BLUEPRINT.md"> |
| b. Rubric | <n> findings (<h> high, <m> medium, <l> low); <k> of 12 criteria without findings |
| Covers | <full evaluation of the whole kit, <n> files; or re-evaluation of the changed text, with a full pass over <n> files the diff touches, or without one> |
| Round | <create and improve only: 1, or 2 and later (only the change, only high findings); delete the row otherwise> |
| Stop rule | <re-evaluation in the flow `evaluate` only: holds, or not met: <h> high, <m> medium; delete the row otherwise> |

The count covers only what the row "Covers" names: a count of a re-evaluation and one of a
full evaluation are not comparable.

### `lado kits check <folder>`

```
<whole output>
```

Expects: <the `expects …` lines of the output, quoted (`expects skills: …`,
`expects commands: …`, each `warning: … expects command …` and the warning `expects.<key>
needs LADO <version> or newer; add dependencies.lado …`), or "none">.

Read-only: <the `read-only roles: …` line of the output, quoted, and the kit's
`dependencies.lado`, or "none">.

### Budget script (exit status <n>)

```
<whole output>
```

### Flows

<!-- One image per flow, from the report's folder of diagrams, then the whole output of
the flow script's `--compare` with its exit status; delete the block when there is no
skeleton to compare with. -->

![<flow>](<report name without .md>/<flow>.svg)

```
<whole output of --compare> (exit status <n>)
```

## Findings

<!-- One subsection per criterion, all 12, in this order. A criterion without findings
gets one line: what was checked and the quote that shows it is handled, or "Not
applicable" and why. Finding format: see the kit-rubric skill. In a re-evaluation,
only findings in the changed text, lost rules included. Criterion 0 only when the kit has
BLUEPRINT.md: one line per requirement, met (where) or a finding. -->

### 0. Requirements

### 1. Role boundaries

### 2. Handoffs between steps

### 3. Done and outcomes

### 4. Independent verification

### 5. Contradictions

### 6. Duplication

### 7. When to call the human

### 8. Loops on a later visit

### 9. Concision and why

### 10. Skill descriptions

### 11. Provider neutrality

### 12. Safety and scope

## Known holes

<!-- Each known hole of kit-rubric, checked by name: the finding id, or the quote that
shows the kit handles it, or "not applicable" and why. -->

| Known hole | Finding, or how the kit handles it |
|---|---|
| 1. Red check sent back with no environment cause considered | |
| 2. Work outside a flow, merge without a gate | |
| 3. Path outside the run's worktree | |
| 4. Verdict without a severity threshold | |
| 5. Dependency skill that writes or asks where its role must not | |
| 6. Commands out of step with `expects.commands` | |
| 7. Read-only roles out of step with what they do | |

## Not traced

<!-- Only when the kit has BLUEPRINT.md: elements no requirement names, yellow or red
measures it does not justify, and each difference between the flows and the blueprint's
skeletons, quoting the line the script printed. Otherwise delete this section. -->

## Previous findings

<!-- Re-evaluation only (kit-rubric, "Re-evaluation"), as are the next two sections; in a
full evaluation delete all three. Each finding of the previous report, RESOLVED or STILL
OPEN, with the quote or output that shows it. -->

## Cut rules

<!-- Each rule in a removed line of the diff: where it is now (file:line), or "lost" with
the finding id. "None removed" when the diff removes no rule. -->

| Removed rule (file:line at base) | Where it is now |
|---|---|

## Missed earlier

<!-- The flow `evaluate` only: findings in text the diff does not touch, in the finding
format. They do not block a verdict. "None" when there are none; otherwise delete the
section. -->

## Backlog

<!-- create and improve only (kit-rubric, "Rounds and verdict"): every finding left open
on `approved` and every finding in text the change does not touch, each as one plain line
(what it is and where), for the kit's BACKLOG.md. "None" when there are none; otherwise
delete the section. -->

## Left by the plan

<!-- improve only: findings the plan leaves, each with the human's reason from the plan.
Otherwise delete this section. -->

## Questions for the human

<!-- At most 3 decisions only the human can make, each in the form of kit-rubric "For the
human": the question in one line, the recommendation with why, the options with what
changes. Delete the section when there are none. -->

## Found on the way

<!-- Problems outside the kit, such as LADO itself (mark them `[lado]`). Delete the section
when there are none. -->
