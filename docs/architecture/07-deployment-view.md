# 7. Deployment View

## 7.1 Overview

The Mars Rover Control System supports multiple deployment models, evolving from simple local execution to cloud-based serverless deployment. This chapter describes the deployment architecture, infrastructure requirements, and operational considerations for each deployment scenario.

## 7.2 Deployment Scenarios

### 7.2.1 Current Deployment: Local CLI
- **Environment**: Local development machine
- **Runtime**: Python 3.12 in virtual environment
- **Execution**: Command-line interface
- **Users**: Single developer/operator
- **Purpose**: Development, testing, and demonstration

### 7.2.2 Future Deployment: AWS Serverless
- **Environment**: AWS Cloud
- **Runtime**: AWS Lambda (Python 3.12)
- **Frontend**: API Gateway (REST API)
- **Users**: Multiple remote operators
- **Purpose**: Scalable, managed service for Module 4

## 7.3 Deployment Diagram

![Deployment Diagram](diagrams/deployment.svg)

### 7.3.1 Current Local Deployment Components
- **Developer Machine**: Local computer with Python 3.12
- **Virtual Environment**: `.venv` with project dependencies (none beyond stdlib)
- **CLI Entry Point**: `mars_rover.cli` module executable
- **Terminal**: Command-line interface for interaction

### 7.3.2 Future AWS Deployment Components
- **API Gateway**: HTTP endpoint for REST API
- **Lambda Function**: Serverless execution environment
- **IAM Roles**: Execution permissions
- **CloudWatch**: Logging and monitoring
- **S3** (Optional): Deployment package storage

## 7.4 Current Deployment: Local CLI

### 7.4.1 Infrastructure Requirements

#### Development Environment
- **Operating System**: Linux (Ubuntu/Debian), macOS, or Windows with WSL
- **Python**: Version 3.12.x
- **Virtual Environment**: `.venv` directory
- **Terminal**: Bash, Zsh, or PowerShell
- **Git**: Version control

#### Runtime Dependencies
- **Python Standard Library Only**: No external packages
- **No Database**: Stateless execution
- **No Network Services**: Local execution only
- **Minimal Disk Space**: < 1MB for source code

### 7.4.2 Deployment Steps

#### 1. Environment Setup
```bash
# Clone repository
git clone https://github.com/.../agentic-sdlc-marijana-celic.git
cd agentic-sdlc-marijana-celic

# Create virtual environment
python3.12 -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows

# Verify Python version
python --version  # Should show 3.12.x
```

#### 2. Project Structure Verification
```
mars_rover/
├── __main__.py          # CLI entry point
├── domain/              # Pure business logic
├── application/         # Use case orchestration
├── adapters/           # I/O interfaces (CLI)
└── tests/              # Test suite
```

#### 3. Execution
```bash
# Direct module execution
python -m mars_rover 5 5 1 2 N LMLMLMLMM

# Expected output: (1, 3, N)

# Alternative: install as package (optional)
pip install -e .
mars_rover 5 5 1 2 N LMLMLMLMM
```

### 7.4.3 Operational Considerations

#### Startup and Shutdown
- **Startup**: Process begins when command invoked
- **Execution**: Single command sequence processed
- **Shutdown**: Process exits after output
- **No Daemon**: No long-running process

#### Resource Monitoring
- **CPU**: Minimal usage (simple calculations)
- **Memory**: Constant low usage (~10-20MB Python overhead)
- **Disk**: Read-only access to source files
- **Network**: No network operations

#### Failure Handling
- **Crash**: Process terminates with error code
- **No Recovery**: Operator must re-invoke command
- **Logging**: Error messages to stderr
- **Exit Codes**: 0=success, 1=argument error, 2=domain error

## 7.5 Future Deployment: AWS Serverless

### 7.5.1 Infrastructure Components

#### API Gateway
- **Type**: REST API
- **Endpoint**: `POST /rover/move`
- **Authentication**: None initially (could add API keys)
- **CORS**: Enabled for web clients
- **Request Validation**: JSON schema validation
- **Timeout**: 30 seconds (default)
- **Payload Limit**: 10MB (far more than needed)

#### Lambda Function
- **Runtime**: Python 3.12
- **Memory**: 128MB (minimum, sufficient for this workload)
- **Timeout**: 3 seconds (commands execute in milliseconds)
- **Handler**: `mars_rover.adapters.http.lambda_handler`
- **Environment Variables**: None required initially
- **Concurrency**: Default (1000 concurrent executions)

#### IAM Configuration
```yaml
Role: MarsRoverExecutionRole
Policies:
  - AWSLambdaBasicExecutionRole
  - CloudWatchLogsFullAccess
Permissions:
  - lambda:InvokeFunction
  - logs:CreateLogGroup
  - logs:CreateLogStream
  - logs:PutLogEvents
```

#### CloudWatch
- **Log Group**: `/aws/lambda/mars-rover`
- **Metrics**: Invocations, duration, errors
- **Alarms**: Error rate > 1%, duration > 100ms

### 7.5.2 Deployment Architecture

#### Packaging for Lambda
```
deployment-package.zip
├── mars_rover/
│   ├── __init__.py
│   ├── domain/          # Pure domain logic (unchanged)
│   ├── application/     # Orchestration (unchanged)
│   ├── adapters/
│   │   ├── __init__.py
│   │   ├── cli.py       # Optional: keep for testing
│   │   └── http.py      # New: Lambda handler
│   └── __main__.py      # Optional: keep for local testing
└── (no dependencies beyond stdlib)
```

#### Handler Implementation
```python
# adapters/http.py
import json
from mars_rover.application.services import CommandOrchestrator

def lambda_handler(event, context):
    try:
        # Parse API Gateway event
        body = json.loads(event['body'])

        # Execute command
        result = CommandOrchestrator().execute(
            grid_size=(body['grid_width'], body['grid_height']),
            start_position=(body['start_x'], body['start_y'], body['start_heading']),
            commands=body['command_sequence']
        )

        # Return success response
        return {
            'statusCode': 200,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({
                'final_position': result
            })
        }

    except Exception as e:
        # Return error response
        return {
            'statusCode': 400,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({
                'error': str(e)
            })
        }
```

### 7.5.3 Deployment Pipeline (Future - Module 4)

#### CI/CD Steps
1. **Test**: Run unit and integration tests
2. **Package**: Create deployment ZIP
3. **Deploy**: Upload to Lambda via AWS CLI/SAM/Serverless Framework
4. **Test**: Invoke test requests
5. **Monitor**: Check CloudWatch metrics

#### Infrastructure as Code (Example SAM Template)
```yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31

Resources:
  MarsRoverFunction:
    Type: AWS::Serverless::Function
    Properties:
      CodeUri: mars_rover/
      Handler: adapters.http.lambda_handler
      Runtime: python3.12
      MemorySize: 128
      Timeout: 3
      Events:
        RoverMove:
          Type: Api
          Properties:
            Path: /rover/move
            Method: post
```

### 7.5.4 Operational Considerations

#### Scaling Characteristics
- **Automatic Scaling**: Lambda scales with request volume
- **Cold Starts**: ~100-300ms for Python 3.12 (acceptable for rover commands)
- **Warm Starts**: < 10ms execution time
- **Concurrency**: Thousands of concurrent executions possible

#### Monitoring and Observability
- **CloudWatch Logs**: Execution logs, errors
- **CloudWatch Metrics**: Invocations, duration, errors
- **X-Ray Tracing**: Optional for performance analysis
- **Custom Metrics**: Could add command count, grid size statistics

#### Cost Estimation
- **Lambda**: $0.0000000167 per GB-second (128MB = ~$0.000000002 per request)
- **API Gateway**: $0.0000012 per request (REST API)
- **CloudWatch**: Minimal for logs and metrics
- **Monthly Cost**: < $1 for thousands of requests

## 7.6 Deployment Comparison

| Aspect | Local CLI | AWS Serverless |
|--------|-----------|----------------|
| **Setup Complexity** | Low (Python only) | Medium (AWS account, IAM, deployment) |
| **Operational Overhead** | None | Managed by AWS |
| **Scalability** | Single user | Thousands of concurrent users |
| **Availability** | When machine running | 99.95%+ (AWS SLA) |
| **Cost** | Free (developer time) | Pay-per-use, very low |
| **Deployment Speed** | Instant (local) | Minutes (CI/CD pipeline) |
| **Monitoring** | Manual (terminal output) | Automated (CloudWatch) |
| **Security** | Local machine security | AWS security services |

## 7.7 Migration Path

### 7.7.1 Preparation Steps
1. **Code Readiness**: Ensure hexagonal architecture with clean adapter separation
2. **HTTP Adapter**: Implement Lambda handler alongside existing CLI adapter
3. **Testing**: Add integration tests for HTTP interface
4. **Packaging**: Create deployment package script

### 7.7.2 Deployment Steps
1. **AWS Setup**: Create account, configure IAM, set up credentials
2. **Initial Deployment**: Deploy Lambda function manually
3. **Testing**: Verify API endpoints work correctly
4. **Automation**: Set up CI/CD pipeline (GitHub Actions, CodePipeline, etc.)
5. **Monitoring**: Configure CloudWatch alarms and dashboards

### 7.7.3 Rollback Strategy
- **Blue/Green**: Deploy new version alongside old, test, then switch
- **Version Aliases**: Use Lambda aliases (DEV, STAGING, PROD)
- **Manual Rollback**: Revert to previous deployment package

## 7.8 Security Considerations

### 7.8.1 Local Deployment
- **File Permissions**: Ensure source code not world-writable
- **Virtual Environment**: Isolate project dependencies
- **No Secrets**: System handles no sensitive data

### 7.8.2 AWS Deployment
- **IAM Least Privilege**: Minimal permissions for Lambda role
- **API Gateway Security**: Consider API keys, usage plans
- **VPC Consideration**: No VPC needed (no database access)
- **Environment Variables**: No secrets needed initially

## 7.9 Disaster Recovery

### 7.9.1 Local Deployment
- **Backup**: Source code in Git repository
- **Recovery**: Clone repository and recreate virtual environment
- **RTO**: Minutes (clone + setup)
- **RPO**: Latest commit

### 7.9.2 AWS Deployment
- **Backup**: Lambda code in Git, deployment templates in version control
- **Recovery**: Redeploy from CI/CD pipeline
- **RTO**: Minutes (redeployment time)
- **RPO**: None (stateless function)

## 7.10 Deployment Evolution

### 7.10.1 Phase 1: Local CLI (Current)
- Simple command-line tool
- Developer-focused
- Manual execution

### 7.10.2 Phase 2: AWS Lambda (Module 4)
- Serverless deployment
- HTTP API interface
- Automated CI/CD pipeline

### 7.10.3 Phase 3: Enhanced Features (Future)
- Multiple deployment regions
- Canary deployments
- Advanced monitoring and alerting
- Usage analytics dashboard

The deployment view shows a clear evolution path from simple local execution to scalable cloud deployment, leveraging the hexagonal architecture's separation of concerns to enable different deployment models with minimal code changes.
