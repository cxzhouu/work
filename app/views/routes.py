from flask import Blueprint, jsonify, request

from app import db
from app.models import Application, Company, Job, Student
from app.services.analytics import get_dashboard_stats
from app.services.recommender import recommend_jobs_for_student
from app.utils.cleaning import normalize_salary, normalize_text


api_bp = Blueprint("api", __name__)


@api_bp.post("/students")
def create_student():
    payload = request.get_json(force=True)
    student = Student(
        name=payload["name"],
        major=payload["major"],
        skills=normalize_text(payload.get("skills")),
        target_city=payload.get("target_city"),
        expected_salary=payload.get("expected_salary"),
    )
    db.session.add(student)
    db.session.commit()
    return jsonify({"id": student.id}), 201


@api_bp.post("/companies")
def create_company():
    payload = request.get_json(force=True)
    company = Company(
        name=payload["name"],
        industry=payload.get("industry"),
        city=payload.get("city"),
    )
    db.session.add(company)
    db.session.commit()
    return jsonify({"id": company.id}), 201


@api_bp.post("/jobs")
def create_job():
    payload = request.get_json(force=True)
    min_salary, max_salary = normalize_salary(payload.get("salary"))

    job = Job(
        title=payload["title"],
        description=normalize_text(payload["description"]),
        city=payload["city"],
        min_salary=min_salary,
        max_salary=max_salary,
        education=payload.get("education"),
        skills_required=normalize_text(payload.get("skills_required")),
        company_id=payload["company_id"],
    )
    db.session.add(job)
    db.session.commit()
    return jsonify({"id": job.id}), 201


@api_bp.get("/jobs")
def list_jobs():
    city = request.args.get("city")
    keyword = request.args.get("keyword")

    query = Job.query.filter_by(is_active=True)
    if city:
        query = query.filter(Job.city == city)
    if keyword:
        query = query.filter(Job.title.contains(keyword))

    jobs = query.order_by(Job.created_at.desc()).limit(100).all()
    return jsonify(
        [
            {
                "id": j.id,
                "title": j.title,
                "city": j.city,
                "salary": [j.min_salary, j.max_salary],
                "company_id": j.company_id,
            }
            for j in jobs
        ]
    )


@api_bp.post("/applications")
def apply_job():
    payload = request.get_json(force=True)
    record = Application(
        student_id=payload["student_id"],
        job_id=payload["job_id"],
        status="submitted",
    )
    db.session.add(record)
    db.session.commit()
    return jsonify({"id": record.id}), 201


@api_bp.get("/recommendations/<int:student_id>")
def recommendations(student_id: int):
    top_n = int(request.args.get("top_n", 10))
    student = Student.query.get_or_404(student_id)
    data = recommend_jobs_for_student(student, top_n=top_n)
    return jsonify(data)


@api_bp.get("/dashboard")
def dashboard():
    return jsonify(get_dashboard_stats())
