import csv
from .models import CleanStudent

def run_etl():
    with open("students.csv", newline='') as file:
        reader = csv.DictReader(file)

        for row in reader:
            # EXTRACT
            student_id = row.get("id")
            name = row.get("name")
            course = row.get("course")

            # TRANSFORM (CLEANING)
            if not name or name.strip() == "":
                name = "Unknown"

            if not course or course.strip() == "":
                course = "Not Assigned"

            # LOAD (SAVE TO DATABASE)
            CleanStudent.objects.create(
                student_id=student_id,
                name=name,
                course=course
            )