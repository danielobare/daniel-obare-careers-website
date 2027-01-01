import os

from sqlalchemy import create_engine, text

SEED_JOBS = [
    {
        "title": "Cloud Engineer",
        "location": "Nairobi, Kenya",
        "salary": "180000",
        "currency": "KES",
        "responsibilities": "Build and run cloud services, container deployments, and monitoring dashboards.",
        "requirements": "Python, Docker, and experience deploying web apps.",
    },
    {
        "title": "Backend Developer",
        "location": "Remote",
        "salary": "160000",
        "currency": "KES",
        "responsibilities": "Design APIs, keep job and application data consistent, and ship reliable Flask services.",
        "requirements": "Python, SQL, and comfort with relational databases.",
    },
    {
        "title": "Frontend Developer",
        "location": "Nairobi, Kenya",
        "salary": "150000",
        "currency": "KES",
        "responsibilities": "Build responsive pages for job listings, applications, and company stories.",
        "requirements": "HTML, CSS, JavaScript, and a component library such as Bootstrap.",
    },
    {
        "title": "Data Analyst",
        "location": "Geneva, Switzerland",
        "salary": "4500",
        "currency": "CHF",
        "responsibilities": "Turn hiring and product data into clear reports the team can act on.",
        "requirements": "SQL, spreadsheets, and a habit of explaining numbers in plain language.",
    },
]


def database_url():
    return os.environ.get("DB_CONNECTION_STRING") or os.environ.get("DATABASE_URL")


def create_db_engine():
    url = database_url()
    if url:
        connect_args = {}
        if url.startswith("mysql"):
            cert = os.path.join(os.path.dirname(__file__), "certs", "DigiCertGlobalRootCA.crt.pem")
            if os.path.exists(cert):
                connect_args["ssl"] = {"ssl_ca": cert}
        return create_engine(url, connect_args=connect_args)

    db_path = os.environ.get(
        "SQLITE_PATH",
        os.path.join(os.path.dirname(__file__), "careers.db"),
    )
    return create_engine(f"sqlite:///{db_path}")


def init_db(db_engine):
    jobs_sql = """
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY,
            title VARCHAR(255) NOT NULL,
            location VARCHAR(255),
            salary VARCHAR(100),
            currency VARCHAR(16),
            responsibilities TEXT,
            requirements TEXT
        )
    """
    applications_sql = """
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
        )
    """
    with db_engine.begin() as conn:
        conn.execute(text(jobs_sql))
        conn.execute(text(applications_sql))
        count = conn.execute(text("SELECT COUNT(*) FROM jobs")).scalar()
        if count:
            return
        conn.execute(
            text(
                """
                INSERT INTO jobs (title, location, salary, currency, responsibilities, requirements)
                VALUES (:title, :location, :salary, :currency, :responsibilities, :requirements)
                """
            ),
            SEED_JOBS,
        )


engine = create_db_engine()
init_db(engine)
