import smtplib
from datetime import datetime
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.core.files.storage import FileSystemStorage
from django.shortcuts import render, redirect
from django.contrib.auth.models import User, Group

# Create your views here.
from myapp.models import *


def login_get(request):
    return render(request,'loginindex.html')

def login_post(request):
    username=request.POST['username']
    password=request.POST['password']
    user=authenticate(username=username,password=password)
    if user is not None:
        login(request,user)
        if user.groups.filter(name='college').exists():
            return redirect("/myapp/admin_home_get/")
        elif user.groups.filter(name='student').exists():
            return redirect("/myapp/studenthomme/")
        else:
            messages.warning(request,"User not found!")
            return redirect("/myapp/login_get/")
    else:
        messages.warning(request, "Invalid User Name or Password!")
        return redirect("/myapp/login_get/")

def forgotpassword_get(request):
    return render(request,'forgotpassword.html')



def log_out(request):
    logout(request)
    return redirect("/myapp/login_get/")


def admin_home_get(request):
    return render(request,'college/collegeindex.html')

@login_required(login_url='/myapp/login_get/')
def changepassword_get(request):
    return render(request,'college/changepassword.html')


@login_required(login_url='/myapp/login_get/')
def changepassword_post(request):
    currentpassword=request.POST['currentpassword']
    newpassword=request.POST['newpassword']
    confirmpassword=request.POST['confirmpassword']
    user=request.user
    if user.check_password(currentpassword):
        if newpassword==confirmpassword:
            user.set_password(newpassword)
            user.save()
            messages.success(request,'password changed successfully')
            return redirect("/myapp/login_get/")
        else:
            messages.warning(request,'new password and confirm password')
            return redirect("/myapp/changepassword_get/")
    else:
        messages.warning(request, 'current password doesnt match')
        return redirect("/myapp/changepassword_get/")

@login_required(login_url='/myapp/login_get/')
def view_student(request):
    data=Student.objects.all()
    return render(request,'college/view_student.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def view_uploads_get(request):
    data=Uploads.objects.all()
    return render(request,'college/view_uploads.html',{'data':data})


@login_required(login_url='/myapp/login_get/')
def viewdoubts_get(request):
    data=Doubts.objects.all()
    return render(request,'college/viewdoubts.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def send_reply(request,id):
    data=Doubts.objects.get(id=id)
    return render(request,'college/send reply.html',{'data':data})


@login_required(login_url='/myapp/login_get/')
def send_reply_post(request):
    reply=request.POST['reply']
    id=request.POST['id']
    Doubts.objects.filter(id=id).update(status="replied",reply=reply)
    messages.success(request,' Replied successfully')
    return redirect("/myapp/viewdoubts_get/")

@login_required(login_url='/myapp/login_get/')
def approve_studentuploads(request,id):
    Uploads.objects.filter(id=id).update(status='approved')
    messages.success(request,'Successfully Approved')
    return redirect('/myapp/view_approved_studentuploads/')

@login_required(login_url='/myapp/login_get/')
def view_approved_studentuploads(request):
    data=Uploads.objects.filter(status='approved')
    return render(request,'college/view_approveduploads.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def reject_studentuploads(request,id):
    Uploads.objects.filter(id=id).update(status='rejected')
    messages.success(request,'Rejected')
    return redirect('/myapp/view_uploads_get/')


#Student
@login_required(login_url='/myapp/login_get/')
def studenthomme(request):
    return render(request,'Student/student-index.html')

@login_required(login_url='/myapp/login_get/')
def ask_doubts_get(request,id):
    return render (request,'Student/ask_doubts.html',{'id':id})

def ask_doubts_post(request):
    id=request.POST['id']
    doubt=request.POST['Doubt']

    obj=Doubts()
    obj.doubts=doubt
    obj.date=datetime.now().today()
    obj.status='pending'
    obj.reply='pending'
    obj.UPLOADS_id=id
    obj.save()
    messages.success(request,'Doubt sended successfully')
    return redirect('/myapp/student_view_uploads_get/#a')

@login_required(login_url='/myapp/login_get/')
def st_changepassword_get(request):
    return render(request,'Student/changepassword.html')

def st_changepassword_post(request):
    currentpassword = request.POST['currentpassword']
    newpassword = request.POST['newpassword']
    confirmpassword = request.POST['confirmpassword']
    user = request.user
    if user.check_password(currentpassword):
        if newpassword == confirmpassword:
            user.set_password(newpassword)
            user.save()
            messages.success(request, 'password changed successfully')
            return redirect("/myapp/login_get/")
        else:
            messages.warning(request, 'new password and confirm password')
            return redirect("/myapp/st_changepassword_get/#a")
    else:
        messages.warning(request, 'current password doesnt match')
        return redirect("/myapp/st_changepassword_get/#a")

@login_required(login_url='/myapp/login_get/')
def edit_profile_get(request):
    a=Student.objects.get(USER=request.user)
    return render(request,'Student/edit_profile.html',{'data':a})

def edit_profile_post(request):
        regno = request.POST['reg']
        name = request.POST['name']
        gender = request.POST['gender']
        dob = request.POST['dob']
        email = request.POST['email']
        phonenumber = request.POST['phone']
        course = request.POST['course']
        obj = Student.objects.get(USER=request.user)

        if 'upload' in request.FILES:
            upload = request.FILES['upload']
            fs = FileSystemStorage()
            date = datetime.now().strftime('%Y%m%d%H%M%S') + '.jpg'
            fs.save(date, upload)
            path = fs.url(date)
            obj.photo = path
            obj.save()

        obj.registerationnumber = regno
        obj.name = name
        obj.email = email
        obj.phnum = phonenumber
        obj.Dob = dob
        obj.course = course
        obj.gender = gender
        obj.save()
        messages.success(request,'Profile edited successfully')
        return redirect("/myapp/view_profile_get/#a")

@login_required(login_url='/myapp/login_get/')
def send_reply_get(request,id):
    data=Doubts.objects.get(id=id)
    return render(request,'Student/send_reply.html',{'data':data})

def student_send_reply_post(request):
    id=request.POST['id']
    reply=request.POST['reply']

    obj=Doubts.objects.get(id=id)
    obj.reply=reply
    obj.status='replied'
    obj.save()
    messages.success(request,'Replied successfully')
    return redirect('/myapp/view_doubts_and_send_reply/#a')




def student_signup_get(request):
    return render(request,'Student/student_signup.html')

def student_signup_post(request):
    regno=request.POST['reg']
    name=request.POST['name']
    gender = request.POST['gender']
    dob = request.POST['dob']
    email = request.POST['email']
    phonenumber = request.POST['phone']
    course = request.POST['course']
    upload = request.FILES['upload']
    password = request.POST['password']
    confirm = request.POST['confirm']

    if password!=confirm:
        messages.warning(request,"password does not match")
        return redirect('/myapp/student_signup_get/')

    if User.objects.filter(username=email).exists():
        messages.warning(request,"email does not exists")
        return redirect('/myapp/student_signup_get/')

    user=User.objects.create_user(username=email,password=password)
    user.groups.add(Group.objects.get(name='student'))
    user.save()

    fs=FileSystemStorage()
    date=datetime.now().strftime('%Y%m%d%H%M%S')+'.jpg'
    fs.save(date,upload)
    path=fs.url(date)

    obj=Student()
    obj.registerationnumber=regno
    obj.name=name
    obj.email=email
    obj.photo=path
    obj.phnum=phonenumber
    obj.Dob=dob
    obj.course=course
    obj.gender=gender
    obj.USER=user
    obj.save()
    return redirect("/myapp/login_get/")

@login_required(login_url='/myapp/login_get/')
def upload_pdf_get(request):
    return render(request,'Student/upload_pdf.html')


@login_required(login_url='/myapp/login_get/')
def upload_pdf_post(request):
    file=request.FILES['file']
    ext=file.name.split('.')[-1]
    fs = FileSystemStorage()
    date = datetime.now().strftime('%Y%m%d%H%M%S') + '.'+ext
    fs.save(date, file)
    path = fs.url(date)

    obj=Uploads()
    obj.File=path
    obj.date=datetime.now().today()
    obj.status='pending'
    obj.STUDENT=Student.objects.get(USER=request.user)
    obj.save()
    messages.success(request,"Upload successfully")
    return redirect('/myapp/view_pdf_and_downloads_get/#a')

@login_required(login_url='/myapp/login_get/')
def student_view_uploads_get(request):
    data=Uploads.objects.filter(status='approved')
    return render(request,'Student/view_uploads.html',{'data':data})


@login_required(login_url='/myapp/login_get/')
def view_doubts_and_send_reply(request):
    data=Doubts.objects.filter(UPLOADS__STUDENT__USER=request.user)
    return render(request,'Student/view_doubts_and_send_reply.html',{'data':data})


@login_required(login_url='/myapp/login_get/')
def view_pdf_and_downloads_get(request):
    data=Uploads.objects.filter(STUDENT__USER=request.user)
    return render(request,'Student/view_pdf_and_downloads.html',{'data':data})

def student_deletepdf(request,id):
    Uploads.objects.filter(id=id).delete()
    return redirect('/myapp/view_pdf_and_downloads_get/#a')


@login_required(login_url='/myapp/login_get/')
def view_profile_get(request):
    data=Student.objects.get(USER=request.user)
    return render(request,'Student/view_profile.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def view_reply_get(request,id):
    data=Doubts.objects.filter(UPLOADS_id=id)
    return render(request,'Student/view_reply.html',{'data':data})




def forgotpassword_post(request):


    email=request.POST['email']

    if User.objects.filter(username=email).exists():

        import random
        new_pass = random.randint(00000, 99999)
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login("enest7476@gmail.com", "iagezpuujplujbgu")  # App Password
        to = email
        subject = "Your New Password"
        body = "Hello EduNest user your new password is " + str(new_pass)
        msg = f"Subject: {subject}\n\n{body}"
        server.sendmail("s@gmail.com", to, msg)  # Disconnect from the server
        server.quit()

        user = User.objects.get(username=email)
        user.set_password(str(new_pass))
        user.save()

        return redirect('/myapp/login_get/')
    else:
        messages.warning(request, 'email not  exists')
        return redirect('/myapp/forgotpassword_get/')



