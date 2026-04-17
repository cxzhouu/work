import unittest

from app import create_app, db
from app.models import Company, Job, Student
from app.services.recommender import recommend_jobs_for_student


class RecommenderTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app(
            {
                "TESTING": True,
                "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
            }
        )
        self.ctx = self.app.app_context()
        self.ctx.push()
        db.create_all()

        company = Company(name="测试科技", industry="互联网", city="北京")
        db.session.add(company)
        db.session.flush()

        student = Student(name="张三", major="计算机科学", skills="Python Flask SQL", target_city="北京")
        db.session.add(student)
        db.session.flush()

        job = Job(
            title="Python开发工程师",
            description="负责Flask后端开发",
            city="北京",
            min_salary=12000,
            max_salary=18000,
            skills_required="Python Flask MySQL",
            company_id=company.id,
        )
        db.session.add(job)
        db.session.commit()
        self.student = student

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.ctx.pop()

    def test_recommend_jobs(self):
        results = recommend_jobs_for_student(self.student, top_n=5)
        self.assertTrue(len(results) >= 1)
        self.assertEqual(results[0]["title"], "Python开发工程师")


if __name__ == "__main__":
    unittest.main()
