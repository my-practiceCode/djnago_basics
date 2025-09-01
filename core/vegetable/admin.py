from django.contrib import admin
from django.db.models import Sum
from vegetable.models import *

admin.site.register(Receipe)
admin.site.register(Department)
admin.site.register(StudentId)
admin.site.register(student)  # Changed from 'student' to 'Student'
admin.site.register(Subject)

class SubjectMarkAdmin(admin.ModelAdmin):
    list_display = ['Student', 'subject', 'marks']  # Fixed case: 'Student' to 'student'

admin.site.register(SubjectMarks, SubjectMarkAdmin)

class ReportCardAdmin(admin.ModelAdmin):
    list_display = ['Student', 'student_rank', 'date_of_report_card', 'total_marks']
    
    def total_marks(self, obj):
        subject_marks = SubjectMarks.objects.filter(Student=obj.Student)
        marks = subject_marks.aggregate(marks=Sum('marks'))
        return marks['marks']

# Register ReportCard WITH the admin class, not the admin class itself
admin.site.register(ReportCard, ReportCardAdmin)