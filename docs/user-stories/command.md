# COMMAND Domain - User Stories

**Domain:** COMMAND (parse and execute command sequences)
**Architecture references:** arc42 Ch.3 (Context & Scope), Ch.4 (Command Processing Context), Ch.5 (Command Parser, Command Orchestrator), Ch.6 (Runtime View)

---

## COMMAND-STORY-001 (Original) - Core

**AS AN** operator
**I WANT** to submit a command string of L, R and M
**SO THAT** the rover executes the whole sequence and reports its final position and heading

**Architecture reference:** Ch.4 Command Processing Context; Ch.5 Command Parser + Command Orchestrator; Ch.6 command-execution sequence

### SCENARIO 1: Execute a valid command sequence

**Scenario ID:** COMMAND-STORY-001-S1

**GIVEN**
* A 5x5 plateau (upper-right corner 5 5, lower-left 0 0)
* The rover starts at position 1 2 facing N

**WHEN**
* I submit the command string "LMLMLMLMM"

**THEN**
* The rover's final position is 1 3
* The rover's final heading is N

### SCENARIO 2: An empty command sequence leaves the rover unchanged

**Scenario ID:** COMMAND-STORY-001-S2

**GIVEN**
* The rover starts at position 3 3 facing E

**WHEN**
* I submit an empty command string ""

**THEN**
* The rover's final position is 3 3
* The rover's final heading is E

---

## Decomposition (implementation order: INFRA -> BE -> FE)

### INFRA - Infrastructure (adapted: stateless kata, no DB/events)

#### COMMAND-INFRA-001.1: Package the rover as a runnable Python module

**AS A** developer
**I WANT** the rover to run as a Python package entry point (`python -m mars_rover`)
**SO THAT** it runs inside a Docker container via `docker build` / `docker run` and the test suite runs via pytest in Docker
**Architecture reference:** Ch.7 Deployment View; ADR-003 (stateless), ADR-004 (CLI-first)

##### SCENARIO 1: The module runs via -m

**Scenario ID:** COMMAND-INFRA-001.1-S1

**GIVEN**
* The mars_rover package is available on the path

**WHEN**
* I run `python -m mars_rover 5 5 1 2 N LMLMLMLMM`

**THEN**
* The entry point executes with no import errors and prints a result line

> Data-store and events INFRA stories are N/A: the system is stateless (ADR-003). Monitoring is deferred to Module 4 (CI/CD).

### BE - Backend (pure domain logic)

#### COMMAND-BE-001.1: Parse a command string into commands

**AS A** developer
**I WANT** to parse a string like "LMR" into an ordered list of L/R/M commands
**SO THAT** the execution engine can process them in order
**Architecture reference:** Ch.5 Command Parser (Command Processing Context)

##### SCENARIO 1: Parse valid characters

**Scenario ID:** COMMAND-BE-001.1-S1

**GIVEN**
* The input string "LMR"

**WHEN**
* The command parser runs

**THEN**
* It returns the ordered commands [LEFT, MOVE, RIGHT]

#### COMMAND-BE-001.2: Execute a parsed sequence against the rover and grid

**AS A** developer
**I WANT** to apply a parsed command sequence to the rover within the grid
**SO THAT** the rover reaches the correct final state with boundaries respected
**Architecture reference:** Ch.5 Command Orchestrator, Movement Service, Boundary Service

##### SCENARIO 1: Sequence produces the correct final state

**Scenario ID:** COMMAND-BE-001.2-S1

**GIVEN**
* A rover at 1 2 N on a 5x5 grid

**WHEN**
* The parsed commands for "LMLMLMLMM" are executed in order

**THEN**
* The final state is 1 3 N

### FE - Frontend (CLI; the kata has no GUI)

#### COMMAND-FE-001.1: Accept the command string via the CLI

**AS AN** operator
**I WANT** to pass the grid size, start position and command string as CLI arguments
**SO THAT** I can run the rover from the terminal and read the result
**Architecture reference:** Ch.5 CLI Adapter (Argument Parser, Output Printer)

##### SCENARIO 1: The CLI prints the final position

**Scenario ID:** COMMAND-FE-001.1-S1

**GIVEN**
* The command `python -m mars_rover 5 5 1 2 N LMLMLMLMM`

**WHEN**
* It runs

**THEN**
* It prints "1 3 N" to standard output
