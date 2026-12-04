# AI IT Operations Assistant

**A Python-based enterprise AI engineering portfolio project**

An AI-powered IT support assistant designed to help managed service providers (MSPs) and internal IT departments streamline ticket triage, troubleshoot common issues, and safely automate support workflows.

This project is being developed incrementally through a 30-session Python Forward Deployed AI Engineer bootcamp.

## Project Status

**Current phase:** Week 1 — Python Foundations  
**Progress:** Day 1 of 30 completed  
**Development status:** Early prototype

The application currently consists of basic Python functions for processing support tickets and validating ticket IDs. AI integration, backend APIs, databases, and deployment are planned for later development phases.

## Business Problem

IT support departments frequently handle repetitive requests involving account access, network connectivity, software installation, and technical troubleshooting.

Manual ticket triage and investigation can increase resolution times and create unnecessary workloads for support teams.

The goal is to build a system that assists technicians by analyzing incoming tickets, retrieving relevant troubleshooting information, recommending actions, and executing approved operations through authorized integrations.

## Target Architecture

The planned system will follow this general architecture:

```text
IT Support Ticket / External System
                |
                v
         FastAPI Backend
                |
                v
       Ticket Validation
                |
                v
        AI Agent / LLM
                |
       +--------+--------+
       |        |        |
       v        v        v
      RAG     Tools   PostgreSQL
       |        |
       +----+---+
            |
            v
    Authorization / Approval
            |
            v
    Result and Execution Log
```

The backend will control execution, enforce authorization policies, and validate AI-generated tool requests.

## Technology Stack

| Area | Technology | Status |
|---|---|---|
| Programming | Python | In use |
| Backend API | FastAPI, Pydantic | Planned |
| AI | LLM integration, function calling | Planned |
| Agent architecture | Python agent execution loop | Planned |
| Retrieval | RAG and embeddings | Planned |
| Database | PostgreSQL | Planned |
| Integrations | REST APIs, OAuth, webhooks | Planned |
| Testing | PyTest, DeepEval | Planned |
| Infrastructure | Docker, GitHub Actions | Planned |
| Observability | Structured logging and tracing | Planned |

## Current Capabilities

The initial Python implementation demonstrates:

- Reusable ticket-processing functions.
- Dictionary-based ticket representation.
- Safe fallback messages for missing descriptions.
- Ticket ID retrieval and basic runtime type validation.
- Exception handling for missing dictionary keys.
- Conditional control flow and early returns.

These are foundational exercises, not yet a complete ticket-processing backend.

## Planned Development Roadmap

### Week 1 — Python and AI Foundations
- Python functions, modules, data structures, and type hints.
- FastAPI ticket intake.
- LLM integration.
- Structured outputs.
- Function calling and basic agent loops.

### Week 2 — Persistence and Enterprise Integrations
- PostgreSQL and database models.
- External REST APIs.
- Authentication and authorization.
- OAuth fundamentals.
- Event-driven processing and webhooks.

### Week 3 — RAG and Reliable AI Systems
- Knowledge-base retrieval.
- Embeddings and grounded responses.
- Human approval workflows.
- Retry handling and idempotency.
- Automated AI evaluations and security testing.

### Week 4 — Deployment and Customer Delivery
- Docker containerization.
- Deployment to an appropriate environment.
- Observability and tracing.
- GitHub Actions CI/CD.
- Incident troubleshooting.
- Simulated customer implementation and final demo.

The roadmap may change as technical requirements and findings evolve.

## Getting Started

### Requirements

- Python 3.10 or newer for the current foundational exercises.
- Git.
- A Python virtual environment.

Later features may require a newer supported Python version.

### Local Setup (Windows PowerShell)

```powershell
git clone https://github.com/lufhernaV2/AI-IT-Operations-Assistant.git
cd AI-IT-Operations-Assistant

python -m venv .venv
.\.venv\Scripts\Activate.ps1

python main.py
```

The repository URL above will work after the repository is created and pushed.

The current project requires no third-party Python dependencies.

## Development Journal

### Day 1 — FDE Fundamentals and Python Foundations

**Status:** Completed

**Topics covered**
- Forward Deployed Engineer responsibilities and technical discovery.
- LLMs versus AI applications, agents, and workflows.
- Python virtual environments.
- Functions, dictionaries, and return values.
- Type hints and conditional logic.
- `None`, `.get()`, and fallback values.
- Exception handling using `try` and `except`.
- Runtime validation using `isinstance()`.

**Implemented**
- Created and verified the local Python environment.
- Developed initial ticket-processing functions.
- Added basic ticket ID validation.
- Handled missing descriptions and missing ticket IDs.
- Executed manual verification scenarios.

**Verification**
- Python scripts executed successfully.
- Ticket-processing examples returned expected outputs.
- Three ticket ID validation scenarios passed.
- Automated tests have not yet been implemented.

**Key engineering lessons**
- Application logic must enforce permissions and approval rules independently of an LLM.
- Type hints do not enforce runtime validation.
- Missing dictionary keys and invalid data types require different handling.
- Early returns help prevent invalid inputs from reaching later operations.

**Areas to revisit**
- Function execution flow and early returns.
- Exceptions versus returned error values.
- Input validation and data contracts.

### Day 2 — Python Data Structures, Modules, and Unit Testing

**Status:** Completed

#### Concepts Learned
- Python lists and zero-based indexing.
- Iteration using `for` loops.
- Processing collections of dictionaries.
- Separation of concerns and reusable functions.
- Organizing code using Python modules and imports.
- `continue` versus `return`.
- Writing unit tests with PyTest.
- Arrange–Act–Assert testing methodology.

#### Features Implemented
- Extended the application to process multiple IT support tickets.
- Created `ticket_processor.py` to separate ticket-processing logic from `main.py`.
- Implemented ticket ID validation before processing.
- Added logic to skip tickets containing invalid IDs.
- Created `tests/test_ticket_processor.py`.
- Installed PyTest 9.2.0.

#### Automated Testing Results

| Test | Result |
|---|---|
| Valid ticket ID | PASSED |
| Missing ticket ID | PASSED |
| Invalid ticket ID type | PASSED |

**Total: 3 tests passed, 0 failed.**

#### Engineering Takeaways
- Modularity improves application maintainability and testability.
- Functions should have clearly defined responsibilities.
- Input validation should occur before business logic executes.
- Invalid individual records should not necessarily interrupt an entire batch.
- Automated tests protect existing functionality against regressions.

#### Areas for Improvement
- Add additional edge-case validation.
- Improve error reporting for rejected tickets.
- Introduce structured ticket models.
- Expand automated coverage to ticket formatting and batch processing.

## Day 3 — FastAPI Backend and API Testing

**Status:** Completed

### Objectives

Build the first HTTP API for the AI IT Operations Assistant, integrate existing Python ticket-processing logic, validate incoming requests, and introduce automated API integration tests.

### Implemented

- Created a FastAPI application in `api.py`.
- Added `GET /` to return an application status message.
- Added `POST /tickets` to accept support-ticket data in JSON format.
- Introduced a Pydantic `Ticket` model to validate incoming data.
- Enforced the permitted priority values `High`, `Medium`, and `Low` using Python's `Literal` type.
- Integrated the existing `process_ticket()` function from `ticket_processor.py`.
- Used `model_dump()` to convert validated Pydantic data into a dictionary for existing business logic.
- Verified both endpoints using Swagger UI.
- Added automated API integration tests using FastAPI's `TestClient` and PyTest.

### Validation Scenarios

Manually verified:
- Successful ticket submission.
- Malformed JSON rejection.
- Missing required priority field.
- Unsupported priority value.

Automated tests:
- `test_create_ticket_success`
- `test_create_ticket_invalid_priority`
- Three existing ticket ID validation unit tests.

**Regression result: 5 tests passed, 0 failed.**

### Architecture

The application now separates:

- **API layer (`api.py`):** HTTP routing, request validation, and response generation.
- **Business logic (`ticket_processor.py`):** Reusable Python ticket-processing functions.
- **Test layer (`tests/`):** Unit tests and API integration tests.

### Important Engineering Concepts Learned

- HTTP GET versus POST
- REST-style API endpoints
- JSON request and response bodies
- HTTP status codes and validation errors
- FastAPI routing decorators
- Pydantic models and required fields
- Type validation versus business-rule validation
- Python `Literal`
- Pydantic `model_dump()`
- Separation of concerns
- Unit testing versus API integration testing
- Automated positive and negative API testing

### Current Limitations

The API currently validates and formats ticket data but does not persist tickets to a database.

It also does not yet perform AI classification, troubleshoot IT incidents, execute tools, or enforce an operational escalation workflow.

### Next Steps

- Improve ticket validation and error handling.
- Develop structured response models.
- Extend reusable business logic.
- Continue toward LLM-assisted ticket classification and investigation.

## Day 4 — API Resource Management, Error Handling, and Test Isolation

**Status:** Completed

### Objectives

Extend the FastAPI backend to support ticket retrieval and in-memory creation, implement appropriate HTTP responses, enforce response contracts, and improve automated integration testing.

### Implemented

- Added dynamic path parameter support through `GET /tickets/{ticket_id}`.
- Implemented in-memory ticket storage using a Python dictionary (`tickets_db`).
- Updated `POST /tickets` to save incoming tickets.
- Changed successful ticket creation responses to HTTP `201 Created`.
- Implemented HTTP `404 Not Found` handling for nonexistent tickets using `HTTPException`.
- Added HTTP `409 Conflict` handling to prevent duplicate ticket IDs from overwriting existing records.
- Introduced a Pydantic `TicketResponse` model.
- Applied `response_model=TicketResponse` to validate and serialize outgoing POST responses.
- Added an automated duplicate-ticket integration test.
- Updated successful POST assertions to expect HTTP 201.
- Implemented a PyTest fixture to restore in-memory ticket data after each API test.

### API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Application health/status message |
| POST | `/tickets` | Create and process a ticket |
| GET | `/tickets/{ticket_id}` | Retrieve a ticket by ID |
| GET | `/tickets/demo/{ticket_id}` | Temporary demonstration endpoint for HTTP error handling |

### HTTP Responses

- `200 OK` — Successful ticket retrieval.
- `201 Created` — Successful ticket creation.
- `404 Not Found` — Ticket ID does not exist.
- `409 Conflict` — Ticket ID already exists.
- `422 Unprocessable Content` — Invalid request data or path parameters.

### Automated Testing

Unit tests:
- Valid ticket ID
- Missing ticket ID
- Invalid ticket ID type

API integration tests:
- Successful ticket creation
- Invalid priority rejection
- Duplicate ticket prevention and original-record preservation

**Regression result:** All six tests passed in the reported full suite. API tests also passed in a reordered execution.

### Important Engineering Concepts Learned

- HTTP status codes and resource-oriented API design
- FastAPI `HTTPException`
- Dynamic path parameters
- In-memory data structures
- HTTP 201 versus HTTP 200
- Duplicate-resource conflicts
- Pydantic response models
- Request versus response validation
- Automated API integration tests
- PyTest fixtures
- Test isolation and shared mutable state
- Separation of API routing and reusable Python business logic

### Current Limitations

- Ticket data is stored only in memory and is lost when the application process restarts.
- The temporary demonstration endpoint contains hardcoded data.
- Ticket IDs are supplied by clients rather than generated by a persistent database.
- Concurrency safety, authentication, authorization, and persistent storage are not yet implemented.
- AI classification, troubleshooting recommendations, and LLM tool calling remain planned functionality.

### Next Steps

- Expand validation and API test coverage.
- Improve application structure as additional functionality is introduced.
- Begin preparing the backend for persistent storage and AI-assisted ticket-processing workflows.

## Day 5 — Service Layer and Ticket Escalation Logic

**Status:** Completed

### Objectives

Improve backend architecture by introducing a reusable service layer and implementing deterministic business rules for ticket escalation.

### Implemented

- Created `ticket_service.py` to separate service operations from HTTP endpoint handling.
- Added `prepare_ticket()` to coordinate existing ticket-processing logic.
- Updated `POST /tickets` to call the service layer instead of calling `process_ticket()` directly.
- Implemented `should_escalate()` to flag High-priority VPN incidents for immediate review.
- Added parameterized PyTest coverage for escalation decisions.

### Business Rules

A ticket requires escalation when:

- Its priority is `High`.
- Its description contains `VPN`, using case-insensitive matching.

All other tested combinations return `False`.

### Automated Testing

Added five parameterized escalation test cases covering:

- High-priority VPN ticket — escalation required.
- Low-priority VPN ticket — no escalation.
- High-priority printer ticket — no escalation.
- Medium-priority VPN ticket — no escalation.
- Low-priority ticket with an empty description — no escalation.

**Expected full regression suite: 11 tests.**

### Important Engineering Concepts

- Service-layer architecture
- Separation of concerns
- Refactoring without changing the API contract
- Deterministic business rules
- Boolean conditions and logical operators
- Parameterized tests with PyTest
- Positive, negative, and edge-case testing

### Current Limitations

- Escalation decisions are not yet connected to API responses or operational workflows.
- The application does not automatically notify support teams.
- Ticket data is still stored in memory.
- No LLM classification or AI troubleshooting functionality has been introduced.

### Next Steps

Connect escalation decisions to ticket workflows, extend business-rule validation, and prepare the application for more advanced AI-assisted operations.

## Day 6 — API-Driven Ticket Triage

**Status:** Completed

### Objectives

Connect the deterministic ticket-escalation rule to the FastAPI backend and expose the decision through a validated API response.

### Implemented

- Integrated `should_escalate()` into the existing `POST /tickets` workflow.
- Extended the Pydantic `TicketResponse` model with `requires_escalation: bool`.
- Updated the API response to communicate whether a newly submitted ticket requires immediate review.
- Preserved the existing ticket-creation workflow and HTTP `201 Created` response.
- Extended the successful ticket-creation test to verify the escalation decision.
- Added three parameterized API integration tests for escalation behavior.

### Business Rules

A ticket receives `requires_escalation: true` when:

- Its priority is `High`.
- Its description contains `VPN`, using case-insensitive matching.

Otherwise, the API returns `requires_escalation: false`.

### Automated Testing

New API integration scenarios:

- High-priority VPN issue — escalation required.
- Low-priority VPN issue — escalation not required.
- High-priority printer issue — escalation not required.

**Expected full regression suite: 14 passing tests.**

### Architecture

The application now follows this workflow:

1. FastAPI receives the ticket and validates it using Pydantic.
2. The service layer generates the processed ticket message.
3. The escalation function evaluates the business rule.
4. The API returns a structured response containing the escalation decision.

### Current Limitations

- The escalation decision is returned to clients but does not trigger an operational action.
- Ticket storage remains in memory.
- The application does not yet use an LLM for classification, troubleshooting, or reasoning.
- Authentication, authorization, and persistent storage have not been implemented.

### Next Steps

Extend ticket triage into an actionable workflow while keeping business decisions separate from operational actions.

## Day 7 — Actionable Ticket Triage Recommendations

**Status:** Completed

### Objectives
Extend ticket triage beyond a Boolean escalation decision by generating a structured recommended action.

### Implemented
- Added `triage_ticket()` to `ticket_service.py`.
- Reused the existing `should_escalate()` business rule.
- Implemented two recommendations:
  - `immediate_it_review` for tickets requiring escalation.
  - `standard_queue` for tickets not requiring escalation.
- Refactored `POST /tickets` to call `triage_ticket()`.
- Extended the `TicketResponse` model with `recommended_action: str`.
- Updated the HTTP response to include the recommended action.

### Automated Testing
- Extended the existing parameterized API integration test to validate both escalation decisions and recommended actions.
- Verified three scenarios: High-priority VPN, Low-priority VPN, and High-priority printer.
- Expected full regression suite: **14 tests**.

### Engineering Concepts
- Separation of business decisions, recommendations, and actions.
- Reusing tested service-layer functionality.
- Maintaining backward-compatible response behavior during refactoring.
- Testing API response contracts.
- Deterministic workflows as a foundation for AI agents.

### Limitations
- Recommendations do not trigger external operations.
- No automatic notifications, ticket assignments, or Jira integrations.
- No LLM-powered ticket analysis yet.
- Ticket storage remains in memory.

### Next Steps
Introduce a controlled workflow for acting on recommendations, with validation and appropriate authorization before external actions are executed.