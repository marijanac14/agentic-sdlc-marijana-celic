# 8. Cross-cutting Concepts

## 8.1 Error Handling

Errors are categorized and handled at appropriate layers:

**Domain Errors**: Invalid moves (`OutOfBoundsError`), invalid commands (`InvalidCommandError`). Raised by domain services, caught by application layer, converted to user messages.

**Input Errors**: Malformed arguments, invalid data types (`ValidationError`). Caught in adapters before reaching domain.

**System Errors**: Unexpected failures (memory, etc.). Logged and handled gracefully.

Error flow: Component raises → Error Handler intercepts → appropriate adapter formats → user sees clear message. Each error type has a distinct exit code (CLI) or HTTP status (API).

## 8.2 Input Validation

Validation occurs at two levels:

**Adapter-level**: Syntax validation - correct data types, formats, ranges. Uses Python's built-in validation (`argparse`, `int()`, etc.).

**Domain-level**: Semantic validation - meaningful values within business context. Grid bounds checking, valid heading values.

Validation principle: Fail fast. Invalid inputs rejected before domain processing begins. Clear, actionable error messages guide users to correct their input.

## 8.3 Logging

Current implementation: Minimal. Errors go to stderr, output to stdout. No structured logging.

Future (Module 4): AWS CloudWatch integration. Structured JSON logs with:
- Request IDs for tracing
- Execution timing
- Command counts and types
- Error details with stack traces (development only)

Log levels: INFO for normal operations, WARNING for boundary cases, ERROR for failures. No DEBUG logging in production.

## 8.4 Testing Approach

**Unit Tests**: Domain components in isolation. Pure functions tested without mocks. High coverage (aim for 100% on domain logic).

**Integration Tests**: Adapters with domain core. CLI end-to-end tests. HTTP adapter tests (future).

**Property Tests**: Using Hypothesis to test edge cases - large grids, long command sequences, boundary conditions.

**Test Organization**: Mirror production structure. `tests/domain/`, `tests/application/`, `tests/adapters/`. Factory functions for test data creation.

Testing principle: Domain logic is thoroughly tested; adapters have smoke tests; integration tests cover main flows.

## 8.5 Configuration

No external configuration needed currently. All inputs come from command line.

Future considerations: Environment variables for deployment settings (log level, timeout values). JSON configuration file for complex scenarios (multiple rover types, custom grids).

Configuration principle: Convention over configuration. Sensible defaults, minimal required configuration.

## 8.6 Security

Simple security model: No authentication, no sensitive data.

Input validation prevents injection attacks. No external dependencies reduces supply chain risk.

Future API deployment: API Gateway API keys for basic access control. Environment variables (not hardcoded) for any future secrets.

## 8.7 Monitoring

Current: Exit codes indicate success/failure. User observes output directly.

Future: CloudWatch metrics for Lambda invocations, duration, errors. Custom metrics for command counts, grid sizes. Simple health check endpoint.

Monitoring principle: Start simple, add observability as needed for operations.

## 8.8 Internationalization

Not applicable. The system uses English for commands (L/R/M) and headings (N/E/S/W). Error messages in English. No localization requirements.

## 8.9 Code Quality

Enforced by pre-commit hooks: black (formatting), isort (imports), ruff (linting), bandit (security), detect-secrets.

Code reviews required for all changes. Git conventions enforced (issue-linked commits, type prefixes).

Documentation: ADRs for architectural decisions, docstrings for public APIs, README for setup and usage.
