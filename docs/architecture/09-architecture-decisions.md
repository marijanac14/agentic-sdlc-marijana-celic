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

## ADR-002: Hexagonal ports and adapters pattern

**Status:** Accepted

**Context:**
Following ADR-001's pure domain core decision, we need a clear pattern for how the domain core interacts with external systems (CLI now, HTTP API later). The pattern should enforce dependency direction and make testing straightforward.

**Decision:**
Use the hexagonal (ports and adapters) architecture pattern. The domain core defines interfaces (ports) for required operations. Adapters implement these ports for specific technologies (CLI, HTTP). The domain core never depends on adapters; adapters depend on the domain.

**Rationale:**
- Clear separation of concerns: domain handles business rules, adapters handle I/O.
- Dependency inversion: high-level domain defines contracts, low-level adapters implement them.
- Testability: domain can be tested with fake adapters (in-memory test doubles).
- Flexibility: new adapters can be added without changing domain (CLI → HTTP → message queue).
- Educational value: demonstrates clean architecture pattern for the course.

**Consequences:**
- More interfaces/abstractions than direct function calls.
- Adapters must translate between external formats and domain models.
- Clear boundaries make component responsibilities obvious.

## ADR-003: In-memory stateless design with no persistence

**Status:** Accepted

**Context:**
The Mars Rover system processes discrete command sequences: given inputs, it produces outputs. There's no requirement to remember previous executions or maintain state between invocations. The system should be simple to deploy and scale.

**Decision:**
Design the system as stateless with in-memory processing only. No database, file storage, or other persistence mechanisms. Each command sequence execution is independent and self-contained.

**Rationale:**
- Simplicity: no persistence layer to design, implement, or maintain.
- Performance: in-memory operations are fast with no I/O overhead.
- Scalability: stateless design allows horizontal scaling (important for Lambda).
- Cost: no database costs, minimal infrastructure.
- Problem fit: rover commands are discrete operations with no need for historical data.
- Testability: no database to mock or set up for tests.

**Consequences:**
- Cannot track rover history or previous positions.
- Each execution must provide complete input (cannot resume partial command sequence).
- Suitable for AWS Lambda's ephemeral execution model.
- If future requirements need persistence, significant redesign would be needed.

## ADR-004: CLI-first implementation, serverless deployment later

**Status:** Accepted

**Context:**
The Agentic SDLC course progresses through modules: Module 1-3 focus on development practices (Git, architecture, requirements), Module 4 focuses on CI/CD and deployment. We need an implementation approach that supports this progression.

**Decision:**
Implement first as a command-line interface (CLI) for local execution. Design for easy evolution to serverless (AWS Lambda) deployment in Module 4. Keep the domain core independent of deployment model.

**Rationale:**
- Progressive enhancement: start simple, add complexity only when needed.
- Development speed: CLI is fastest to implement and test locally.
- Educational progression: matches course module sequence.
- Technical alignment: hexagonal architecture supports multiple frontends.
- Risk reduction: prove domain logic works before adding deployment complexity.
- Future-proof: CLI useful for testing even after HTTP API exists.

**Consequences:**
- Initial system only usable via command line.
- Must design adapters to be swappable (CLI vs HTTP).
- Deployment considerations (packaging, configuration) deferred to Module 4.
- CLI remains valuable for development and testing even with HTTP API.
