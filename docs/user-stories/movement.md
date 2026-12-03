# MOVEMENT Domain - User Stories

**Domain:** MOVEMENT (rover rotation and forward translation)
**Architecture references:** arc42 Ch.4 (Rover Movement Context), Ch.5 (Rover Entity, Movement Service, Heading and Position value objects), Ch.6 (State Transitions §6.5.1)

---

## MOVEMENT-STORY-001 (Original) - Core

**AS A** mission operator
**I WANT** to rotate the rover left or right by 90°
**SO THAT** I can point it in any cardinal direction before issuing a move command

**Architecture reference:** Ch.4 Rover Movement Context; Ch.5 Rover Entity (`rotate_left`, `rotate_right`), Heading value object; Ch.6 §6.5.1 State Transitions

### SCENARIO 1: Four consecutive left turns return to original heading

**Scenario ID:** MOVEMENT-STORY-001-S1

**GIVEN**
* A rover with heading N

**WHEN**
* The commands L, L, L, L are applied in sequence

**THEN**
* After the first L the heading is W
* After the second L the heading is S
* After the third L the heading is E
* After the fourth L the heading is N

### SCENARIO 2: Right turns cycle N → E → S → W → N

**Scenario ID:** MOVEMENT-STORY-001-S2

**GIVEN**
* A rover with heading E

**WHEN**
* The commands R, R, R are applied in sequence

**THEN**
* After the first R the heading is S
* After the second R the heading is W
* After the third R the heading is N

---

## MOVEMENT-STORY-002 (Original) - Core

**AS A** mission operator
**I WANT** the rover to advance one cell in its current heading direction when I send M
**SO THAT** it moves across the plateau towards its target

**Architecture reference:** Ch.4 Rover Movement Context; Ch.5 Rover Entity, Movement Service (`execute_command`), Position value object; Ch.6 §6.3.2 Phase 3

### SCENARIO 1: Move north increments y by 1

**Scenario ID:** MOVEMENT-STORY-002-S1

**GIVEN**
* A rover at position (2, 2) facing N on a 5×5 plateau

**WHEN**
* The command M is applied

**THEN**
* The rover's position is (2, 3)
* The rover's heading remains N

### SCENARIO 2: A combined L-M sequence produces the correct position and heading

**Scenario ID:** MOVEMENT-STORY-002-S2

**GIVEN**
* A rover at position (1, 2) facing N on a 5×5 plateau

**WHEN**
* The commands L, M, L, M are applied in sequence

**THEN**
* The rover's final position is (0, 1)
* The rover's final heading is S

---

## Decomposition (implementation order: INFRA → BE → FE)

### INFRA - Infrastructure

#### MOVEMENT-INFRA-001.1: Package the domain module so rotation logic is importable

**AS A** developer
**I WANT** the `mars_rover.domain` package to be importable as part of the runnable module
**SO THAT** rotation and move logic can be exercised via `python -m mars_rover` inside a Docker container and tested via pytest in Docker

**Architecture reference:** Ch.7 §7.4.2 Project Structure; ADR-003 (stateless); ADR-004 (CLI-first)

##### SCENARIO 1: Domain package imports cleanly

**Scenario ID:** MOVEMENT-INFRA-001.1-S1

**GIVEN**
* The `mars_rover` package is installed in the virtual environment

**WHEN**
* A Python process runs `from mars_rover.domain.entities import Rover`

**THEN**
* The import succeeds with no errors

> Data-store and events INFRA stories are N/A: the system is stateless (ADR-003). Monitoring is deferred to Module 4 (CI/CD).

---

### BE - Backend (pure domain logic)

#### MOVEMENT-BE-001.1: Implement left and right rotation on the Rover entity

**AS A** developer
**I WANT** the `Rover` entity to expose `rotate_left()` and `rotate_right()` methods
**SO THAT** the Movement Service can apply L and R commands without knowing heading arithmetic

**Architecture reference:** Ch.5 Rover Entity, Heading value object (Heading enum N/E/S/W)

##### SCENARIO 1: rotate_left cycles heading correctly

**Scenario ID:** MOVEMENT-BE-001.1-S1

**GIVEN**
* A Rover initialised with heading N

**WHEN**
* `rotate_left()` is called

**THEN**
* `get_heading()` returns W

##### SCENARIO 2: rotate_right cycles heading correctly

**Scenario ID:** MOVEMENT-BE-001.1-S2

**GIVEN**
* A Rover initialised with heading E

**WHEN**
* `rotate_right()` is called

**THEN**
* `get_heading()` returns S

---

#### MOVEMENT-BE-002.1: Implement forward move on the Movement Service

**AS A** developer
**I WANT** the `MovementService.execute_command` to calculate the new `Position` when the command is M
**SO THAT** the rover advances one cell in its heading direction

**Architecture reference:** Ch.5 Movement Service (`execute_command`), Position value object; Ch.4 §4.2.1 Rover Movement Context

##### SCENARIO 1: Move north produces y+1

**Scenario ID:** MOVEMENT-BE-002.1-S1

**GIVEN**
* A Rover at Position(2, 2) with heading N

**WHEN**
* `MovementService.execute_command(rover, grid, Command.MOVE)` is called

**THEN**
* The returned rover's position is Position(2, 3)

##### SCENARIO 2: Move east produces x+1

**Scenario ID:** MOVEMENT-BE-002.1-S2

**GIVEN**
* A Rover at Position(0, 0) with heading E on a 5×5 grid

**WHEN**
* `MovementService.execute_command(rover, grid, Command.MOVE)` is called

**THEN**
* The returned rover's position is Position(1, 0)

##### SCENARIO 3: Move south produces y-1

**Scenario ID:** MOVEMENT-BE-002.1-S3

**GIVEN**
* A Rover at Position(3, 3) with heading S on a 5×5 grid

**WHEN**
* `MovementService.execute_command(rover, grid, Command.MOVE)` is called

**THEN**
* The returned rover's position is Position(3, 2)

##### SCENARIO 4: Move west produces x-1

**Scenario ID:** MOVEMENT-BE-002.1-S4

**GIVEN**
* A Rover at Position(2, 1) with heading W on a 5×5 grid

**WHEN**
* `MovementService.execute_command(rover, grid, Command.MOVE)` is called

**THEN**
* The returned rover's position is Position(1, 1)

---

### FE - Frontend (CLI)

#### MOVEMENT-FE-001.1: CLI passes rotation and move commands through to the domain

**AS AN** operator
**I WANT** L, R and M characters in my command string to reach the domain unchanged
**SO THAT** the final position and heading printed by the CLI reflect the correct rotation and translation

**Architecture reference:** Ch.5 CLI Adapter (Argument Parser, Input Sanitizer); Ch.3 §3.5.1 Primary Interface

##### SCENARIO 1: CLI correctly reports heading after rotations and a move

**Scenario ID:** MOVEMENT-FE-001.1-S1

**GIVEN**
* The command `python -m mars_rover 5 5 1 2 N LM`

**WHEN**
* It runs

**THEN**
* It prints `0 2 W` to standard output
