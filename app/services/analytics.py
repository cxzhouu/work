from sqlalchemy import func

from app import db
from app.models import Job


def get_dashboard_stats() -> dict:
    total_jobs = db.session.query(func.count(Job.id)).scalar() or 0
    active_jobs = db.session.query(func.count(Job.id)).filter(Job.is_active.is_(True)).scalar() or 0

    industry_rows = (
        db.session.query(func.coalesce(Job.title, "Unknown"), func.count(Job.id))
        .group_by(Job.title)
        .limit(8)
        .all()
    )

    city_rows = db.session.query(Job.city, func.count(Job.id)).group_by(Job.city).all()

    return {
        "total_jobs": total_jobs,
        "active_jobs": active_jobs,
        "top_job_titles": [{"name": n, "value": c} for n, c in industry_rows],
        "city_distribution": [{"name": c, "value": n} for c, n in city_rows],
    }
