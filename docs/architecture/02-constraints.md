# 2. Architecture Constraints

## 2.1 Technical Constraints

### 2.1.1 Language and Runtime
- **Python 3.12**: Mandatory version for course consistency
- **Standard Library Only**: No external dependencies (pip packages) allowed
- **Cross-platform**: Must run on Linux (development environment) but should be portable

### 2.1.2 Development Environment
- **Virtual Environment**: `.venv` with Python 3.12
- **Pre-commit Hooks**: Must pass black, isort, ruff, bandit, detect-secrets, and commit message format checks
- **Git Conventions**: Must follow `#<issue> <type>(<scope>): <description>` commit format

### 2.1.3 Agent Framework
- **Kiro CLI**: Agents live in `.kiro/agents/` and run with `kiro-cli --v2 --agent <name>`
- **Module Integration**: Architecture must support integration with other course modules (Git workflow, arc42 design, etc.)

## 2.2 Business Constraints

### 2.2.1 Educational Context
- **Course Project**: This is a kata for the Agentic SDLC course, not a production system
- **Learning Focus**: Architecture must demonstrate clean patterns (hexagonal, pure domain) for educational value
- **Module Progression**: Design must accommodate incremental additions across course modules

### 2.2.2 Time and Scope
- **MVP Focus**: Minimum viable product that solves the core Mars Rover movement problem
- **Limited Complexity**: Avoid over-engineering; focus on demonstrating architectural principles
- **Future-proofing**: Design should allow for future extensions (HTTP API, Lambda deployment) but not implement them now

## 2.3 Architectural Constraints

### 2.3.1 Hexagonal Architecture (from ADR-001)
- **Pure Domain Core**: Business logic (movement, rotation, boundaries) must have zero I/O dependencies
- **Thin Adapters**: All I/O (CLI, future HTTP) must be in adapter layers around the core
- **Dependency Direction**: Adapters depend on domain; domain knows nothing about adapters

### 2.3.2 Testability Requirements
- **Pure Functions**: Domain logic must be implemented as pure, deterministic functions
- **No Mocks Needed**: Core should be testable without mocking external systems
- **TDD/BDD Ready**: Must support Module 5's test-driven development approach

### 2.3.3 Deployment Considerations
- **AWS Lambda Compatible**: Future deployment as serverless function requires stateless design
- **Event-Driven Potential**: Should accommodate event-based extensions (though not required now)
- **Configuration Externalization**: Any configuration (grid sizes, etc.) should be injectable

## 2.4 Quality Constraints

### 2.4.1 Performance
- **Low Latency**: Command processing should be near-instantaneous (simple deterministic calculations)
- **Minimal Memory**: Small memory footprint suitable for Lambda execution
- **No Persistence**: Stateless operation; no database or file storage required

### 2.4.2 Security
- **Input Validation**: All external inputs must be validated before reaching domain logic
- **No Secrets**: System handles no sensitive data or credentials
- **Code Security**: Must pass bandit and detect-secrets pre-commit hooks

### 2.4.3 Maintainability
- **Clear Separation**: Domain, application, and adapter layers clearly separated
- **Simple Dependencies**: Minimal coupling between components
- **Documentation**: ADRs and architecture documentation must be kept current

## 2.5 Integration Constraints

### 2.5.1 Module Integration
- **Git Module**: Must follow repository's Git conventions and branch/commit structure
- **CI/CD Module**: Should be deployable via pipeline (future)
- **Testing Module**: Must support comprehensive test suite

### 2.5.2 External Systems (Future)
- **API Gateway**: Should be able to sit behind AWS API Gateway with minimal changes
- **CLI Interface**: Must provide command-line interface for initial implementation
- **Event Sources**: Could accept commands from various sources (file, HTTP, queue) via adapters

## 2.6 Organizational Constraints

### 2.6.1 Development Process
- **GitHub Flow**: Changes start from Issues, go through Pull Requests to `main`
- **Branch Naming**: Must use type prefixes (`feature/`, `fix/`, `chore/`)
- **Code Review**: All changes require review before merging

### 2.6.2 Tooling Ecosystem
- **PlantUML**: Architecture diagrams must use C4 PlantUML notation
- **arc42 Template**: Must follow arc42 chapter structure for documentation
- **Markdown Format**: All documentation in Markdown with clear structure

## 2.7 Implied Constraints from Problem Domain

### 2.7.1 Rover Movement Physics
- **Discrete Grid**: Plateau is integer grid; no fractional positions
- **Cardinal Directions**: Four primary headings (N, E, S, W)
- **Orthogonal Movement**: Rover moves one cell at a time in cardinal directions
- **Boundary Enforcement**: Must prevent movement outside defined grid

### 2.7.2 Command Processing
- **Sequential Execution**: Commands processed in order with no parallelism
- **Deterministic Results**: Same inputs always produce same outputs
- **Error Handling**: Invalid commands or positions must be handled gracefully

## 2.8 Compliance Summary

| Constraint Category | Key Requirements | Impact on Architecture |
|-------------------|------------------|------------------------|
| **Technical** | Python 3.12, stdlib only, Kiro agents | Simple, dependency-free implementation |
| **Educational** | Clean architecture demonstration | Hexagonal pattern with pure domain core |
| **Testability** | Pure functions, no mocks needed | Domain logic isolated from I/O |
| **Deployment** | Lambda-ready, stateless | Thin adapters, configuration injection |
| **Process** | Git conventions, pre-commit hooks | Code quality and formatting enforced |
| **Documentation** | arc42, C4 diagrams, ADRs | Comprehensive architecture documentation |

These constraints collectively shape a system that is simple, testable, educational, and ready for incremental enhancement across the Agentic SDLC course modules.
