# 12. Glossary

## 12.1 Domain Terms

| Term | Definition |
|------|------------|
| **Plateau** | The rectangular grid on Mars where the rover moves. Defined by maximum X and Y coordinates. |
| **Grid** | The coordinate system of the plateau. Positions are integer (x, y) pairs within grid bounds. |
| **Rover** | The robotic vehicle that moves across the plateau. Has position and heading. |
| **Position** | The rover's location on the grid, represented as (x, y) coordinates. |
| **Heading** | The direction the rover is facing: North (N), East (E), South (S), or West (W). |
| **Command** | A single movement instruction: L (rotate left 90°), R (rotate right 90°), M (move forward). |
| **Command Sequence** | A string of commands executed in order (e.g., "LMLMLMLMM"). |
| **Boundary** | The edge of the plateau. The rover cannot move beyond boundaries. |
| **Grid Size** | The maximum coordinates of the plateau. Example: (5,5) means coordinates 0-5 inclusive. |

## 12.2 Architecture Terms

| Term | Definition |
|------|------------|
| **Hexagonal Architecture** | Architecture pattern with domain core at center, adapters at edges (ports and adapters). |
| **Domain Core** | Pure business logic with no I/O dependencies. Contains entities, value objects, services. |
| **Adapter** | Component that translates between external systems and domain core (CLI adapter, HTTP adapter). |
| **Port** | Interface defined by domain core that adapters implement. |
| **Entity** | Domain object with identity and lifecycle (Rover, Grid). |
| **Value Object** | Immutable domain object without identity (Position, Heading, Command). |
| **Service** | Stateless operation that coordinates domain objects (MovementService, BoundaryService). |
| **Bounded Context** | Clear boundary within domain with its own model and language. |

## 12.3 Technical Terms

| Term | Definition |
|------|------------|
| **CLI** | Command-Line Interface. How users interact with the system initially. |
| **AWS Lambda** | Serverless compute service for future deployment (Module 4). |
| **API Gateway** | AWS service for creating HTTP APIs in front of Lambda functions. |
| **PlantUML** | Text-based diagramming tool used for architecture diagrams. |
| **C4 Model** | Visual notation for software architecture (Context, Container, Component, Code). |
| **arc42** | Template for documenting software architecture (this document follows arc42). |
| **ADR** | Architecture Decision Record. Documents key architectural decisions. |
| **TDD/BDD** | Test-Driven Development / Behavior-Driven Development (Module 5 focus). |

## 12.4 Course Terms

| Term | Definition |
|------|------------|
| **Agentic SDLC** | The course: building AI agents that automate software development lifecycle. |
| **Kiro CLI** | Tool for running AI agents in the course. |
| **Module** | Course unit (1: Git, 2: Architecture, 3: Requirements, 4: CI/CD, 5: TDD/BDD). |
| **Kata** | Programming exercise (Mars Rover is the kata for this architecture work). |
| **Software Factory** | Set of AI agents automating SDLC tasks across modules. |

## 12.5 Acronyms

| Acronym | Full Form |
|---------|-----------|
| SDLC | Software Development Lifecycle |
| CLI | Command-Line Interface |
| API | Application Programming Interface |
| HTTP | Hypertext Transfer Protocol |
| JSON | JavaScript Object Notation |
| REST | Representational State Transfer |
| AWS | Amazon Web Services |
| IAM | Identity and Access Management |
| MVP | Minimum Viable Product |
| ADR | Architecture Decision Record |
| TDD | Test-Driven Development |
| BDD | Behavior-Driven Development |

This glossary defines key terms used throughout the architecture documentation, ensuring consistent understanding across all chapters and stakeholders.
