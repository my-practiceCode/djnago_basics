from faker import Faker
from vegetable.models import *
import random

fake = Faker()


def Marks()-> None:
    try:
        studnet_obj = student.objects.all()
        for s in studnet_obj:
            subjects = Subject.objects.all()
            for subj in subjects:
                SubjectMarks.objects.create(
                    Student = s,
                    subject = subj,
                    marks = random.randint(40,100)
                )
    except Exception as e:
        print(e)

def seed_db(n=10) -> None:
    departments = Department.objects.all()
    
    try:
        for _ in range(n):
            student_id_str = f'STU-0{random.randint(10, 100)}'
            department = random.choice(departments)
            student_name = fake.name()
            student_email = fake.email()
            student_age = random.randint(20, 30)
            student_address = fake.address()

            # Create StudentId object
            s_id_obj = StudentId.objects.create(Student_id=student_id_str)  # Match field name in your model

            # Create Student object
            student.objects.create(  # Use the actual class name of your student model
                student_id=s_id_obj,
                department=department,
                student_name=student_name,
                student_email=student_email,
                student_age=student_age,
                student_address=student_address
            )
    except Exception as e:
        print(e)


from django.db.models import Sum

def generate():
    try:
        ranks = student.objects.annotate(marks=Sum('student_marks__marks')).order_by('-marks','student_age')
        i = 1
        for rank in ranks:
            ReportCard.objects.create(
                Student=rank,
                student_rank=i
            )
            i += 1 

    except Exception as e:
        print(e)