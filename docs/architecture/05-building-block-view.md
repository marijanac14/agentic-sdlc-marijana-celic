# 5. Building Block View

## 5.1 Overview

The Mars Rover Control System is structured as a hexagonal architecture with three primary layers: Domain, Application, and Adapters. This chapter presents the building blocks at both container level (system-level decomposition) and component level (internal structure of key containers).

## 5.2 Container Diagram

The system consists of a single software system (Mars Rover Control System) that can be invoked through different adapters. The core domain logic is contained within the system boundary, with adapters providing different interfaces.

![Container Diagram](diagrams/c4-container.svg)

### 5.2.1 Key Containers

| Container | Technology | Responsibility |
|-----------|------------|----------------|
| **CLI Adapter** | Python 3.12, argparse | Parse command-line arguments, validate input, format output, handle errors |
| **HTTP Adapter** (Future) | Python 3.12, HTTP server | Handle HTTP requests, parse JSON, return HTTP responses, manage web errors |
| **Command Execution Service** | Python 3.12 | Orchestrate domain components to execute command sequences |
| **Domain Core** | Python 3.12, pure functions | Implement rover movement logic, grid boundaries, command parsing |
| **Rover State** | In-memory data structures | Maintain current position and heading during command execution |

### 5.2.2 Container Relationships
1. **CLI Adapter** → **Command Execution Service**: Passes validated inputs for execution
2. **HTTP Adapter** → **Command Execution Service**: Same interface, different transport
3. **Command Execution Service** → **Domain Core**: Uses domain entities and services
4. **Domain Core** → **Rover State**: Updates state based on commands
5. All adapters share the same **Command Execution Service** interface

## 5.3 Component Diagrams

### 5.3.1 Domain Core Components

The Domain Core container contains the pure business logic components that implement the Mars Rover movement rules.

![Domain Core Components](diagrams/c4-component-domain-core.svg)

#### Key Components:
- **Rover Entity**: Maintains position (x, y) and heading (N/E/S/W)
- **Grid Entity**: Defines plateau boundaries and validates moves
- **Position Value Object**: Immutable (x, y) coordinate pair
- **Heading Value Object**: Enumeration of cardinal directions
- **Command Value Object**: Enumeration of valid commands (L, R, M)
- **Movement Service**: Applies rotation and movement to Rover
- **Boundary Service**: Validates moves against Grid boundaries
- **Command Parser**: Converts command strings to Command sequences

#### Component Relationships:
1. **Movement Service** uses **Rover Entity** to track state
2. **Boundary Service** uses **Grid Entity** to validate moves
3. **Command Parser** produces **Command** sequences
4. **Movement Service** uses **Boundary Service** to check validity
5. All services operate on **Value Objects** (Position, Heading, Command)

### 5.3.2 Command Execution Service Components

The Command Execution Service orchestrates the domain components to execute complete command sequences.

![Command Execution Components](diagrams/c4-component-command-execution.svg)

#### Key Components:
- **Command Orchestrator**: Main service that coordinates execution
- **Input Validator**: Validates all input parameters before processing
- **Result Formatter**: Formats final position for output
- **Error Handler**: Manages errors and converts to appropriate format

#### Component Relationships:
1. **Command Orchestrator** calls **Input Validator** first
2. **Command Orchestrator** uses **Domain Core** services
3. **Command Orchestrator** passes results to **Result Formatter**
4. **Error Handler** intercepts and processes exceptions

### 5.3.3 CLI Adapter Components

The CLI Adapter handles command-line interface interactions.

![CLI Adapter Components](diagrams/c4-component-cli-adapter.svg)

#### Key Components:
- **Argument Parser**: Uses argparse to parse command-line arguments
- **Input Sanitizer**: Cleans and normalizes input strings
- **Output Printer**: Formats and prints results to console
- **Error Reporter**: Displays user-friendly error messages

#### Component Relationships:
1. **Argument Parser** extracts raw inputs
2. **Input Sanitizer** cleans inputs
3. Clean inputs passed to **Command Execution Service**
4. Results from **Command Execution Service** to **Output Printer**
5. **Error Reporter** handles any exceptions

## 5.4 Building Block Specifications

### 5.4.1 Domain Core Building Blocks

#### Rover Entity
- **Purpose**: Represent the rover with position and heading
- **Interface**:
  ```python
  class Rover:
      def __init__(self, position: Position, heading: Heading)
      def rotate_left(self) -> None
      def rotate_right(self) -> None
      def get_position(self) -> Position
      def get_heading(self) -> Heading
  ```
- **Dependencies**: Position, Heading value objects
- **Responsibility**: Maintain rover state, apply rotations

#### Grid Entity
- **Purpose**: Represent the plateau boundaries
- **Interface**:
  ```python
  class Grid:
      def __init__(self, max_x: int, max_y: int)
      def is_within_bounds(self, position: Position) -> bool
      def validate_move(self, from_pos: Position, to_pos: Position) -> bool
  ```
- **Dependencies**: Position value object
- **Responsibility**: Boundary validation

#### Movement Service
- **Purpose**: Execute movement commands on a rover within a grid
- **Interface**:
  ```python
  class MovementService:
      def execute_command(self, rover: Rover, grid: Grid, command: Command) -> Rover
      def execute_sequence(self, rover: Rover, grid: Grid, commands: List[Command]) -> Rover
  ```
- **Dependencies**: Rover, Grid, Command
- **Responsibility**: Command execution with boundary checking

### 5.4.2 Application Layer Building Blocks

#### Command Orchestrator
- **Purpose**: Coordinate execution of command sequences
- **Interface**:
  ```python
  class CommandOrchestrator:
      def execute(
          self,
          grid_size: Tuple[int, int],
          start_position: Tuple[int, int, str],
          commands: str
      ) -> Tuple[int, int, str]
  ```
- **Dependencies**: Input Validator, Movement Service, Result Formatter
- **Responsibility**: End-to-end command execution

### 5.4.3 Adapter Layer Building Blocks

#### CLI Argument Parser
- **Purpose**: Parse command-line arguments
- **Interface**:
  ```python
  class CLIArgumentParser:
      def parse_args(self, args: List[str]) -> Dict[str, Any]
      def validate_args(self, parsed_args: Dict[str, Any]) -> bool
  ```
- **Dependencies**: argparse module
- **Responsibility**: CLI input handling

## 5.5 Interfaces and Contracts

### 5.5.1 Primary Interface: Command Execution
```python
# Contract for executing rover commands
def execute_rover_commands(
    grid_width: int,
    grid_height: int,
    start_x: int,
    start_y: int,
    start_heading: str,
    command_sequence: str
) -> Tuple[int, int, str]:
    """
    Execute a sequence of rover commands.

    Args:
        grid_width, grid_height: Plateau dimensions
        start_x, start_y: Starting coordinates
        start_heading: Starting direction (N/E/S/W)
        command_sequence: String of L/R/M commands

    Returns:
        Tuple of (final_x, final_y, final_heading)

    Raises:
        ValueError: For invalid inputs
        OutOfBoundsError: If move would exceed grid
        InvalidCommandError: For unrecognized commands
    """
```

### 5.5.2 Adapter Interface
```python
# Contract for adapters
class RoverAdapter(Protocol):
    def run(self) -> None:
        """Execute the adapter (CLI main, HTTP server start, etc.)"""

    def parse_input(self, raw_input: Any) -> Dict[str, Any]:
        """Parse raw input into structured format"""

    def format_output(self, result: Tuple[int, int, str]) -> str:
        """Format result for output medium"""
```

## 5.6 Data Flow Through Building Blocks

### 5.6.1 Typical Execution Flow
```
1. CLI Adapter (Argument Parser)
   → Parses "5 5 1 2 N LMLMLMLMM"

2. CLI Adapter (Input Sanitizer)
   → Validates and converts to (5, 5, 1, 2, "N", "LMLMLMLMM")

3. Command Execution Service (Command Orchestrator)
   → Creates Grid(5, 5), Rover(Position(1, 2), Heading.NORTH)

4. Domain Core (Command Parser)
   → Parses "LMLMLMLMM" to [L, M, L, M, L, M, L, M, M]

5. Domain Core (Movement Service)
   → Executes each command with Boundary Service validation

6. Command Execution Service (Result Formatter)
   → Converts to "(1, 3, N)"

7. CLI Adapter (Output Printer)
   → Prints "(1, 3, N)" to console
```

### 5.6.2 Error Flow
```
1. Invalid input detected by Input Sanitizer
2. Error passed to Error Handler
3. Error Handler converts to user-friendly message
4. CLI Adapter (Error Reporter) displays message
5. System exits with appropriate status code
```

## 5.7 Building Block Evolution

### 5.7.1 Stable Core
- **Domain Entities and Value Objects**: Unlikely to change
- **Movement Service Interface**: Stable contract
- **Boundary Validation Logic**: Core business rule

### 5.7.2 Extensible Points
- **New Adapters**: Add HTTP, message queue, file input
- **Enhanced Services**: Add logging, monitoring, caching
- **Additional Features**: Multiple rovers, obstacles, different terrains

### 5.7.3 Module Integration
- **Git Module**: Each building block corresponds to focused commits
- **Testing Module**: Each component individually testable
- **CI/CD Module**: Components independently deployable

The building block view demonstrates how the hexagonal architecture separates concerns while maintaining clear interfaces between components. Each building block has a single responsibility and well-defined contracts, supporting both testability and future evolution.
