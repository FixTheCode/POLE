PRAGMA foreign_keys = ON;

-- Create supporting tables for the seed script if they do not already exist.
CREATE TABLE IF NOT EXISTS people (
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

CREATE TABLE IF NOT EXISTS organizations (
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

CREATE TABLE IF NOT EXISTS locations (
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

CREATE TABLE IF NOT EXISTS events (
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

CREATE TABLE IF NOT EXISTS person_organizations (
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

CREATE TABLE IF NOT EXISTS event_people (
    event_id INTEGER NOT NULL REFERENCES events(id),
    person_id INTEGER NOT NULL REFERENCES people(id),
    role TEXT,
    participation_status TEXT,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (event_id, person_id)
);

CREATE TABLE IF NOT EXISTS event_organizations (
    event_id INTEGER NOT NULL REFERENCES events(id),
    organization_id INTEGER NOT NULL REFERENCES organizations(id),
    role TEXT,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (event_id, organization_id)
);

CREATE TABLE IF NOT EXISTS event_locations (
    event_id INTEGER NOT NULL REFERENCES events(id),
    location_id INTEGER NOT NULL REFERENCES locations(id),
    role TEXT,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (event_id, location_id)
);

CREATE TABLE IF NOT EXISTS objects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    external_id TEXT UNIQUE,
    object_name TEXT NOT NULL,
    object_type TEXT,
    location_id INTEGER REFERENCES locations(id),
    description TEXT,
    status TEXT NOT NULL DEFAULT 'active',
    is_active INTEGER NOT NULL DEFAULT 1,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS person_objects (
    person_id INTEGER NOT NULL REFERENCES people(id),
    object_id INTEGER NOT NULL REFERENCES objects(id),
    role TEXT,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (person_id, object_id)
);

-- Clear data so the script can be rerun safely.
DELETE FROM person_objects;
DELETE FROM objects;
DELETE FROM event_people;
DELETE FROM event_organizations;
DELETE FROM event_locations;
DELETE FROM person_organizations;
DELETE FROM events;
DELETE FROM locations;
DELETE FROM organizations;
DELETE FROM people;

-- Seed core records.
INSERT INTO organizations (id, external_id, organization_name, organization_type, abbreviation, description, status, is_active) VALUES
    (1, 'org-001', 'Northwind Labs', 'company', 'NWL', 'Research and innovation lab', 'active', 1),
    (2, 'org-002', 'City Civic Center', 'agency', 'CCC', 'Municipal event venue operator', 'active', 1);

INSERT INTO people (id, external_id, full_name, preferred_name, person_type, title, description, email, phone, status, is_active) VALUES
    (1, 'per-001', 'Alicia Chen', 'Alicia', 'individual', 'Analyst', 'Works across event planning and reporting', 'alicia@example.com', '555-0101', 'active', 1),
    (2, 'per-002', 'Marcus Reed', 'Marcus', 'individual', 'Engineer', 'Supports technical operations for events', 'marcus@example.com', '555-0102', 'active', 1),
    (3, 'per-003', 'Nadia Ortiz', 'Nadia', 'individual', 'Coordinator', 'Coordinates venue and attendee logistics', 'nadia@example.com', '555-0103', 'active', 1),
    (4, 'per-004', 'Samuel Brooks', 'Sam', 'individual', 'Security Lead', 'Oversees site readiness and access', 'sam@example.com', '555-0104', 'active', 1);

INSERT INTO locations (id, external_id, location_name, location_type, description, address_line_1, city, state_province, postal_code, country_code, status, is_active) VALUES
    (1, 'loc-001', 'Harbor Conference Room', 'conference_room', 'Main meeting space for the innovation event', '12 Dock Street', 'Seattle', 'WA', '98101', 'US', 'active', 1),
    (2, 'loc-002', 'Civic Hall Atrium', 'atrium', 'Large public space used for civic gatherings', '200 Main Street', 'Portland', 'OR', '97204', 'US', 'active', 1);

INSERT INTO events (id, external_id, event_name, event_type, description, event_start_at, event_end_at, location_id, organizer_organization_id, status, is_active) VALUES
    (1, 'evt-001', 'Innovation Sprint', 'meeting', 'A cross-team planning session', '2026-07-10 09:00:00', '2026-07-10 12:00:00', 1, 1, 'planned', 1),
    (2, 'evt-002', 'Community Safety Forum', 'forum', 'A public engagement event for local partners', '2026-07-15 13:00:00', '2026-07-15 16:00:00', 2, 2, 'planned', 1);

INSERT INTO objects (id, external_id, object_name, object_type, location_id, description, status, is_active) VALUES
    (1, 'obj-001', 'Projector A', 'equipment', 1, 'Portable projector used in meeting rooms', 'active', 1),
    (2, 'obj-002', 'Registration Kiosk', 'equipment', 2, 'Self-service kiosk used during public events', 'active', 1),
    (3, 'obj-003', 'Badge Printer', 'equipment', 2, 'Printer used for attendee badge issuance', 'active', 1);

-- Link people to organizations.
INSERT INTO person_organizations (person_id, organization_id, role, started_at, is_primary, created_at, updated_at) VALUES
    (1, 1, 'analyst', '2026-01-01', 1, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
    (2, 1, 'engineer', '2026-01-15', 1, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
    (3, 2, 'coordinator', '2026-02-01', 1, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
    (4, 2, 'security lead', '2026-02-01', 1, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP);

-- Link people to events.
INSERT INTO event_people (event_id, person_id, role, participation_status, created_at, updated_at) VALUES
    (1, 1, 'attendee', 'confirmed', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
    (1, 2, 'speaker', 'confirmed', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
    (2, 3, 'organizer', 'confirmed', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
    (2, 4, 'security', 'confirmed', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP);

-- Link events to locations and organizations.
INSERT INTO event_locations (event_id, location_id, role, created_at, updated_at) VALUES
    (1, 1, 'primary', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
    (2, 2, 'primary', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP);

INSERT INTO event_organizations (event_id, organization_id, role, created_at, updated_at) VALUES
    (1, 1, 'host', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
    (2, 2, 'host', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP);

-- Link people to objects in specific locations.
INSERT INTO person_objects (person_id, object_id, role, created_at, updated_at) VALUES
    (1, 1, 'operator', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
    (3, 2, 'operator', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
    (4, 3, 'maintainer', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP);

SELECT 'Seed data loaded successfully.' AS status;
