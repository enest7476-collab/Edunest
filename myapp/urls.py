
from django.contrib import admin
from django.urls import path

from myapp import views


urlpatterns = [
    path('admin_home_get/', views.admin_home_get),
    path('login_get/', views.login_get),
    path('login_post/', views.login_post),
    path('forgotpassword_get/', views.forgotpassword_get),
    path('forgotpassword_post/', views.forgotpassword_post),
    path('log_out/', views.log_out),
    path('changepassword_get/', views.changepassword_get),
    path('changepassword_post/', views.changepassword_post),
    path('view_student/', views.view_student),
    path('view_uploads_get/', views.view_uploads_get),
    path('viewdoubts_get/',views.viewdoubts_get),
    path('send_reply_post /',views.send_reply_post),
    path('send_reply/<id>',views.send_reply),
    path('approve_studentuploads/<id>',views.approve_studentuploads),
    path('view_approved_studentuploads/',views.view_approved_studentuploads),
    path('reject_studentuploads/<id>',views.reject_studentuploads),


#student
    path('studenthomme/', views.studenthomme),
    path('ask_doubts_get/<id>', views.ask_doubts_get),
    path('ask_doubts_post/',views.ask_doubts_post),
    path('st_changepassword_get/', views.st_changepassword_get),
    path('st_changepassword_post/', views.st_changepassword_post),
    path('edit_profile_get/',views.edit_profile_get),
    path('edit_profile_post/',views.edit_profile_post),
    path('send_reply_get/<id>',views.send_reply_get),
    path('student_send_reply_post/',views.student_send_reply_post),
    path('student_signup_get/',views.student_signup_get),
    path('student_signup_post/',views.student_signup_post),
    path('upload_pdf_get/',views.upload_pdf_get),
    path('upload_pdf_post/',views.upload_pdf_post),
    path('student_view_uploads_get/',views.student_view_uploads_get),
    path('view_doubts_and_send_reply/',views.view_doubts_and_send_reply),
    path('view_pdf_and_downloads_get/',views.view_pdf_and_downloads_get),
    path('view_profile_get/',views.view_profile_get),
    path('view_reply_get/<id>',views.view_reply_get),
    path('student_deletepdf/<id>',views.student_deletepdf),



]