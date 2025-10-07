"""
URL configuration for AdmissionEnquiryRobot project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView

from AdmissionEnquiryRobotApp.views import *

urlpatterns = [
    # ///////////////////////////////////// Admin URL /////////////////////////////////////
    path('',IndexPage.as_view(), name='IndexPage'),
    path('LoginPage/',LoginPage.as_view(), name='LoginPage'),
    path('HomePage/',HomePage.as_view(), name='HomePage'),
    path('AddManageAbout/', AddManageAbout.as_view(), name='AddManageAbout'),
    path('EditAbout/<int:id>/', EditAbout.as_view(), name='EditAbout'),
    path('DeleteAbout/<int:id>/', DeleteAbout.as_view(), name='DeleteAbout'),
    path('AddManageCourse/', AddManageCourse.as_view(), name='AddManageCourse'),
    path('EditCourse/<int:id>/', EditCourse.as_view(), name='EditCourse'),
    path('DeleteCourse/<int:id>/', DeleteCourse.as_view(), name='DeleteCourse'),
    path('AddManageDepartment/', AddManageDepartment.as_view(), name='AddManageDepartment'),
    path('DeleteDepartment/<int:id>/', DeleteDepartment.as_view(), name='DeleteDepartment'),
    path('AddManageHostel/', AddManageHostel.as_view(), name='AddManageHostel'),
    path('EditHostel/<int:id>/', EditHostel.as_view(), name='EditHostel'),
    path('DeleteHostel/<int:id>/', DeleteHostel.as_view(), name='DeleteHostel'),
    path('AddManageLab/', AddManageLab.as_view(), name='AddManageLab'),
    path('EditLab/<int:id>/', EditLab.as_view(), name='EditLab'),
    path('DeleteLab/<int:id>/', DeleteLab.as_view(), name='DeleteLab'),
    path('AddManageLibraryBook/', AddManageLibraryBook.as_view(), name='AddManageLibraryBook'),
    path('EditLibraryBook/<int:id>/', EditLibraryBook.as_view(), name='EditLibraryBook'),
    path('DeleteLibraryBook/<int:id>/', DeleteLibraryBook.as_view(), name='DeleteLibraryBook'),
    path('AddManageMembers/', AddManageMembers.as_view(), name='AddManageMembers'),
    path('EditMembers/<int:id>/', EditMembers.as_view(), name='EditMembers'),
    path('DeleteMembers/<int:id>/', DeleteMembers.as_view(), name='DeleteMembers'),
    path('AddManageNotification/', AddManageNotification.as_view(), name='AddManageNotification'),
    path('EditNotification/<int:id>/', EditNotification.as_view(), name='EditNotification'),
    path('DeleteNotification/<int:id>/', DeleteNotification.as_view(), name='DeleteNotification'),
    path('AddManageNSS/', AddManageNSS.as_view(), name='AddManageNSS'),
    path('EditNSS/<int:id>/', EditNSS.as_view(), name='EditNSS'),
    path('DeleteNSS/<int:id>/', DeleteNSS.as_view(), name='DeleteNSS'),
    path('AddManagePlacement/', AddManagePlacement.as_view(), name='AddManagePlacement'),
    path('EditPlacement/<int:id>/', EditPlacement.as_view(), name='EditPlacement'),
    path('DeletePlacement/<int:id>/', DeletePlacement.as_view(), name='DeletePlacement'),
    path('AddManageSyllabus/', AddManageSyllabus.as_view(), name='AddManageSyllabus'),
    path('EditSyllabus/<int:id>/', EditSyllabus.as_view(), name='EditSyllabus'),
    path('DeleteSyllabus/<int:id>/', DeleteSyllabus.as_view(), name='DeleteSyllabus'),
    path('ManageUser/', ManageUser.as_view(), name='ManageUser'),
    path('ManageCandidateEnquiry/', ManageCandidateEnquiry.as_view(), name='ManageCandidateEnquiry'),
    path('EditCandidateEnquiry/<int:id>/', EditCandidateEnquiry.as_view(), name='EditCandidateEnquiry'),
    path('DeleteCandidateEnquiry/<int:id>/', DeleteCandidateEnquiry.as_view(), name='DeleteCandidateEnquiry'),
    path('chatbot/', ChatbotView.as_view(), name='chatbot'),

    #///////////////////////////////////// USER API /////////////////////////////////////

    path('UserRegApi/', UserRegApi.as_view(), name='UserRegApi'),
    path('UserLoginApi/', UserLoginApi.as_view(), name='UserLoginApi'),
    path('ViewCourseApi/', ViewCourseApi.as_view(), name='ViewCourseApi'),
    path('ChatbotApi/', ChatbotApi.as_view(), name='ChatbotApi'),
    path('GeminiChatbotApi/', GeminiChatbotApi.as_view(), name='GeminiChatbotApi'),

]
