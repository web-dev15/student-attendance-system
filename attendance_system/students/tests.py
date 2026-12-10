from django.contrib.auth.models import User
from django.test import TestCase
from .models import Attendance, Student

class AttendanceTests(TestCase):
    def setUp(self):
        User.objects.create_superuser("admin", "a@x.com", "pass12345")
        self.client.login(username="admin", password="pass12345")
        self.data = {"name": "Asha", "roll_number": "CS01", "department": "CSE", "year": 3, "email": "asha@x.com"}
        self.client.post("/students/add/", self.data)
        self.s = Student.objects.get()

    def mark(self, date, status):
        self.client.post("/attendance/", {"date": date, f"status_{self.s.id}": status})

    def test_correction_and_percentage(self):
        self.mark("2026-01-05", "A")
        self.mark("2026-01-05", "P")  # correction
        self.mark("2026-01-06", "A")
        self.assertEqual(Attendance.objects.count(), 2)
        row = self.client.get("/reports/").context["students"][0]
        self.assertEqual((row.total, row.present, row.absent, row.percent), (2, 1, 1, 50.0))
        filtered = self.client.get("/reports/?start=2026-01-06").context["students"][0]
        self.assertEqual(filtered.percent, 0)
        self.assertEqual(self.client.get("/?date=2026-01-05").context["present"], 1)

    def test_pages_edit_delete_logout(self):
        for url in ["/", "/students/", "/attendance/", "/reports/", f"/reports/{self.s.id}/"]:
            self.assertEqual(self.client.get(url).status_code, 200)
        self.client.post(f"/students/{self.s.id}/edit/", {**self.data, "name": "Asha R"})
        self.assertEqual(Student.objects.get().name, "Asha R")
        self.client.post(f"/students/{self.s.id}/delete/")
        self.assertEqual(Student.objects.count(), 0)
        self.client.post("/logout/")
        self.assertEqual(self.client.get("/").status_code, 302)
