# Create a POLE Model Database Schema

This guide describes how to create a relational database schema for a POLE model using the common entity set of People, Organizations, Locations, and Events. It is written so it can be applied to PostgreSQL, SQL Server, or MySQL with minor syntax adjustments.

## 1. Purpose

The schema should support:
- storing core entities for people, organizations, locations, and events;
- linking entities through explicit relationships;
- maintaining a clear data dictionary for every table and field;
- enforcing validation rules and referential integrity.

## 2. Naming and Design Conventions

- Use lower_snake_case for table and column names.
- Use singular table names where practical (for example, `person`, `organization`, `location`, `event`).
- Use surrogate primary keys such as `uuid` or `bigint`.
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
| id | uuid | Yes | Primary key. |
| external_id | varchar(100) | No | External or source-system identifier. |
| full_name | varchar(255) | Yes | Full legal or display name. |
| preferred_name | varchar(100) | No | Preferred or common name. |
| person_type | varchar(100) | No | Classification such as individual, staff, contact, or beneficiary. |
| title | varchar(100) | No | Professional or honorific title. |
| description | text | No | Short narrative summary of the person. |
| date_of_birth | date | No | Date of birth. |
| date_of_death | date | No | Date of death when applicable. |
| gender | varchar(50) | No | Gender or gender identity value. |
| email | varchar(255) | No | Primary email address. |
| phone | varchar(50) | No | Primary phone number. |
| notes | text | No | Free-text notes. |
| status | varchar(50) | Yes | Lifecycle status such as active, inactive, or pending. |
| is_active | boolean | Yes | Indicates whether the record is active. |
| created_at | timestamp | Yes | Record creation timestamp. |
| updated_at | timestamp | Yes | Record last updated timestamp. |

### 3.2 Organizations table

Table name: `organizations`

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| id | uuid | Yes | Primary key. |
| external_id | varchar(100) | No | External or source-system identifier. |
| organization_name | varchar(255) | Yes | Official or display name. |
| legal_name | varchar(255) | No | Legal registration name when different from the display name. |
| organization_type | varchar(100) | No | Type such as company, agency, school, or team. |
| abbreviation | varchar(50) | No | Short form or acronym. |
| description | text | No | Short narrative description of the organization. |
| parent_organization_id | uuid | No | Self-referencing foreign key for parent organization. |
| registration_number | varchar(100) | No | Registration or legal identifier. |
| website | varchar(255) | No | Public website. |
| email | varchar(255) | No | Primary contact email. |
| phone | varchar(50) | No | Primary contact phone. |
| address_line_1 | varchar(255) | No | Street address line 1. |
| address_line_2 | varchar(255) | No | Street address line 2. |
| city | varchar(100) | No | City or locality. |
| state_province | varchar(100) | No | Region or state. |
| postal_code | varchar(50) | No | Postal or ZIP code. |
| country_code | varchar(10) | No | ISO country code. |
| notes | text | No | Free-text notes. |
| status | varchar(50) | Yes | Lifecycle status such as active, inactive, or pending. |
| is_active | boolean | Yes | Indicates whether the record is active. |
| created_at | timestamp | Yes | Record creation timestamp. |
| updated_at | timestamp | Yes | Record last updated timestamp. |

### 3.3 Locations table

Table name: `locations`

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| id | uuid | Yes | Primary key. |
| external_id | varchar(100) | No | External or source-system identifier. |
| location_name | varchar(255) | Yes | Name of the location. |
| location_type | varchar(100) | No | Type such as building, office, region, or site. |
| description | text | No | Short narrative description of the location. |
| address_line_1 | varchar(255) | No | Street address line 1. |
| address_line_2 | varchar(255) | No | Street address line 2. |
| city | varchar(100) | No | City or locality. |
| state_province | varchar(100) | No | Region or state. |
| postal_code | varchar(50) | No | Postal or ZIP code. |
| country_code | varchar(10) | No | ISO country code. |
| latitude | decimal(9,6) | No | Latitude coordinate. |
| longitude | decimal(9,6) | No | Longitude coordinate. |
| timezone | varchar(50) | No | Time zone for the location. |
| parent_location_id | uuid | No | Self-referencing foreign key for parent location. |
| notes | text | No | Free-text notes. |
| status | varchar(50) | Yes | Lifecycle status such as active, inactive, or pending. |
| is_active | boolean | Yes | Indicates whether the record is active. |
| created_at | timestamp | Yes | Record creation timestamp. |
| updated_at | timestamp | Yes | Record last updated timestamp. |

### 3.4 Events table

Table name: `events`

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| id | uuid | Yes | Primary key. |
| external_id | varchar(100) | No | External or source-system identifier. |
| event_name | varchar(255) | Yes | Name of the event. |
| event_type | varchar(100) | No | Type such as meeting, incident, project, or training. |
| description | text | No | Event description. |
| event_start_at | timestamp | Yes | Planned or actual start time. |
| event_end_at | timestamp | No | Planned or actual end time. |
| parent_event_id | uuid | No | Self-referencing foreign key for parent or related event. |
| location_id | uuid | No | Foreign key to the primary location. |
| organizer_organization_id | uuid | No | Foreign key to the organizing organization. |
| status | varchar(50) | Yes | Event lifecycle status such as planned, active, completed, or cancelled. |
| notes | text | No | Free-text notes. |
| is_active | boolean | Yes | Indicates whether the record is active. |
| created_at | timestamp | Yes | Record creation timestamp. |
| updated_at | timestamp | Yes | Record last updated timestamp. |

## 4. Relationship Tables

### 4.1 `person_organizations`

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| person_id | uuid | Yes | Foreign key to `people.id`. |
| organization_id | uuid | Yes | Foreign key to `organizations.id`. |
| role | varchar(100) | No | Role such as employee, contact, member, or owner. |
| started_at | date | No | Start date for the relationship. |
| ended_at | date | No | End date for the relationship. |
| is_primary | boolean | No | Marks the primary organization for a person. |
| created_at | timestamp | Yes | Record creation timestamp. |
| updated_at | timestamp | Yes | Record last updated timestamp. |

### 4.2 `event_people`

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| event_id | uuid | Yes | Foreign key to `events.id`. |
| person_id | uuid | Yes | Foreign key to `people.id`. |
| role | varchar(100) | No | Role such as attendee, organizer, speaker, or responder. |
| participation_status | varchar(50) | No | Status such as confirmed, attended, or cancelled. |
| created_at | timestamp | Yes | Record creation timestamp. |
| updated_at | timestamp | Yes | Record last updated timestamp. |

### 4.3 `event_organizations`

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| event_id | uuid | Yes | Foreign key to `events.id`. |
| organization_id | uuid | Yes | Foreign key to `organizations.id`. |
| role | varchar(100) | No | Role such as host, sponsor, or participant. |
| created_at | timestamp | Yes | Record creation timestamp. |
| updated_at | timestamp | Yes | Record last updated timestamp. |

### 4.4 `event_locations`

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| event_id | uuid | Yes | Foreign key to `events.id`. |
| location_id | uuid | Yes | Foreign key to `locations.id`. |
| role | varchar(100) | No | Role such as primary, alternate, or virtual. |
| created_at | timestamp | Yes | Record creation timestamp. |
| updated_at | timestamp | Yes | Record last updated timestamp. |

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
9. `is_active` should default to `true`.
10. Indexes should be created on `organization_name`, `location_name`, `event_start_at`, `event_end_at`, `status`, and relationship foreign keys.
11. Where the source document includes validation notes about allowable values, code lists, or mandatory fields, those notes should override the defaults in this guide.

## 6. Example DDL Outline

The following example shows the structure in PostgreSQL-style SQL.

```sql
CREATE TABLE people (
    id UUID PRIMARY KEY,
    external_id VARCHAR(100) UNIQUE,
    full_name VARCHAR(255) NOT NULL,
    preferred_name VARCHAR(100),
    person_type VARCHAR(100),
    title VARCHAR(100),
    description TEXT,
    date_of_birth DATE,
    date_of_death DATE,
    gender VARCHAR(50),
    email VARCHAR(255),
    phone VARCHAR(50),
    notes TEXT,
    status VARCHAR(50) NOT NULL DEFAULT 'active',
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE organizations (
    id UUID PRIMARY KEY,
    external_id VARCHAR(100) UNIQUE,
    organization_name VARCHAR(255) NOT NULL,
    legal_name VARCHAR(255),
    organization_type VARCHAR(100),
    abbreviation VARCHAR(50),
    description TEXT,
    parent_organization_id UUID REFERENCES organizations(id),
    registration_number VARCHAR(100),
    website VARCHAR(255),
    email VARCHAR(255),
    phone VARCHAR(50),
    address_line_1 VARCHAR(255),
    address_line_2 VARCHAR(255),
    city VARCHAR(100),
    state_province VARCHAR(100),
    postal_code VARCHAR(50),
    country_code VARCHAR(10),
    notes TEXT,
    status VARCHAR(50) NOT NULL DEFAULT 'active',
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE locations (
    id UUID PRIMARY KEY,
    external_id VARCHAR(100) UNIQUE,
    location_name VARCHAR(255) NOT NULL,
    location_type VARCHAR(100),
    description TEXT,
    address_line_1 VARCHAR(255),
    address_line_2 VARCHAR(255),
    city VARCHAR(100),
    state_province VARCHAR(100),
    postal_code VARCHAR(50),
    country_code VARCHAR(10),
    latitude DECIMAL(9,6),
    longitude DECIMAL(9,6),
    timezone VARCHAR(50),
    parent_location_id UUID REFERENCES locations(id),
    notes TEXT,
    status VARCHAR(50) NOT NULL DEFAULT 'active',
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE events (
    id UUID PRIMARY KEY,
    external_id VARCHAR(100) UNIQUE,
    event_name VARCHAR(255) NOT NULL,
    event_type VARCHAR(100),
    description TEXT,
    event_start_at TIMESTAMP NOT NULL,
    event_end_at TIMESTAMP,
    parent_event_id UUID REFERENCES events(id),
    location_id UUID REFERENCES locations(id),
    organizer_organization_id UUID REFERENCES organizations(id),
    status VARCHAR(50) NOT NULL DEFAULT 'planned',
    notes TEXT,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CHECK (event_end_at IS NULL OR event_end_at >= event_start_at)
);

CREATE TABLE person_organizations (
    person_id UUID NOT NULL REFERENCES people(id),
    organization_id UUID NOT NULL REFERENCES organizations(id),
    role VARCHAR(100),
    started_at DATE,
    ended_at DATE,
    is_primary BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (person_id, organization_id)
);

CREATE TABLE event_people (
    event_id UUID NOT NULL REFERENCES events(id),
    person_id UUID NOT NULL REFERENCES people(id),
    role VARCHAR(100),
    participation_status VARCHAR(50),
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (event_id, person_id)
);

CREATE TABLE event_organizations (
    event_id UUID NOT NULL REFERENCES events(id),
    organization_id UUID NOT NULL REFERENCES organizations(id),
    role VARCHAR(100),
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (event_id, organization_id)
);

CREATE TABLE event_locations (
    event_id UUID NOT NULL REFERENCES events(id),
    location_id UUID NOT NULL REFERENCES locations(id),
    role VARCHAR(100),
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (event_id, location_id)
);
```

## 7. Implementation Checklist

- Create the four core tables first.
- Add the relationship tables once the core tables are stable.
- Add constraints and indexes.
- Populate reference data for controlled values such as `status`, `organization_type`, `location_type`, and `event_type`.
- Validate sample records against the rules in section 5.
