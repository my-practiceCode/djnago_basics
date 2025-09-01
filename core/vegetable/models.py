from django.db import models
from django.contrib.auth import get_user_model
# Create your models here.
User = get_user_model()

class Receipe(models.Model):

    user = models.ForeignKey(User,on_delete=models.SET_NULL,null=True,blank=True)
    slug = models.SlugField(unique=True)
    receipeName = models.CharField(max_length=100)
    receipeDescription = models.TextField()
    receipeImage = models.ImageField(upload_to="receipeImages")
    receipe_view_count = models.IntegerField(default=1)

    is_deleted = models.BooleanField(default=False)

    # def save(self, **args, **kwargs):
    #     self.slug = generate_slug(self.receipeName)
    #     super(Receipe,self).save(**args,**kwargs)

    
class Department(models.Model):
    department = models.CharField(max_length=100)

    def __str__(self)->str:
        return self.department
    
    class Meta:
        ordering = ['department']

class StudentId(models.Model):
    Student_id = models.CharField(max_length=100)

    def __str__(self):
        return self.Student_id
    

class student(models.Model):

    department = models.ForeignKey(Department,related_name='depart',on_delete=models.CASCADE)
    student_id = models.OneToOneField(StudentId,related_name='studentid',on_delete=models.CASCADE)
    student_name = models.CharField(max_length=100)
    student_email = models.EmailField(unique=True)
    student_age = models.IntegerField(default=18)
    student_address = models.TextField()


    def __str__(self):
        return self.student_name
    
    class Meta:
        ordering = ['student_name']
        verbose_name = "student"
    

class Subject(models.Model):
    subject_name = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.subject_name}'


class SubjectMarks(models.Model):
    Student = models.ForeignKey(student,related_name='student_marks',on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject,on_delete=models.CASCADE)
    marks = models.IntegerField()

    def __str__(self):
        return f'{self.Student.student_name} {self.Student.student_email} {self.subject.subject_name}'

    class Meta:
        ordering = ['marks']
        unique_together = ('Student','subject')


class ReportCard(models.Model):
    Student = models.ForeignKey(student,related_name='report_card',on_delete=models.CASCADE)
    student_rank = models.IntegerField()
    date_of_report_card = models.DateField(auto_now_add=True)


    class Meta:
        ordering = ['student_rank']
        unique_together = ('student_rank', 'date_of_report_card')