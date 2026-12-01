# 3. System Scope and Context

## 3.1 System Definition

The **Mars Rover Control System** is a software system that simulates the movement of a robotic rover across a rectangular plateau on Mars. Given a grid size, starting position and heading, and a sequence of movement commands, it calculates and reports the rover's final position and heading while enforcing plateau boundary constraints.

### Core Responsibilities:
1. **Command Processing**: Parse and validate movement commands (L, R, M)
2. **Rover Movement**: Calculate position changes based on heading and movement commands
3. **Boundary Enforcement**: Prevent movement outside defined grid boundaries
4. **State Management**: Track current position (x, y) and heading (N, E, S, W)
5. **Result Reporting**: Output final position and heading in consistent format

## 3.2 System Boundaries

### What the System Does (In-scope):
- ✅ Parse movement command strings
- ✅ Execute rotation commands (L, R)
- ✅ Execute movement commands (M) with boundary checking
- ✅ Maintain rover state (position, heading)
- ✅ Validate inputs (grid size, positions, commands)
- ✅ Provide CLI interface for command execution
- ✅ Support pure domain core for testability

### What the System Does Not Do (Out-of-scope):
- ❌ Multiple rovers on same grid (single rover only)
- ❌ Obstacle detection or avoidance
- ❌ Real-time communication or telemetry
- ❌ Persistent state storage between sessions
- ❌ Authentication or authorization
- ❌ Web interface or dashboard
- ❌ Complex error recovery or retry logic

## 3.3 External Systems and Actors

### 3.3.1 Primary Actor: Mission Operator
- **Role**: Human operator controlling the rover
- **Interactions**:
  - Provides input: grid size, starting position/heading, command sequence
  - Receives output: final position and heading
- **Interface**: Command-line interface (CLI)
- **Future Extension**: Could interact via HTTP API or web interface

### 3.3.2 Supporting Systems (Future)

| System | Relationship | Purpose |
|--------|-------------|---------|
| **AWS Lambda** | Hosting platform | Serverless execution environment |
| **API Gateway** | Frontend proxy | HTTP request routing and management |
| **GitHub Actions** | CI/CD pipeline | Automated testing and deployment |
| **Test Framework** | Quality assurance | Unit and integration testing |

## 3.4 Context Diagram

![System Context Diagram](diagrams/c4-context.svg)

**Key Elements:**
1. **Mission Operator**: Primary human user who issues commands
2. **Mars Rover Control System**: The system boundary containing all rover logic
3. **Interaction**: Operator sends movement parameters and commands, system returns final position

### Diagram Details:
The system context shows the Mars Rover Control System as a black box from the operator's perspective. The operator doesn't need to know about internal components like domain logic, adapters, or validation layers - only that they provide inputs and receive outputs.

## 3.5 Key Interfaces

### 3.5.1 Primary Interface: Command Line
- **Format**: `python -m mars_rover.cli <grid_x> <grid_y> <start_x> <start_y> <heading> <commands>`
- **Example**: `python -m mars_rover.cli 5 5 1 2 N LMLMLMLMM`
- **Output**: `(1, 3, N)`
- **Error Handling**: Clear error messages for invalid inputs

### 3.5.2 Future Interface: HTTP API (Module 4)
- **Endpoint**: `POST /rover/move`
- **Request Body**: JSON with grid, start position, heading, commands
- **Response**: JSON with final position and heading
- **Error Responses**: Standard HTTP status codes with error details

### 3.5.3 Programmatic Interface: Python Module
- **Function**: `execute_commands(grid_size, start_position, start_heading, commands)`
- **Returns**: Tuple `(final_x, final_y, final_heading)`
- **Usage**: Direct Python import for testing or integration

## 3.6 Data Flows

### 3.6.1 Input Flow
```
Operator → CLI Parser → Input Validator → Domain Core
```
1. Operator provides raw string inputs
2. CLI parser extracts individual parameters
3. Validator ensures parameters are valid (positive integers, valid heading, valid commands)
4. Validated parameters passed to domain core

### 3.6.2 Processing Flow
```
Domain Core → Movement Logic → Boundary Check → State Update
```
1. Domain core processes commands sequentially
2. Movement logic applies rotations or translations
3. Boundary check prevents invalid moves
4. State updated after each valid command

### 3.6.3 Output Flow
```
Domain Core → Result Formatter → CLI Output → Operator
```
1. Domain core produces final position tuple
2. Formatter converts to human-readable string
3. CLI displays result to operator

## 3.7 System Qualities in Context

### 3.7.1 Reliability
- **Deterministic**: Same inputs always produce same outputs
- **Boundary Safe**: Never moves outside defined grid
- **Error Tolerant**: Graceful handling of invalid inputs

### 3.7.2 Usability
- **Simple Interface**: Easy-to-use CLI with clear parameters
- **Clear Output**: Consistent, readable result format
- **Helpful Errors**: Informative messages for incorrect usage

### 3.7.3 Testability
- **Pure Logic**: Domain core has no side effects for easy testing
- **Isolated Components**: Each layer testable independently
- **Clear Contracts**: Well-defined interfaces between components

## 3.8 Evolution Considerations

### 3.8.1 Short-term (Module 4)
- Add HTTP API adapter
- Deploy as AWS Lambda function
- Add basic logging and monitoring

### 3.8.2 Medium-term
- Support multiple rovers on same grid
- Add obstacle detection
- Implement command queuing

### 3.8.3 Long-term
- Real-time telemetry and monitoring
- Web-based control interface
- Advanced path planning algorithms

## 3.9 Context Summary

The Mars Rover Control System exists in a simple but precise context: a single operator issuing movement commands to a simulated rover on a grid. The system's boundaries are clearly defined around the core movement logic, with explicit interfaces for interaction. This simplicity allows for clean architecture, comprehensive testing, and straightforward evolution as course modules progress.

The hexagonal architecture pattern ensures that while the context is simple today (CLI interface), it can expand tomorrow (HTTP API, Lambda deployment) without changing the domain core that embodies the rover's movement rules.
