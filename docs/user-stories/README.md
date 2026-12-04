# User Story Inventory

**System:** Mars Rover Control System
**Architecture source:** arc42 documents in `docs/architecture/`

---

## Domain Map

Three bounded contexts are named in the architecture (Ch.4 Solution Strategy, Ch.5 Building Block View):

| Domain | Bounded Context | Key components (Ch.5) |
|--------|----------------|-----------------------|
| COMMAND | Command Processing | Command Parser, Command Orchestrator, Input Validator |
| MOVEMENT | Rover Movement | Rover Entity, Movement Service, Heading/Position value objects |
| GRID | Grid Boundary | Grid Entity, Boundary Service |

---

## Story Inventory

| Story ID | Domain | Title | Priority | File | Status |
|----------|--------|-------|----------|------|--------|
| COMMAND-STORY-001 | COMMAND | Submit and execute a command sequence | Core | command.md | ✅ Done |
| MOVEMENT-STORY-001 | MOVEMENT | Rotate rover left and right | Core | movement.md | ✅ Done |
| MOVEMENT-STORY-002 | MOVEMENT | Move rover forward one cell | Core | movement.md | ✅ Done |
| GRID-STORY-001 | GRID | Enforce plateau boundary on forward moves | Core | grid.md | ✅ Done |

---

## Pareto Analysis

This kata has 4 stories across 3 domains. All 4 are MVP-essential: without any one of them the rover either cannot move, cannot turn, or escapes the grid. Forcing a "20% core / 80% nice-to-have" label onto this set would be dishonest.

The single highest-leverage story is **MOVEMENT-STORY-002** (forward move): rotation and boundary enforcement are only meaningful once the rover can actually advance a cell.

Implementation order that minimises integration risk:

1. MOVEMENT-STORY-001 — rotation (pure heading logic, no grid needed)
2. MOVEMENT-STORY-002 — forward move (position arithmetic, still no grid needed)
3. GRID-STORY-001 — boundary enforcement (wraps the move with a validity check)
4. COMMAND-STORY-001 — command sequence (composes all three above)

---

## Progress

| File | Stories | Scenarios | Complete |
|------|---------|-----------|---------|
| command.md | COMMAND-STORY-001 + 3 sub-stories | 5 | ✅ |
| movement.md | MOVEMENT-STORY-001, MOVEMENT-STORY-002 + sub-stories | 8 | ✅ |
| grid.md | GRID-STORY-001 + sub-stories | 6 | ✅ |
