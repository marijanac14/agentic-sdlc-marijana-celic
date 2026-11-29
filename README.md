# Agentic SDLC: Building a Software Factory

This repo is my work for the **Agentic SDLC** course. Across the modules I build
a small "software factory" - a set of AI agents (run with the Kiro CLI) that
automate different parts of the software development lifecycle, from the Git
workflow to testing. Each module adds one agent and the practices around it.

## Course Progress

- [ ] Module 1: Git - workflow agent
- [ ] Module 2: Software Architecture - arc42 design agent
- [ ] Module 3: Software Requirements - user story derivation agent
- [ ] Module 4: CI/CD - deployment pipeline agent
- [ ] Module 5: TDD/BDD - multi-agent test system
- [ ] Module 6: Final Project - individual kata using all agents

## Tooling

- Python 3.12 (virtual environment in `.venv`)
- Pre-commit hooks: black, isort, ruff, bandit, detect-secrets, plus a commit-message format check
- Agents live in `.kiro/agents/` and run with `kiro-cli --v2 --agent <name>`
- GitHub operations through the `gh` CLI

## Git conventions

Every change starts from a GitHub Issue and reaches `main` through a reviewed Pull Request.

- **Commits:** `#<issue> <type>(<scope>): <description>` - e.g. `#1 feat(git-agent): add git workflow agent`
- **Branches:** type prefix, e.g. `feature/git-agent`, `fix/...`, `chore/...`
