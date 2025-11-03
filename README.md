# LinkQueue

A personal, self-hosted "read-it-later" API service for saving and managing links. Built with FastAPI, it provides a clean backend for a seamless content queueing experience.

## System Architecture

The project follows a 3-layer architecture for separation of concerns, testability, and maintainability.

```mermaid
classDiagram
    class LinkRouter {
        +search_links()
        +get_link()
        +create_link()
        +update_link()
        +delete_link()
    }

    class LinkService {
        +search_links()
        +get_link()
        +create_link()
        +update_link()
        +delete_link()
    }

    class LinkRepository {
        +search_links()
        +get_link_by_id()
        +create_link()
        +update_link()
        +delete_link()
    }

    LinkRouter --> LinkService : depends on
    LinkService --> LinkRepository : depends on
```

## Project Structure

```
linkqueue/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app instance and root router
│   ├── models.py            # Pydantic models (Link, LinkCreate, LinkUpdate)
│   ├── database.py          # Database configuration and session management
│   ├── routers/
│   │   ├── __init__.py
│   │   └── links.py         # LinkRouter (FastAPI's APIRouter)
│   ├── services/
│   │   ├── __init__.py
│   │   └── link_service.py  # LinkService (business logic layer)
│   └── repositories/
│       ├── __init__.py
│       └── link_repository.py # LinkRepository (data access layer)
```

## API Features
- Create, read, update, and delete saved links
- Filter and search through your link collection
- Automatic URL validation and metadata extraction
- Interactive API documentation at `/docs`
