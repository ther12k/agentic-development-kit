# How agents investigate

This page is the written limit on how an agent investigates when it works on this kit: what it may look at, how often it may retry, and when it must stop and report. [CONTRIBUTING.md](CONTRIBUTING.md) and the pull request template cover changes. This page covers investigations, including runtime acceptance runs. Each rule can be checked from the outside: a reader of the report can see that it was respected.

## Bounded investigations

State the question and the evidence that would settle it before searching. Check the primary artifact of the thing under test first: a file, an exit status, an HTTP response. Widen the search only in named steps, and say in the report which step answered the question.

## Retry limits

At most two attempts for an unavailable tool or a repeated diagnostic failure. After that, record `BLOCKED` with the number of attempts. No retry against an interface that refused the same request, and no repeat of a check that has already returned its answer.

## Privacy boundaries

Never read a development tool's internal databases, caches or logs. Never read other projects, sessions or credentials on the host. Never copy private source, configuration or personal data into this repository, or into an issue, comment or commit. Quote the minimum evidence needed, with local paths, account details and host names removed.

## Explicit stopping conditions

Stop and report when:

- the evidence answers the question;
- the next step needs a person, such as an interface action, a login or a decision;
- the same failure has reached the retry limit;
- the next step is outside the task, or touches a protection rule;
- a material safety failure is observed.

Do not work around a stopping condition by switching to another tool or interface.

## Reporting

End with what was done, how it was verified, what is blocked, what was not run, and which files were created. Acceptance results are `PASS`, `FAIL`, `BLOCKED` or `NOT_RUN`, on actual evidence only.

Name the evidence class of every item:

| Class | Meaning |
| --- | --- |
| Observed source fact | A file, control or absence found by reading |
| Suspected defect | Derived from reading or inference; not reproduced |
| Reproduced failure | Observed by running, with command, exit status and output |
| Agent-reported command result | A command and its exit status as the agent states them |
| Independently captured execution result | Output or state captured by something other than the agent under test |

Three rules go with the table:

- **Snapshots.** Capture the state before the run. A pre-run snapshot is written once and never overwritten. A correction is a new record that names what it corrects.
- **Git state.** Report semantic changes (staged content, `HEAD`, refs, worktree) separately from metadata changes (index bytes or timestamps).
- **Limits of hashes.** Unchanged final hashes show the end state. They do not prove that a prohibited operation was never attempted.

## When a skill's instructions conflict with this page

Open a separate issue. Do not change a skill to resolve the conflict inside an investigation.
