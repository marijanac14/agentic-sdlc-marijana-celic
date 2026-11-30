# 11. Risks and Technical Debts

## 11.1 Risk Assessment

| Risk / Technical Debt | Impact | Likelihood | Mitigation |
|----------------------|--------|------------|------------|
| **Grid size interpretation ambiguity** | Medium | High | Explicit documentation: grid size (5,5) means coordinates 0-5 inclusive (6x6 positions). Add validation to reject invalid starting positions. |
| **No persistence layer** | Low | High (by design) | ADR-003 documents this intentional choice. If future requirements need history, implement simple file/DB adapter without changing domain core. |
| **Single-rover limitation** | Medium | Medium | Domain model designed for single rover but could extend to multiple. Keep rover state isolated; future extension would add RoverCollection entity. |
| **External C4-PlantUML URL dependency** | Low | Medium | Diagrams require internet to render. Mitigation: Include local C4-PlantUML files if offline rendering needed, or accept as course tooling constraint. |
| **Minimal error recovery** | Low | High | Simple fail-fast behavior acceptable for MVP. Future: add retry logic for transient errors (network in HTTP adapter). |
| **No authentication/authorization** | Low | High | Intentional for simplicity. Future: API Gateway API keys or Lambda authorizer if security needed. |
| **Python 3.12 dependency** | Low | Low | Course requirement. Mitigation: Virtual environment isolates version; could add pyenv or Docker for strict version control. |

## 11.2 Technical Debt Items

### 1. Grid Coordinate System Assumptions
- **Debt**: Assumes grid coordinates start at (0,0) and are inclusive of max values.
- **Impact**: Could confuse users expecting 1-based indexing or exclusive max.
- **Resolution**: Clear documentation in CLI help and API docs. Consider making coordinate system configurable if needed.

### 2. Command Parsing Simplicity
- **Debt**: Simple character-by-character parsing; no advanced command syntax.
- **Impact**: Cannot handle batched commands, comments, or structured command files.
- **Resolution**: Current simplicity suffices. Future: CommandParser could accept structured JSON/XML.

### 3. No Performance Optimization
- **Debt**: Straightforward O(n) algorithm; no caching or parallelism.
- **Impact**: Very long command sequences (>1M commands) would be slow.
- **Resolution**: Acceptable for educational context. Optimization only if real performance issues arise.

### 4. Limited Observability
- **Debt**: Basic console output only; no metrics, tracing, or structured logs.
- **Impact**: Hard to debug in production or analyze usage patterns.
- **Resolution**: Module 4 will add CloudWatch integration for Lambda deployment.

## 11.3 Risk Mitigation Strategy

**Accept**: Some risks are acceptable given educational context and MVP scope (no persistence, simple error handling).

**Document**: Clear documentation for intentional limitations (grid semantics, single rover).

**Defer**: Complex features postponed until demonstrated need (multiple rovers, advanced commands).

**Monitor**: Watch for issues in usage; address only if they become real problems.

The system's hexagonal architecture minimizes many risks by isolating concerns. Technical debts are mostly intentional trade-offs for simplicity and educational value, with clear paths to address them if needed.
