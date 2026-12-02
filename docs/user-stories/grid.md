# GRID Domain - User Stories

**Domain:** GRID (plateau representation and boundary enforcement)
**Architecture references:** arc42 Ch.4 (Grid Boundary Context), Ch.5 (Grid Entity, Boundary Service), Ch.6 §6.4.2 (Boundary Violation runtime flow), Ch.1 §1.1 (Boundary Constraint requirement)

---

## GRID-STORY-001 (Original) - Core

**AS A** mission operator
**I WANT** the rover to stay within the plateau when I issue a move command that would take it outside
**SO THAT** the rover is never lost and the system remains in a known, valid state

**Architecture reference:** Ch.4 Grid Boundary Context; Ch.5 Grid Entity (`is_within_bounds`), Boundary Service (`validate_move`); Ch.6 §6.4.2; Ch.1 §1.1 Boundary Constraint

### SCENARIO 1: Move blocked at the north wall

**Scenario ID:** GRID-STORY-001-S1

**GIVEN**
* A 5×5 plateau (valid coordinates 0–5 inclusive)
* A rover at position (3, 5) facing N

**WHEN**
* The command M is applied

**THEN**
* The rover's position remains (3, 5)
* The rover's heading remains N

### SCENARIO 2: Move blocked at the east wall

**Scenario ID:** GRID-STORY-001-S2

**GIVEN**
* A 5×5 plateau (valid coordinates 0–5 inclusive)
* A rover at position (5, 2) facing E

**WHEN**
* The command M is applied

**THEN**
* The rover's position remains (5, 2)
* The rover's heading remains E

### SCENARIO 3: Move blocked at the south wall

**Scenario ID:** GRID-STORY-001-S3

**GIVEN**
* A 5×5 plateau (valid coordinates 0–5 inclusive)
* A rover at position (1, 0) facing S

**WHEN**
* The command M is applied

**THEN**
* The rover's position remains (1, 0)
* The rover's heading remains S

### SCENARIO 4: Move accepted when the target cell is on the boundary

**Scenario ID:** GRID-STORY-001-S4

**GIVEN**
* A 5×5 plateau (valid coordinates 0–5 inclusive)
* A rover at position (4, 4) facing E

**WHEN**
* The command M is applied

**THEN**
* The rover's position is (5, 4)
* The rover's heading remains E

---

## Decomposition (implementation order: INFRA → BE → FE)

### INFRA - Infrastructure

#### GRID-INFRA-001.1: Grid entity available as part of the runnable package

**AS A** developer
**I WANT** `mars_rover.domain.entities.Grid` to be importable within the existing package structure
**SO THAT** boundary validation is available inside the Docker container, exercised via `docker run` and tested via pytest in Docker

**Architecture reference:** Ch.7 §7.4.2 Project Structure; Ch.5 Grid Entity; ADR-003 (stateless)

##### SCENARIO 1: Grid entity imports cleanly

**Scenario ID:** GRID-INFRA-001.1-S1

**GIVEN**
* The `mars_rover` package is installed in the virtual environment

**WHEN**
* A Python process runs `from mars_rover.domain.entities import Grid`

**THEN**
* The import succeeds with no errors

> Data-store and events INFRA stories are N/A: the system is stateless (ADR-003). Monitoring is deferred to Module 4 (CI/CD).

---

### BE - Backend (pure domain logic)

#### GRID-BE-001.1: Implement bounds check on the Grid entity

**AS A** developer
**I WANT** `Grid.is_within_bounds(position)` to return `True` for valid coordinates and `False` for coordinates outside 0..max_x and 0..max_y
**SO THAT** the Boundary Service can decide whether a move is legal

**Architecture reference:** Ch.5 Grid Entity (`is_within_bounds`), Position value object; Ch.4 Grid Boundary Context

##### SCENARIO 1: Position inside the grid is valid

**Scenario ID:** GRID-BE-001.1-S1

**GIVEN**
* A Grid with max_x=5, max_y=5

**WHEN**
* `is_within_bounds(Position(3, 3))` is called

**THEN**
* It returns `True`

##### SCENARIO 2: Position on the upper boundary is valid

**Scenario ID:** GRID-BE-001.1-S2

**GIVEN**
* A Grid with max_x=5, max_y=5

**WHEN**
* `is_within_bounds(Position(5, 5))` is called

**THEN**
* It returns `True`

##### SCENARIO 3: Position beyond max_x is invalid

**Scenario ID:** GRID-BE-001.1-S3

**GIVEN**
* A Grid with max_x=5, max_y=5

**WHEN**
* `is_within_bounds(Position(6, 3))` is called

**THEN**
* It returns `False`

##### SCENARIO 4: Negative coordinate is invalid

**Scenario ID:** GRID-BE-001.1-S4

**GIVEN**
* A Grid with max_x=5, max_y=5

**WHEN**
* `is_within_bounds(Position(2, -1))` is called

**THEN**
* It returns `False`

---

#### GRID-BE-001.2: Boundary Service silently rejects an out-of-bounds move

**AS A** developer
**I WANT** the `Boundary Service` (or `MovementService` calling `is_within_bounds`) to leave the rover unchanged when a forward move would exit the grid
**SO THAT** the rover remains at its last valid position with no exception thrown during normal boundary contact

**Architecture reference:** Ch.5 Boundary Service (`validate_move`), Movement Service; Ch.6 §6.4.2 Boundary Violation; Ch.1 §1.1 Boundary Constraint

##### SCENARIO 1: Rover stays put when move would exceed north wall

**Scenario ID:** GRID-BE-001.2-S1

**GIVEN**
* A Grid with max_x=5, max_y=5
* A Rover at Position(3, 5) with heading N

**WHEN**
* `MovementService.execute_command(rover, grid, Command.MOVE)` is called

**THEN**
* The returned rover's position is Position(3, 5)
* The returned rover's heading is N

---

### FE - Frontend (CLI)

#### GRID-FE-001.1: CLI reports the blocked position when a move hits the boundary

**AS AN** operator
**I WANT** the CLI to print the last valid position when a command sequence includes a move that would breach the grid boundary
**SO THAT** I can see exactly where the rover stopped

**Architecture reference:** Ch.5 CLI Adapter (Output Printer); Ch.3 §3.5.1 Primary Interface; Ch.6 §6.4.2

##### SCENARIO 1: Boundary-hitting sequence prints the last valid position

**Scenario ID:** GRID-FE-001.1-S1

**GIVEN**
* The command `python -m mars_rover 5 5 5 5 N M`

**WHEN**
* It runs

**THEN**
* It prints `5 5 N` to standard output
