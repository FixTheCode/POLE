# Create a POLE Model Database Schema for SQLite

This guide describes how to create a SQLite schema for a POLE model using the common entity set of People, Organizations, Locations, and Events. It is written to provide the same structure as the general POLE model document while using SQLite-compatible SQL.

## 1. Purpose

The schema should support:
- storing core entities for people, organizations, locations, and events;
- linking entities through explicit relationships;
- maintaining a clear data dictionary for every table and field;
- enforcing validation rules and referential integrity in SQLite.

## 2. Naming and Design Conventions

- Use lower_snake_case for table and column names.
- Use singular table names where practical (for example, `person`, `organization`, `location`, `event`).
- Use `INTEGER` primary keys for simple SQLite-based identity management.
- Add `created_at` and `updated_at` columns to every table.
- Prefer `is_active` for soft-delete behavior where the source model requires historical retention.
- Use foreign keys for all relationship links.
- Add indexes on frequently filtered and joined columns.
- Ensure every core component table includes the minimum completeness fields required for identity, classification, description, status, contact details, and auditability.

## 3. Core Schema Structure

Each POLE component table should include the following minimum completeness groups:
- Identity: `id`, `external_id`.
- Name and classification: a primary name field and a type/category field.
- Description and status: a narrative field and a lifecycle status field.
- Contact and location context: where relevant, email, phone, address, or parent/related location.
- Audit and lifecycle: `is_active`, `created_at`, and `updated_at`.

### 3.1 People table

Table name: `people`

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| id | integer | Yes | Primary key. |
| external_id | text | No | External or source-system identifier. |
| full_name | text | Yes | Full legal or display name. |
| preferred_name | text | No | Preferred or common name. |
| person_type | text | No | Classification such as individual, staff, contact, or beneficiary. |
| title | text | No | Professional or honorific title. |
| description | text | No | Short narrative summary of the person. |
| date_of_birth | text | No | Date of birth as ISO date text. |
| date_of_death | text | No | Date of death when applicable. |
| gender | text | No | Gender or gender identity value. |
| email | text | No | Primary email address. |
| phone | text | No | Primary phone number. |
| notes | text | No | Free-text notes. |
| status | text | Yes | Lifecycle status such as active, inactive, or pending. |
| is_active | integer | Yes | Indicates whether the record is active. |
| created_at | text | Yes | Record creation timestamp. |
| updated_at | text | Yes | Record last updated timestamp. |

### 3.2 Organizations table

Table name: `organizations`

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| id | integer | Yes | Primary key. |
| external_id | text | No | External or source-system identifier. |
| organization_name | text | Yes | Official or display name. |
| legal_name | text | No | Legal registration name when different from the display name. |
| organization_type | text | No | Type such as company, agency, school, or team. |
| abbreviation | text | No | Short form or acronym. |
| description | text | No | Short narrative description of the organization. |
| parent_organization_id | integer | No | Self-referencing foreign key for parent organization. |
| registration_number | text | No | Registration or legal identifier. |
| website | text | No | Public website. |
| email | text | No | Primary contact email. |
| phone | text | No | Primary contact phone. |
| address_line_1 | text | No | Street address line 1. |
| address_line_2 | text | No | Street address line 2. |
| city | text | No | City or locality. |
| state_province | text | No | Region or state. |
| postal_code | text | No | Postal or ZIP code. |
| country_code | text | No | ISO country code. |
| notes | text | No | Free-text notes. |
| status | text | Yes | Lifecycle status such as active, inactive, or pending. |
| is_active | integer | Yes | Indicates whether the record is active. |
| created_at | text | Yes | Record creation timestamp. |
| updated_at | text | Yes | Record last updated timestamp. |

### 3.3 Locations table

Table name: `locations`

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| id | integer | Yes | Primary key. |
| external_id | text | No | External or source-system identifier. |
| location_name | text | Yes | Name of the location. |
| location_type | text | No | Type such as building, office, region, or site. |
| description | text | No | Short narrative description of the location. |
| address_line_1 | text | No | Street address line 1. |
| address_line_2 | text | No | Street address line 2. |
| city | text | No | City or locality. |
| state_province | text | No | Region or state. |
| postal_code | text | No | Postal or ZIP code. |
| country_code | text | No | ISO country code. |
| latitude | real | No | Latitude coordinate. |
| longitude | real | No | Longitude coordinate. |
| timezone | text | No | Time zone for the location. |
| parent_location_id | integer | No | Self-referencing foreign key for parent location. |
| notes | text | No | Free-text notes. |
| status | text | Yes | Lifecycle status such as active, inactive, or pending. |
| is_active | integer | Yes | Indicates whether the record is active. |
| created_at | text | Yes | Record creation timestamp. |
| updated_at | text | Yes | Record last updated timestamp. |

### 3.4 Events table

Table name: `events`

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| id | integer | Yes | Primary key. |
| external_id | text | No | External or source-system identifier. |
| event_name | text | Yes | Name of the event. |
| event_type | text | No | Type such as meeting, incident, project, or training. |
| description | text | No | Event description. |
| event_start_at | text | Yes | Planned or actual start time as ISO datetime text. |
| event_end_at | text | No | Planned or actual end time. |
| parent_event_id | integer | No | Self-referencing foreign key for parent or related event. |
| location_id | integer | No | Foreign key to the primary location. |
| organizer_organization_id | integer | No | Foreign key to the organizing organization. |
| status | text | Yes | Event lifecycle status such as planned, active, completed, or cancelled. |
| notes | text | No | Free-text notes. |
| is_active | integer | Yes | Indicates whether the record is active. |
| created_at | text | Yes | Record creation timestamp. |
| updated_at | text | Yes | Record last updated timestamp. |

## 4. Relationship Tables

### 4.1 `person_organizations`

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| person_id | integer | Yes | Foreign key to `people.id`. |
| organization_id | integer | Yes | Foreign key to `organizations.id`. |
| role | text | No | Role such as employee, contact, member, or owner. |
| started_at | text | No | Start date as ISO date text. |
| ended_at | text | No | End date as ISO date text. |
| is_primary | integer | No | Marks the primary organization for a person. |
| created_at | text | Yes | Record creation timestamp. |
| updated_at | text | Yes | Record last updated timestamp. |

### 4.2 `event_people`

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| event_id | integer | Yes | Foreign key to `events.id`. |
| person_id | integer | Yes | Foreign key to `people.id`. |
| role | text | No | Role such as attendee, organizer, speaker, or responder. |
| participation_status | text | No | Status such as confirmed, attended, or cancelled. |
| created_at | text | Yes | Record creation timestamp. |
| updated_at | text | Yes | Record last updated timestamp. |

### 4.3 `event_organizations`

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| event_id | integer | Yes | Foreign key to `events.id`. |
| organization_id | integer | Yes | Foreign key to `organizations.id`. |
| role | text | No | Role such as host, sponsor, or participant. |
| created_at | text | Yes | Record creation timestamp. |
| updated_at | text | Yes | Record last updated timestamp. |

### 4.4 `event_locations`

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| event_id | integer | Yes | Foreign key to `events.id`. |
| location_id | integer | Yes | Foreign key to `locations.id`. |
| role | text | No | Role such as primary, alternate, or virtual. |
| created_at | text | Yes | Record creation timestamp. |
| updated_at | text | Yes | Record last updated timestamp. |

## 5. Validation Notes to Apply

The schema should comply with the following validation rules:

1. Primary keys must be unique and not null.
2. All foreign keys must reference an existing parent record.
3. `event_end_at` must be greater than or equal to `event_start_at` when present.
4. `full_name`, `organization_name`, `location_name`, and `event_name` must not be blank.
5. `external_id` should be unique where populated.
6. `email` values should follow a valid email format where populated.
7. `status` values should be restricted to a controlled list or a lookup table if the source document requires it.
8. `created_at` and `updated_at` should be set automatically by the database or application layer.
9. `is_active` should default to `1`.
10. Indexes should be created on `organization_name`, `location_name`, `event_start_at`, `event_end_at`, `status`, and relationship foreign keys.
11. Where the source document includes validation notes about allowable values, code lists, or mandatory fields, those notes should override the defaults in this guide.

## 6. Example SQLite DDL Outline

```sql
PRAGMA foreign_keys = ON;

CREATE TABLE people (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    external_id TEXT UNIQUE,
    full_name TEXT NOT NULL,
    preferred_name TEXT,
    person_type TEXT,
    title TEXT,
    description TEXT,
    date_of_birth TEXT,
    date_of_death TEXT,
    gender TEXT,
    email TEXT,
    phone TEXT,
    notes TEXT,
    status TEXT NOT NULL DEFAULT 'active',
    is_active INTEGER NOT NULL DEFAULT 1,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE organizations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    external_id TEXT UNIQUE,
    organization_name TEXT NOT NULL,
    legal_name TEXT,
    organization_type TEXT,
    abbreviation TEXT,
    description TEXT,
    parent_organization_id INTEGER REFERENCES organizations(id),
    registration_number TEXT,
    website TEXT,
    email TEXT,
    phone TEXT,
    address_line_1 TEXT,
    address_line_2 TEXT,
    city TEXT,
    state_province TEXT,
    postal_code TEXT,
    country_code TEXT,
    notes TEXT,
    status TEXT NOT NULL DEFAULT 'active',
    is_active INTEGER NOT NULL DEFAULT 1,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE locations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    external_id TEXT UNIQUE,
    location_name TEXT NOT NULL,
    location_type TEXT,
    description TEXT,
    address_line_1 TEXT,
    address_line_2 TEXT,
    city TEXT,
    state_province TEXT,
    postal_code TEXT,
    country_code TEXT,
    latitude REAL,
    longitude REAL,
    timezone TEXT,
    parent_location_id INTEGER REFERENCES locations(id),
    notes TEXT,
    status TEXT NOT NULL DEFAULT 'active',
    is_active INTEGER NOT NULL DEFAULT 1,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    external_id TEXT UNIQUE,
    event_name TEXT NOT NULL,
    event_type TEXT,
    description TEXT,
    event_start_at TEXT NOT NULL,
    event_end_at TEXT,
    parent_event_id INTEGER REFERENCES events(id),
    location_id INTEGER REFERENCES locations(id),
    organizer_organization_id INTEGER REFERENCES organizations(id),
    status TEXT NOT NULL DEFAULT 'planned',
    notes TEXT,
    is_active INTEGER NOT NULL DEFAULT 1,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CHECK (event_end_at IS NULL OR event_end_at >= event_start_at)
);

CREATE TABLE person_organizations (
    person_id INTEGER NOT NULL REFERENCES people(id),
    organization_id INTEGER NOT NULL REFERENCES organizations(id),
    role TEXT,
    started_at TEXT,
    ended_at TEXT,
    is_primary INTEGER DEFAULT 0,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (person_id, organization_id)
);

CREATE TABLE event_people (
    event_id INTEGER NOT NULL REFERENCES events(id),
    person_id INTEGER NOT NULL REFERENCES people(id),
    role TEXT,
    participation_status TEXT,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (event_id, person_id)
);

CREATE TABLE event_organizations (
    event_id INTEGER NOT NULL REFERENCES events(id),
    organization_id INTEGER NOT NULL REFERENCES organizations(id),
    role TEXT,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (event_id, organization_id)
);

CREATE TABLE event_locations (
    event_id INTEGER NOT NULL REFERENCES events(id),
    location_id INTEGER NOT NULL REFERENCES locations(id),
    role TEXT,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (event_id, location_id)
);
```

## 7. Implementation Checklist

- Create the four core tables first.
- Add the relationship tables once the core tables are stable.
- Add constraints and indexes.
- Populate reference data for controlled values such as `status`, `organization_type`, `location_type`, and `event_type`.
- Validate sample records against the rules in section 5.
