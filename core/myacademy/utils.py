from .models import student
from django.core.mail import send_mail , EmailMessage
from django.conf import settings
import  time
def run_function():
    print("Fucntion started : ")
    time.sleep(1)
    print("function executed")

def send_email_to_client():
    subject = "This is from django"
    message = "how to send email in django"
    from_email = settings.EMAIL_HOST_USER
    receipent_list = ['hafizrehmananees786@gmail.com','aneesurrehman075@gmail.com']
    send_mail(subject,message,from_email,receipent_list)



def send_email_with_attachment(subject,message,receipent_list,file_path):
    mail = EmailMessage(subject=subject,body=message,from_email=settings.EMAIL_HOST_USER,to=receipent_list)
    mail.attach_file(file_path)
    mail.send()