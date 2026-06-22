# End-to-End Test Coverage

> Functional/scenario coverage of the live app surface — not source-line coverage.

**Mode:** greenfield — broad first-time coverage

## Summary

- Existing tests in repo: **0**
- Candidate scenarios: **20** → kept after filtering: **13** (dropped 7)
- Verified live & committed: **7** · discarded 2 · failed 4
- Verify rate: **53.8%**

## Functional surface coverage

- Discovered interactive elements: **0**
- Exercised by a verified test: **0** (**0.0%**)

## Coverage by feature

| Feature | Proposed | Verified |
|---|---|---|
| Add todo | 1 | 1 |
| Add todo – validation | 1 | 0 |
| Add todo – edge whitespace | 1 | 0 |
| Toggle todo | 1 | 1 |
| Delete todo + undo toast | 1 | 1 |
| Undo delete | 1 | 0 |
| Undo toast expiry | 1 | 1 |
| Filter – Active | 1 | 0 |
| Filter – Completed | 1 | 0 |
| Toggle-all | 1 | 1 |
| Toggle-all – indeterminate | 1 | 0 |
| Clear completed | 1 | 0 |
| Inline edit – save with Enter | 1 | 0 |
| Inline edit – cancel with Escape | 1 | 0 |
| Inline edit – empty discard | 1 | 0 |
| Due date on task | 1 | 0 |
| Client-side routing – Forms | 1 | 1 |
| Forms – create entry (minimal) | 1 | 1 |
| Forms – required field validation | 1 | 0 |
| Forms – email validation | 1 | 0 |

## Coverage by criticality

| Criticality | Proposed | Verified |
|---|---|---|
| HIGH | 17 | 6 |
| MEDIUM | 3 | 1 |
| LOW | 0 | 0 |

## Coverage by scenario type

| Type | Proposed | Verified |
|---|---|---|
| HAPPY | 12 | 6 |
| NEGATIVE | 4 | 0 |
| EDGE | 4 | 1 |

**Coverage gaps (no scenario of this type yet):**
- Add todo: missing NEGATIVE, EDGE
- Add todo – edge whitespace: missing NEGATIVE
- Add todo – validation: missing EDGE
- Clear completed: missing NEGATIVE, EDGE
- Client-side routing – Forms: missing NEGATIVE, EDGE
- Delete todo + undo toast: missing NEGATIVE, EDGE
- Due date on task: missing NEGATIVE, EDGE
- Filter – Active: missing NEGATIVE, EDGE
- Filter – Completed: missing NEGATIVE, EDGE
- Forms – create entry (minimal): missing NEGATIVE, EDGE
- Forms – email validation: missing EDGE
- Forms – required field validation: missing EDGE
- Inline edit – cancel with Escape: missing EDGE
- Inline edit – empty discard: missing NEGATIVE
- Inline edit – save with Enter: missing NEGATIVE, EDGE
- Toggle todo: missing NEGATIVE, EDGE
- Toggle-all: missing NEGATIVE, EDGE
- Toggle-all – indeterminate: missing NEGATIVE
- Undo delete: missing NEGATIVE, EDGE
- Undo toast expiry: missing NEGATIVE

## Scenarios not verified (not committed as tests)

These flows were proposed but could not be turned into a trustworthy test — surfaced here for visibility, not silently dropped.

| Scenario | Status | Why |
|---|---|---|
| SC-008 · Filter tasks by 'Active' shows only incomplete tasks | discarded | test has no assertion — cannot validate behavior |
| SC-012 · Clear completed tasks removes all done items | discarded | test has no assertion — cannot validate behavior |
| SC-013 · Double-click to inline-edit a task and save with Enter | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-014 · Cancel inline edit with Escape key discards changes | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-020 · Submit form with invalid email shows validation error | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-016 · Add a task with a due date and confirm it appears | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |

## Run timing

Total: **58.4s** — P1 3.0s, P2 0.0s, P3 0.0s, P4 55.4s, P5 0.0s
