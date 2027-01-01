CREATE TABLE IF NOT EXISTS jobs (
    id INTEGER PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    location VARCHAR(255),
    salary VARCHAR(100),
    currency VARCHAR(16),
    responsibilities TEXT,
    requirements TEXT
);

CREATE TABLE IF NOT EXISTS applications (
    id INTEGER PRIMARY KEY,
    job_id INTEGER NOT NULL,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) NOT NULL,
    phone VARCHAR(64),
    address TEXT,
    linkedin_profile TEXT,
    portfolio_link TEXT,
    cover_letter TEXT,
    resume BLOB
);
