# FastAPI Project Management API

A production-oriented Project Management REST API built with **FastAPI, Python, PostgreSQL, SQLAlchemy, and Redis**.

The goal of this project is to explore intermediate-to-advanced backend development concepts, scalable application architecture, asynchronous programming, authentication, authorization, background processing, and production deployment.

Inspired by project management platforms such as Jira and Trello.

---

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | REST API framework |
| Pydantic | Data validation and serialization |
| SQLAlchemy | ORM and database interactions |
| PostgreSQL | Relational database |
| Alembic | Database migrations |
| Redis | Caching and message broker |
| Celery | Background task processing |
| Pytest | Automated testing |
| Docker | Containerization |
| GitHub Actions | CI/CD |

---

## Getting Started

### Prerequisites

- [Git](https://git-scm.com/)
- [Docker](https://docs.docker.com/get-docker/) with Compose
- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- OpenSSL *(optional, for generating the secret key)*

### Setup

1. Clone the repo:
   ```bash
   git clone https://github.com/Teds30/fastapi-project-management-api.git
   cd fastapi-project-management-api
   ```

2. Create your env file:
   ```bash
   cp .env.example .env
   ```

3. Generate a secret key and paste it into `SECRET_KEY` in `.env`:
   ```bash
   openssl rand -hex 32
   ```

4. Check that `DATABASE_URL` matches your `POSTGRES_*` values.

5. Start the database and wait until it reports healthy:
   ```bash
   docker compose up -d
   docker compose ps
   ```

6. Install dependencies:
   ```bash
   uv sync
   ```

7. Apply database migrations:
   ```bash
   uv run alembic upgrade head
   ```

8. Run the API:
   ```bash
   uv run uvicorn app.main:app --reload
   ```

9. Open the docs at http://127.0.0.1:8000/docs

### Environment Variables

| Variable | Required | Notes |
|---|---|---|
| `SECRET_KEY` | Yes | At least 32 characters. The app won't start without it. |
| `DATABASE_URL` | Yes | Postgres connection string |
| `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB` | Yes | Used by Docker Compose to create the database |
| `ALGORITHM` | No | Defaults to `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | No | Defaults to `15` |
| `REFRESH_TOKEN_EXPIRE_DAYS` | No | Defaults to `7` |
| `CORS_ORIGINS` | No | JSON list, e.g. `["http://localhost:3000"]` |

### Notes

- Restart the server after changing `.env`.
- `POSTGRES_*` values only apply the first time the database volume is created. To reset the database (this deletes all data):
  ```bash
  docker compose down -v
  ```

---

## Implementation Roadmap

### Phase 1: Project Foundation

- [x] Initialize Python project using `uv`
- [x] Configure project dependencies
- [x] Establish modular application architecture
- [x] Configure environment variables using Pydantic Settings
- [x] Configure PostgreSQL connection
- [x] Implement SQLAlchemy database models
- [x] Configure Alembic migrations
- [x] Implement centralized exception handling
- [x] Implement consistent API response structures
- [x] Configure application logging

### Phase 2: Authentication and Security

- [x] User registration
- [x] User login
- [x] JWT access token authentication
- [x] Refresh token implementation
- [x] Refresh token rotation and revocation
- [x] Password hashing and verification
- [x] Change authenticated password
- [ ] Password reset functionality
- [ ] Email verification
- [x] OAuth2 integration (partial: password flow only)
- [x] Authentication middleware/dependencies
- [x] Rate limiting
- [ ] Security headers and CORS configuration

### Phase 3: User and Organization Management

- [ ] User profile management
- [ ] Organization CRUD
- [ ] Organization membership management
- [ ] Organization invitations
- [ ] Accept/reject invitations
- [ ] Organization member management
- [ ] Implement multi-tenancy
- [ ] Enforce tenant data isolation
- [ ] Implement organization-level permissions

### Phase 4: Roles and Permissions (RBAC)

- [ ] Implement roles management
- [ ] Implement permissions management
- [ ] Role-permission relationships
- [ ] User-role assignments
- [ ] Organization-specific roles
- [ ] Implement permission-based authorization
- [ ] Implement resource ownership validation
- [ ] Implement policy-based authorization
- [ ] Protect endpoints using authorization dependencies
- [ ] Prevent cross-tenant resource access

Example roles:

- Organization Owner
- Administrator
- Project Manager
- Member
- Viewer

### Phase 5: Project Management

- [ ] Create projects
- [ ] Retrieve projects
- [ ] Update projects
- [ ] Delete projects
- [ ] Assign project managers
- [ ] Add/remove project members
- [ ] Project status management
- [ ] Project visibility and access control
- [ ] Project deadlines
- [ ] Project activity tracking

### Phase 6: Task Management

- [ ] Create tasks
- [ ] Retrieve tasks
- [ ] Update tasks
- [ ] Delete tasks
- [ ] Assign tasks to users
- [ ] Task priority management
- [ ] Task status management
- [ ] Task due dates
- [ ] Task labels and categories
- [ ] Task dependencies
- [ ] Subtasks
- [ ] Task comments
- [ ] Task attachments
- [ ] Task activity history

### Phase 7: Advanced Database Operations

- [ ] Implement SQLAlchemy AsyncSession
- [ ] Implement async database operations
- [ ] Understand eager loading and lazy loading
- [ ] Prevent N+1 query problems
- [ ] Implement database transactions
- [ ] Implement Unit of Work pattern
- [ ] Configure connection pooling
- [ ] Implement database indexing
- [ ] Optimize complex database queries
- [ ] Implement pagination
- [ ] Implement filtering and sorting
- [ ] Implement search functionality

### Phase 8: Background Processing

- [ ] Configure Redis
- [ ] Implement FastAPI BackgroundTasks
- [ ] Configure Celery workers
- [ ] Implement asynchronous email notifications
- [ ] Implement task assignment notifications
- [ ] Implement scheduled reminders
- [ ] Implement task retry mechanisms
- [ ] Implement periodic background jobs
- [ ] Monitor background task execution

### Phase 9: Caching and Performance

- [ ] Implement Redis caching
- [ ] Implement cache-aside pattern
- [ ] Configure cache expiration (TTL)
- [ ] Implement cache invalidation
- [ ] Cache frequently accessed resources
- [ ] Implement Redis-based rate limiting
- [ ] Profile API performance
- [ ] Optimize database queries

### Phase 10: Notifications and Real-Time Features

- [ ] Implement notification management
- [ ] Read/unread notification status
- [ ] Notification preferences
- [ ] Implement WebSocket connections
- [ ] Real-time task updates
- [ ] Real-time project notifications
- [ ] Implement Server-Sent Events (SSE)

### Phase 11: Auditing and Reporting

- [ ] Implement activity logs
- [ ] Track user actions
- [ ] Track project changes
- [ ] Track task changes
- [ ] Implement audit trail
- [ ] Project progress reports
- [ ] Task completion reports
- [ ] User workload reports
- [ ] Dashboard aggregation endpoints

### Phase 12: Testing and Quality Assurance

- [ ] Configure Pytest
- [ ] Implement reusable test fixtures
- [ ] Unit tests
- [ ] Integration tests
- [ ] API endpoint tests
- [ ] Authentication tests
- [ ] Authorization tests
- [ ] Multi-tenancy isolation tests
- [ ] Database transaction tests
- [ ] Background task tests
- [ ] Mock external dependencies
- [ ] Achieve meaningful test coverage

### Phase 13: Production Readiness

- [ ] Create production Dockerfile
- [ ] Implement multi-stage Docker builds
- [ ] Configure Docker Compose
- [ ] Configure Nginx reverse proxy
- [ ] Configure production PostgreSQL
- [ ] Configure Redis
- [ ] Configure Celery workers
- [ ] Implement health check endpoints
- [ ] Implement structured logging
- [ ] Integrate Sentry for error tracking
- [ ] Configure CI/CD using GitHub Actions
- [ ] Automate testing in CI pipeline
- [ ] Automate Docker image builds
- [ ] Deploy to a Linux server
- [ ] Configure HTTPS
- [ ] Configure database backups
- [ ] Document deployment procedures

---

## Suggested Application Architecture

```text
fastapi-project-management-api/
│
├── src/
│   └── app/
│       │
│       ├── main.py
│       │
│       ├── core/
│       │   ├── config.py
│       │   ├── security.py
│       │   ├── database.py
│       │   ├── exceptions.py
│       │   └── logging.py
│       │
│       ├── api/
│       │   ├── router.py
│       │   └── dependencies.py
│       │
│       ├── modules/
│       │   │
│       │   ├── auth/
│       │   │   ├── router.py
│       │   │   ├── service.py
│       │   │   ├── repository.py
│       │   │   ├── schemas.py
│       │   │   └── models.py
│       │   │
│       │   ├── users/
│       │   │   ├── router.py
│       │   │   ├── service.py
│       │   │   ├── repository.py
│       │   │   ├── schemas.py
│       │   │   └── models.py
│       │   │
│       │   ├── organizations/
│       │   │   ├── router.py
│       │   │   ├── service.py
│       │   │   ├── repository.py
│       │   │   ├── schemas.py
│       │   │   └── models.py
│       │   │
│       │   ├── projects/
│       │   │   ├── router.py
│       │   │   ├── service.py
│       │   │   ├── repository.py
│       │   │   ├── schemas.py
│       │   │   └── models.py
│       │   │
│       │   ├── tasks/
│       │   │   ├── router.py
│       │   │   ├── service.py
│       │   │   ├── repository.py
│       │   │   ├── schemas.py
│       │   │   └── models.py
│       │   │
│       │   ├── roles/
│       │   │   ├── router.py
│       │   │   ├── service.py
│       │   │   ├── repository.py
│       │   │   ├── schemas.py
│       │   │   └── models.py
│       │   │
│       │   ├── permissions/
│       │   │   ├── router.py
│       │   │   ├── service.py
│       │   │   ├── repository.py
│       │   │   └── schemas.py
│       │   │
│       │   ├── comments/
│       │   │   ├── router.py
│       │   │   ├── service.py
│       │   │   ├── repository.py
│       │   │   ├── schemas.py
│       │   │   └── models.py
│       │   │
│       │   └── notifications/
│       │       ├── router.py
│       │       ├── service.py
│       │       ├── repository.py
│       │       ├── schemas.py
│       │       └── models.py
│       │
│       ├── infrastructure/
│       │   ├── cache/
│       │   │   └── redis.py
│       │   ├── queue/
│       │   │   ├── celery.py
│       │   │   └── tasks.py
│       │   ├── storage/
│       │   │   └── file_storage.py
│       │   └── email/
│       │       └── mailer.py
│       │
│       ├── shared/
│       │   ├── repositories/
│       │   │   └── base_repository.py
│       │   ├── services/
│       │   ├── schemas/
│       │   ├── enums/
│       │   ├── exceptions/
│       │   └── utilities/
│       │
│       └── workers/
│           └── scheduled_tasks.py
│
├── alembic/
│   ├── versions/
│   └── env.py
│
├── tests/
│   ├── conftest.py
│   ├── unit/
│   │   ├── services/
│   │   └── repositories/
│   ├── integration/
│   │   └── database/
│   └── api/
│       ├── auth/
│       ├── users/
│       ├── projects/
│       └── tasks/
│
├── docker/
│   └── nginx/
│       └── default.conf
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── .env
├── .env.example
├── .gitignore
├── Dockerfile
├── compose.yaml
├── pyproject.toml
├── uv.lock
└── README.md
```

*Architecture is a starting point and can evolve as the application grows.*

---

## Development Principles

- SOLID principles
- Clean Architecture
- Separation of concerns
- Dependency Injection
- Repository Pattern
- Service Layer Pattern
- Unit of Work Pattern
- Domain-Driven Design concepts
- DRY and KISS principles
- Automated testing
- Secure-by-default development

---

## Project Goals

By completing this project, the objectives are to:

1. Develop a deeper understanding of Python and FastAPI.
2. Build scalable and maintainable REST APIs.
3. Understand asynchronous programming in Python.
4. Implement enterprise-level authentication and authorization.
5. Understand multi-tenant SaaS architecture.
6. Work with background processing and distributed tasks.
7. Improve database design and query optimization.
8. Implement automated testing strategies.
9. Containerize and deploy a production-ready backend.

---

## Progress Tracking

**Status:** In Development

This checklist serves as the implementation roadmap. Features will be implemented incrementally, tested, documented, and reviewed before moving to the next phase.