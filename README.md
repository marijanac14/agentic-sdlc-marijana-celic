# Mars Rover

A console implementation of the classic **Mars Rover** kata. A rover is placed on a
rectangular plateau, given a string of commands (`L`, `R`, `M`), and reports its
final position and heading. A move that would take it off the plateau is ignored and
the rover stays put.

Built end to end with AI agents (Kiro CLI) following the Agentic SDLC workflow: Git,
arc42 architecture, DDD user stories, a Dockerised CI/CD pipeline, and strict
Test-Driven Development.

## What it does

- **Input:** grid size, start position and heading, and a command string — e.g. `5 5 1 2 N LMLMLMLMM`
- **Commands:** `L` and `R` rotate 90° left / right; `M` moves one cell forward in the current heading.
- **Boundaries:** a move that would leave the grid is rejected; the rover keeps its last valid position.
- **Output:** the final state as `x y H` — e.g. `1 3 N`.

## Tech stack & architecture

- **Python 3.12**, standard library only. **pytest** for tests.
- **Docker** for build and test; **GitHub Actions** for CI.
- Layered (hexagonal) design, per the arc42 architecture:
  - `domain/` — entities and value objects (`Rover`, `Grid`, `Position`, `Heading`, `Command`) and the `MovementService`
  - `application/` — the command parser and the `CommandOrchestrator`
  - `adapters/` — the command-line interface
- The full architecture (arc42 chapters + C4 diagrams) and user stories live under `docs/`.

## Build and run (Docker)

```bash
docker build -t kata-tests .
docker run --rm kata-tests python -m mars_rover 5 5 1 2 N LMLMLMLMM
# -> 1 3 N
```

## Run the tests

```bash
docker build -t kata-tests .
docker run --rm kata-tests
```

Locally, with the development environment:

```bash
pip install -r requirements.txt
PYTHONPATH=src python -m pytest tests/ -v
```

## Documentation

The full documentation (architecture + user stories) is published with Sphinx at:

**https://marijanac14.github.io/agentic-sdlc-marijana-celic/**

## Project structure

```text
src/mars_rover/
├── __main__.py        # CLI entry point (python -m mars_rover)
├── domain/            # entities.py, services.py
├── application/       # command_parser.py, orchestrator.py
└── adapters/          # cli.py
tests/                 # one test per user-story scenario
docs/                  # architecture/ + user-stories/ + Sphinx site
Dockerfile             # python:3.12-slim; builds the image and runs pytest
.github/workflows/     # ci.yml (tests) + docs-deploy.yml (Sphinx -> GitHub Pages)
```

## Author

**Marijana Celic** — LabSoft "Agentic SDLC: Building a Software Factory" course.
