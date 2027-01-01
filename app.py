from flask import Flask, jsonify, render_template, request
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from database import engine

app = Flask(__name__)


def rows_to_dicts(rows):
    return [dict(row._mapping) for row in rows]


def load_jobs_from_db():
    with engine.connect() as conn:
        result = conn.execute(text("SELECT * FROM jobs ORDER BY id"))
        return rows_to_dicts(result.all())


def load_job(job_id):
    with engine.connect() as conn:
        result = conn.execute(text("SELECT * FROM jobs WHERE id = :job_id"), {"job_id": job_id})
        row = result.first()
        return dict(row._mapping) if row else None


@app.route("/")
def home():
    jobs = load_jobs_from_db()
    return render_template("home.html", jobs=jobs, company_name="danielobare")


@app.route("/api/jobs")
def list_jobs():
    return jsonify(load_jobs_from_db())


@app.route("/apply/<int:job_id>", methods=["GET", "POST"])
def apply_to_job(job_id):
    job = load_job(job_id)
    if job is None:
        return render_template("apply.html", job_id=job_id, job_title="Unknown role", error="That role is not open."), 404

    if request.method == "POST":
        name = (request.form.get("name") or "").strip()
        email = (request.form.get("email") or "").strip()
        if not name or not email:
            return render_template(
                "apply.html",
                job_id=job_id,
                job_title=job["title"],
                error="Name and email are required.",
            ), 400

        resume_file = request.files.get("resume")
        resume_data = resume_file.read() if resume_file else None

        try:
            with engine.begin() as conn:
                conn.execute(
                    text(
                        """
                        INSERT INTO applications (
                            job_id, name, email, phone, address, linkedin_profile,
                            portfolio_link, cover_letter, resume
                        )
                        VALUES (
                            :job_id, :name, :email, :phone, :address, :linkedin_profile,
                            :portfolio_link, :cover_letter, :resume
                        )
                        """
                    ),
                    {
                        "job_id": job_id,
                        "name": name,
                        "email": email,
                        "phone": request.form.get("phone"),
                        "address": request.form.get("address"),
                        "linkedin_profile": request.form.get("linkedin"),
                        "portfolio_link": request.form.get("portfolio"),
                        "cover_letter": request.form.get("cover_letter"),
                        "resume": resume_data,
                    },
                )
        except SQLAlchemyError:
            return render_template(
                "apply.html",
                job_id=job_id,
                job_title=job["title"],
                error="The application could not be saved. Please try again.",
            ), 500

        return render_template("thank_you.html", name=name, job_title=job["title"])

    return render_template("apply.html", job_id=job_id, job_title=job["title"])


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
