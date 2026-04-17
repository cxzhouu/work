from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from app.models import Application, Job, Student


def _student_profile_text(student: Student) -> str:
    return " ".join(
        [
            student.major or "",
            student.skills or "",
            student.target_city or "",
            str(student.expected_salary or ""),
        ]
    ).strip()


def _job_profile_text(job: Job) -> str:
    return " ".join(
        [
            job.title or "",
            job.description or "",
            job.skills_required or "",
            job.city or "",
        ]
    ).strip()


def recommend_jobs_for_student(student: Student, top_n: int = 10) -> list[dict]:
    jobs = Job.query.filter_by(is_active=True).all()
    if not jobs:
        return []

    applied_ids = {
        row.job_id
        for row in Application.query.filter_by(student_id=student.id).with_entities(Application.job_id).all()
    }

    candidate_jobs = [j for j in jobs if j.id not in applied_ids]
    if not candidate_jobs:
        return []

    corpus = [_student_profile_text(student)] + [_job_profile_text(j) for j in candidate_jobs]
    vectorizer = TfidfVectorizer(max_features=4000)
    matrix = vectorizer.fit_transform(corpus)

    scores = cosine_similarity(matrix[0:1], matrix[1:]).flatten()

    ranked = sorted(zip(candidate_jobs, scores), key=lambda x: x[1], reverse=True)[:top_n]

    results = []
    for job, score in ranked:
        reason = "技能与岗位描述匹配" if score >= 0.12 else "基础条件匹配"
        results.append(
            {
                "job_id": job.id,
                "title": job.title,
                "city": job.city,
                "score": round(float(score), 4),
                "reason": reason,
            }
        )
    return results
