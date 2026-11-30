# 6. Runtime View

## 6.1 Overview

The runtime view describes how the Mars Rover Control System processes movement commands at execution time. This chapter focuses on dynamic behavior, interaction patterns, and the flow of control and data through the system components.

## 6.2 Key Runtime Scenarios

### 6.2.1 Primary Scenario: Command Sequence Execution
The main runtime scenario is executing a rover command sequence from start to finish. This scenario demonstrates:
- Input parsing and validation
- Domain object creation
- Command-by-command processing
- Boundary validation
- Result formatting and output

### 6.2.2 Secondary Scenarios:
1. **Invalid Input Handling**: Runtime behavior when inputs are malformed
2. **Boundary Violation**: Runtime behavior when move would exceed grid
3. **Error Recovery**: How the system handles and reports errors

## 6.3 Main Sequence: Command Execution

![Command Execution Sequence](diagrams/seq-command-execution.svg)

### 6.3.1 Sequence Description
The sequence diagram shows the complete flow for executing the command sequence `LMLMLMLMM` starting at position `(1, 2, N)` on a `5x5` grid.

**Actors and Components:**
- **Mission Operator**: Initiates the command
- **CLI Adapter**: Handles command-line interface
- **Command Execution Service**: Orchestrates the execution
- **Domain Core**: Contains business logic components

### 6.3.2 Step-by-Step Flow

#### Phase 1: Input Processing (Lines 1-8)
1. Operator invokes CLI with command: `mars_rover 5 5 1 2 N LMLMLMLMM`
2. CLI Argument Parser extracts and validates command-line arguments
3. Input Sanitizer cleans and normalizes the inputs
4. Validated inputs passed to Command Execution Service

#### Phase 2: Domain Setup (Lines 9-13)
5. Command Orchestrator creates Grid(5, 5) entity
6. Command Orchestrator creates Position(1, 2) value object
7. Command Orchestrator creates Heading.NORTH value object
8. Command Orchestrator creates Rover(Position(1, 2), Heading.NORTH)

#### Phase 3: Command Processing (Lines 14-25)
9. Command Parser converts "LMLMLMLMM" to command sequence: [L, M, L, M, L, M, L, M, M]
10. For each command in sequence:
    a. Movement Service receives command
    b. For rotation commands (L/R): Rover entity updates heading
    c. For movement command (M):
       i. Movement Service calculates new position
       ii. Boundary Service validates against Grid
       iii. If valid: Rover updates position
       iv. If invalid: Error raised and processing stops

#### Phase 4: Result Handling (Lines 26-30)
11. After all commands processed, Command Orchestrator gets final state
12. Result Formatter converts to string "(1, 3, N)"
13. Output Printer displays result to operator
14. System exits successfully

## 6.4 Alternative Runtime Flows

### 6.4.1 Invalid Command Sequence
```
Operator -> CLI: mars_rover 5 5 1 2 N LXM (X is invalid)
CLI -> Argument Parser: Parse arguments
Argument Parser -> Input Sanitizer: Sanitize inputs
Input Sanitizer -> Error: "Invalid command 'X'"
Error Handler -> Error Reporter: Convert to user message
Error Reporter -> Operator: "Error: Invalid command 'X'. Valid commands: L, R, M"
System exits with error code 1
```

### 6.4.2 Boundary Violation
```
... normal processing until boundary check ...
Movement Service -> Boundary Service: Validate move from (5,5) to (6,5)
Boundary Service -> Grid: Check bounds (max_x=5, max_y=5)
Grid -> Boundary Service: Position (6,5) out of bounds
Boundary Service -> Movement Service: Raise OutOfBoundsError
Movement Service -> Error Handler: Pass error
Error Handler -> Error Reporter: Convert to user message
Error Reporter -> Operator: "Error: Move from (5,5,N) to (6,5) would exceed grid boundary"
System exits with error code 2
```

### 6.4.3 Invalid Starting Position
```
Operator -> CLI: mars_rover 5 5 6 2 N LMLMLMLMM
CLI -> Input Validator: Validate starting position (6,2)
Input Validator -> Grid: Check bounds (max_x=5, max_y=5)
Grid -> Input Validator: Position (6,2) out of bounds
Input Validator -> Error Handler: Raise ValidationError
Error Handler -> Error Reporter: Convert to user message
Error Reporter -> Operator: "Error: Starting position (6,2) is outside 5x5 grid"
System exits with error code 3
```

## 6.5 State Transitions

### 6.5.1 Rover State Machine
The Rover entity undergoes state transitions during command execution:

```
Initial State: (x=1, y=2, heading=N)
Command L: rotate_left() → (x=1, y=2, heading=W)
Command M: move_forward() → (x=0, y=2, heading=W)
Command L: rotate_left() → (x=0, y=2, heading=S)
Command M: move_forward() → (x=0, y=1, heading=S)
... continues until final state ...
Final State: (x=1, y=3, heading=N)
```

### 6.5.2 Processing State
The system maintains processing state:
- **IDLE**: Waiting for input
- **PARSING**: Processing command-line arguments
- **VALIDATING**: Checking input validity
- **EXECUTING**: Processing command sequence
- **FORMATTING**: Preparing output
- **COMPLETE**: Execution finished
- **ERROR**: Error occurred, handling in progress

## 6.6 Concurrency and Performance

### 6.6.1 Single-Threaded Execution
- **Sequential Processing**: Commands processed one at a time in order
- **No Parallelism**: Simple linear execution suitable for small command sequences
- **Deterministic**: Same inputs always produce same execution path

### 6.6.2 Performance Characteristics
- **Time Complexity**: O(n) where n = number of commands
- **Memory Usage**: Constant O(1) - only current rover state stored
- **I/O Operations**: Minimal (read arguments, print result)
- **CPU Usage**: Negligible (simple arithmetic and string operations)

### 6.6.3 Future Concurrency Considerations
If extended to support multiple rovers:
- **Independent Processing**: Each rover processes its own command sequence
- **Potential Parallelism**: Different rovers could execute concurrently
- **Shared Grid**: Concurrent access to grid boundary validation would need coordination

## 6.7 Error Handling Runtime

### 6.7.1 Error Propagation Path
```
Component raises exception → Error Handler intercepts → Error Reporter formats → CLI displays
```

### 6.7.2 Error Recovery Strategies
1. **Input Errors**: Fail fast with clear error message
2. **Domain Errors**: Stop execution at point of error
3. **System Errors**: Log and exit gracefully
4. **No Retry Logic**: Simple fail-stop behavior

### 6.7.3 Error Types and Responses
| Error Type | Raised By | Action | User Message |
|------------|-----------|--------|--------------|
| **ParseError** | Argument Parser | Exit immediately | "Invalid argument format: ..." |
| **ValidationError** | Input Validator | Exit immediately | "Invalid value: ... must be ..." |
| **OutOfBoundsError** | Boundary Service | Stop execution | "Move would exceed grid at position ..." |
| **InvalidCommandError** | Command Parser | Stop execution | "Invalid command 'X'. Valid: L, R, M" |

## 6.8 Resource Usage Patterns

### 6.8.1 Memory Allocation
- **Startup**: Small fixed overhead for Python runtime
- **Execution**: Additional objects for Grid, Rover, Position, Heading
- **Peak**: During command parsing (command list in memory)
- **Cleanup**: All objects garbage collected after execution

### 6.8.2 File I/O
- **None**: No file reading or writing
- **Console I/O Only**: stdin for arguments (via CLI), stdout for results

### 6.8.3 Network I/O
- **None**: Current implementation has no network operations
- **Future**: HTTP adapter would have network I/O for API requests

## 6.9 Monitoring and Observability

### 6.9.1 Current Runtime Visibility
- **Exit Codes**: Success (0) or error codes (1, 2, 3...)
- **Console Output**: Final position or error message
- **No Logging**: Simple implementation without runtime logs

### 6.9.2 Future Observability (Module 4)
- **Structured Logging**: Log execution steps, timing, errors
- **Metrics**: Count commands processed, errors occurred
- **Tracing**: Track request through system components
- **Health Checks**: Simple endpoint for deployment monitoring

## 6.10 Runtime Constraints and Limits

### 6.10.1 Practical Limits
- **Command Sequence Length**: Memory limited but practically unlimited for rover movements
- **Grid Size**: Integer limits (platform-dependent, but huge for practical purposes)
- **Execution Time**: Linear with command count, milliseconds for typical sequences

### 6.10.2 System Constraints
- **Single Execution**: One command sequence at a time
- **Stateless**: No persistence between invocations
- **Ephemeral**: Process starts, executes, exits

### 6.10.3 Future Runtime Considerations
- **AWS Lambda**: 15-minute execution limit, memory limits
- **API Gateway**: 30-second timeout, payload size limits
- **Concurrent Requests**: Would require request queuing or parallel processing

The runtime view demonstrates that the system follows a simple, linear execution path suitable for the deterministic nature of rover movement commands. The hexagonal architecture ensures clean separation of concerns even at runtime, with adapters handling I/O, services orchestrating execution, and domain components implementing pure business logic.
