from django.db import models

class Student(models.Model):
    YEARS = [(1, "1st Year"), (2, "2nd Year"), (3, "3rd Year"), (4, "4th Year")]
    name = models.CharField("Student name", max_length=100)
    roll_number = models.CharField(max_length=20, unique=True)
    department = models.CharField(max_length=100)
    year = models.PositiveSmallIntegerField("Year of study", choices=YEARS)
    email = models.EmailField(unique=True)

    class Meta:
        ordering = ["roll_number"]

    def __str__(self):
        return f"{self.roll_number} - {self.name}"

class Attendance(models.Model):
    # One student has many attendance records
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="records")
    date = models.DateField()
    status = models.CharField(max_length=1, choices=[("P", "Present"), ("A", "Absent")])

    class Meta:
        ordering = ["-date"]
        # Only one record per student per date
        constraints = [models.UniqueConstraint(fields=["student", "date"], name="one_per_day")]
