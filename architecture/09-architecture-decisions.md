# 9. Architecture Decisions

## ADR-001: Pure domain core with a thin I/O layer (hexagonal)

**Status:** Accepted

**Context:**
The Mars Rover system receives a grid size, a starting position and heading, and
a command sequence (L / R / M), and must output the rover's final position and
heading. The logic is fully deterministic and self-contained. We want it easy to
unit-test (Module 5 - TDD) and easy to expose later as a small API (Module 4 -
deployment).

**Decision:**
Implement the rover logic as a pure domain core (command parsing, movement and
rotation, grid boundaries) with no I/O and no external dependencies, using only
the Python 3.12 standard library. All input/output (CLI now, HTTP API later)
lives in a thin adapter layer around the core.

**Rationale:**
- Deterministic pure functions are trivial to test - no mocks needed.
- No dependencies means fast, simple, and no supply-chain risk.
- The same core can sit behind a CLI today and an HTTP/Lambda handler later
  (Module 4) without changing any domain logic.
- The split mirrors the bounded contexts: command parsing, movement, grid.

**Consequences:**
- Side effects (reading input, printing output) must stay out of the core.
- The adapter layer owns formatting and validation of raw input.
- Slightly more structure than a single script, but far easier to test and deploy.
