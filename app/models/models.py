from datetime import datetime
from app import db


class TimestampMixin:
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False,
    )


class Student(db.Model, TimestampMixin):
    __tablename__ = "students"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), nullable=False)
    major = db.Column(db.String(128), nullable=False)
    skills = db.Column(db.Text, nullable=True)
    target_city = db.Column(db.String(64), nullable=True)
    expected_salary = db.Column(db.Integer, nullable=True)

    applications = db.relationship("Application", back_populates="student", lazy=True)


class Company(db.Model, TimestampMixin):
    __tablename__ = "companies"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128), unique=True, nullable=False)
    industry = db.Column(db.String(64), nullable=True)
    city = db.Column(db.String(64), nullable=True)

    jobs = db.relationship("Job", back_populates="company", lazy=True)


class Job(db.Model, TimestampMixin):
    __tablename__ = "jobs"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(128), nullable=False)
    description = db.Column(db.Text, nullable=False)
    city = db.Column(db.String(64), nullable=False)
    min_salary = db.Column(db.Integer, nullable=True)
    max_salary = db.Column(db.Integer, nullable=True)
    education = db.Column(db.String(32), nullable=True)
    skills_required = db.Column(db.Text, nullable=True)
    is_active = db.Column(db.Boolean, default=True, nullable=False)

    company_id = db.Column(db.Integer, db.ForeignKey("companies.id"), nullable=False)
    company = db.relationship("Company", back_populates="jobs", lazy=True)

    applications = db.relationship("Application", back_populates="job", lazy=True)


class Application(db.Model, TimestampMixin):
    __tablename__ = "applications"

    id = db.Column(db.Integer, primary_key=True)
    status = db.Column(db.String(32), default="submitted", nullable=False)

    student_id = db.Column(db.Integer, db.ForeignKey("students.id"), nullable=False)
    job_id = db.Column(db.Integer, db.ForeignKey("jobs.id"), nullable=False)

    student = db.relationship("Student", back_populates="applications", lazy=True)
    job = db.relationship("Job", back_populates="applications", lazy=True)
