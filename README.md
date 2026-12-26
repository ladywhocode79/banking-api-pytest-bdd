# Banking / Booking API Automation Framework (`pytest-bdd` + `httpx` + `Pydantic`)

A production-grade Python API test automation framework demonstrating scalable architecture, contract validation, parallel execution, and clean BDD separation.

## Architecture Diagram

```mermaid
flowchart TD
    subgraph Execution["CI/CD & Test Runner Layer"]
        CI["GitLab CI / GitHub Actions"] --> Runner["Pytest + pytest-xdist (Parallel Workers)"]
    end

    subgraph BDD["Behavior Layer (pytest-bdd)"]
        Feature["Gherkin .feature Files<br/>(Declarative Business Scenarios)"] --> Steps["Step Definitions<br/>(Given / When / Then)"]
        Steps <--> Ctx["Function-Scoped<br/>ScenarioContext Fixture"]
    end

    subgraph Core["Framework Core & Patterns"]
        Steps --> Client["Domain API Clients<br/>(Service Object Pattern)"]
        Client --> Base["BaseAPIClient<br/>(Pooling, Retries, Logging, X-Request-ID)"]
        Steps --> Models["Pydantic v2 Models & Factories<br/>(Request Builders & Schema Validation)"]
        Fixtures["conftest.py Layered Fixtures<br/>(Session Auth, Yield Teardown)"] -.-> Steps
        Fixtures -.-> Client
    end

    subgraph SUT["System Under Test"]
        Base -->|HTTPS / REST| API["Restful-Booker Sandbox API"]
    end