# Database Schema Diagram Instructions

This document explains how to create a clear database schema diagram for the POLE model.

## Purpose

A schema diagram should show:
- the main entities in the database
- the relationships between them
- the key fields used to connect tables
- any important constraints or notes

## Recommended Tools

Use one of the following tools to create the diagram:
- Mermaid in a Markdown file
- draw.io
- dbdiagram.io
- Lucidchart
- Microsoft Visio

For this repository, Mermaid is a simple and portable option.

## Diagram Structure

Include the following sections in the diagram:

1. Core entities
   - people
   - organizations
   - locations
   - events
   - objects

2. Relationship tables
   - event_people
   - event_locations
   - person_objects
   - organization_people
   - organization_events
   - organization_objects

3. Key fields
   - id
   - name fields
   - type fields
   - timestamps or dates where relevant
   - foreign key references

## Naming Conventions

Use consistent naming:
- table names should be lowercase and descriptive
- column names should be lowercase with underscores
- primary keys should use id
- foreign keys should follow the pattern `<table>_id`

## Diagram Content Checklist

Ensure the diagram includes:
- each table name
- primary keys
- foreign keys
- relationship direction
- cardinality where useful
- notes for important business rules

## Mermaid Example

Use a Mermaid ER diagram like the following:

```mermaid
erDiagram
    PEOPLE {
        int id PK
        string full_name
        string preferred_name
        string email
        string title
        string description
    }

    ORGANIZATIONS {
        int id PK
        string organization_name
        string organization_type
        string description
    }

    LOCATIONS {
        int id PK
        string location_name
        string location_type
        string city
        string description
    }

    EVENTS {
        int id PK
        string event_name
        string event_type
        datetime event_start_at
        datetime event_end_at
        string description
    }

    OBJECTS {
        int id PK
        string object_name
        string object_type
        string description
    }

    EVENT_PEOPLE {
        int id PK
        int event_id FK
        int person_id FK
        string role
    }

    EVENT_LOCATIONS {
        int id PK
        int event_id FK
        int location_id FK
    }

    PERSON_OBJECTS {
        int id PK
        int person_id FK
        int object_id FK
        string role
    }

    PEOPLE ||--o{ EVENT_PEOPLE : participates_in
    EVENTS ||--o{ EVENT_PEOPLE : includes
    EVENTS ||--o{ EVENT_LOCATIONS : occurs_at
    LOCATIONS ||--o{ EVENT_LOCATIONS : hosts
    PEOPLE ||--o{ PERSON_OBJECTS : owns
    OBJECTS ||--o{ PERSON_OBJECTS : is_related_to
```

## Steps to Create the Diagram

1. Review the schema definitions and table list.
2. Identify the core entities and relationship tables.
3. List primary keys and foreign keys.
4. Choose a diagram tool.
5. Add tables and connect them with relationships.
6. Label cardinality and key fields.
7. Review the final diagram for clarity.
8. Save the diagram in the repository as a Markdown file or export it as an image.

## Notes

- Keep the diagram readable rather than overly detailed.
- Group related tables if the diagram becomes crowded.
- Add a short legend if the notation is not obvious.
- Update the diagram whenever the schema changes.
