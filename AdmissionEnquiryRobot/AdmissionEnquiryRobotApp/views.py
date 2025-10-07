import os
from django.http import JsonResponse
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.views import View
from django.conf import settings

from AdmissionEnquiryRobotApp.serializer import *
from AdmissionEnquiryRobotApp.forms import *
from AdmissionEnquiryRobotApp.models import *

import google.generativeai as genai

# Create your views here.


# ///////////////////////////////////////////// Admin Views /////////////////////////////////////////////

class IndexPage(View):
    def get(self, request):
        return render(request, 'IndexPage.html')

class LoginPage(View):
    def get(self, request):
        return render(request, 'LoginPage.html')
    def post(self, request):
        print("------------------", request.POST)
        Username = request.POST.get('Username')
        Password = request.POST.get('Password')
        login_obj = LoginTable.objects.filter(Username=Username, Password=Password)
        if login_obj.exists() and login_obj.first().UserType == 'Admin':
            return redirect('HomePage')
        else:
            return render(request, 'LoginPage.html', {'msg': 'Invalid Username or Password'})
class HomePage(View):
    def get(self, request):
        return render(request, 'HomePage.html')


class AddManageAbout(View):
    def get(self, request):
        obj = AboutTable.objects.all()
        return render(request, 'AddManageAbout.html', {'data': obj})
    def post(self, request):
        print("------------------", request.POST)
        form = AboutForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('AddManageAbout')
        else:
            return HttpResponse('''<script>alert("Form not valid"); window.location.href = "/AddManageAbout";</script>''')

class DeleteAbout(View):
    def get(self, request, id):
        obj = AboutTable.objects.get(id=id)
        obj.delete()
        return redirect('AddManageAbout')
    
class EditAbout(View):
    def get(self, request, id):
        obj = AboutTable.objects.get(id=id)
        return render(request, 'EditAbout.html', {'data': obj})
    def post(self, request, id):
        print("------------------", request.POST)
        obj = AboutTable.objects.get(id=id)
        form = AboutForm(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            form.save()
            return redirect('AddManageAbout')
        else:
            return HttpResponse('''<script>alert("Form not valid"); window.location.href = "/AddManageAbout";</script>''')

class AddManageCourse(View):
    def get(self, request):
        obj = CourseTable.objects.all()
        dept_obj = DepartmentTable.objects.all()
        return render(request, 'AddManageCourse.html', {'data': obj, 'departments': dept_obj})
    def post(self, request):
        form = CourseForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('AddManageCourse')
        else:
            obj = CourseTable.objects.all()
            return render(request, 'AddManageCourse.html', {'data': obj, 'form': form})

class  AddManageDepartment(View):
    def get(self, request):
        obj = DepartmentTable.objects.all()
        return render(request, 'AddManageDepartment.html', {'data': obj})
    def post(self, request):
        form = DepartmentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('AddManageDepartment')
        else:
            obj = DepartmentTable.objects.all()
            return render(request, 'AddManageDepartment.html', {'data': obj, 'form': form})

class AddManageHostel(View):
    def get(self, request):
        obj = HostelTable.objects.all()
        return render(request, 'AddManageHostel.html', {'data': obj})
    def post(self, request):
        form = HostelForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('AddManageHostel')
        else:
            obj = HostelTable.objects.all()
            return render(request, 'AddManageHostel.html', {'data': obj, 'form': form})

class AddManageLab(View):
    def get(self, request):
        obj = LabTable.objects.all()
        dept = DepartmentTable.objects.all()
        return render(request, 'AddManageLab.html', {'data': obj, 'departments': dept})
    def post(self, request):
        form = LabForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('AddManageLab')
        else:
            obj = LabTable.objects.all()
            return render(request, 'AddManageLab.html', {'data': obj, 'form': form})

class AddManageLibraryBook(View):
    def get(self, request):
        obj = LibraryBookTable.objects.all()
        return render(request, 'AddManageLibraryBook.html', {'data': obj})
    def post(self, request):
        form = LibraryBookForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('AddManageLibraryBook')
        else:
            obj = LibraryBookTable.objects.all()
            return render(request, 'AddManageLibraryBook.html', {'data': obj, 'form': form})

class AddManageMembers(View):
    def get(self, request):
        obj = MembersTable.objects.all()
        dept = DepartmentTable.objects.all()
        print("-------obj-------", obj)
        return render(request, 'AddManageMembers.html', {'val': obj, 'departments': dept})
    def post(self, request):
        form = MembersForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('AddManageMembers')
        else:
            obj = MembersTable.objects.all()
            return render(request, 'AddManageMembers.html', {'val': obj, 'form': form})

class AddManageNotification(View):
    def get(self, request):
        obj = NotificationTable.objects.all()
        return render(request, 'AddManageNotification.html', {'data': obj})
    def post(self, request):
        form = NotificationForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('AddManageNotification')
        else:
            obj = NotificationTable.objects.all()
            return render(request, 'AddManageNotification.html', {'data': obj, 'form': form})

class AddManageNSS(View):
    def get(self, request):
        obj = NSSTable.objects.all()
        return render(request, 'AddManageNSS.html', {'data': obj})
    def post(self, request):
        form = NSSForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('AddManageNSS')
        else:
            obj = NSSTable.objects.all()
            return render(request, 'AddManageNSS.html', {'data': obj, 'form': form})

class AddManagePlacement(View):
    def get(self, request):
        obj = PlacementTable.objects.all()
        return render(request, 'AddManagePlacement.html', {'data': obj})
    def post(self, request):
        form = PlacementForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('AddManagePlacement')
        else:
            obj = PlacementTable.objects.all()
            return render(request, 'AddManagePlacement.html', {'data': obj, 'form': form})

class AddManageSyllabus(View):
    def get(self, request):
        obj = SyllabusTable.objects.all()
        course_obj = CourseTable.objects.all()
        return render(request, 'AddManageSyllabus.html', {'data': obj, 'courses': course_obj})
    def post(self, request):
        form = SyllabusForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('AddManageSyllabus')
        else:
            obj = SyllabusTable.objects.all()
            return render(request, 'AddManageSyllabus.html', {'data': obj, 'form': form})

class ManageUser(View):
    def get(self, request):
        obj = LoginTable.objects.all()
        return render(request, 'ManageUser.html', {'data': obj})

class EditCourse(View):
    def get(self, request, id):
        obj = CourseTable.objects.get(id=id)
        dept_obj = DepartmentTable.objects.all()
        return render(request, 'EditCourse.html', {'data': obj, 'departments': dept_obj})
    def post(self, request, id):
        obj = CourseTable.objects.get(id=id)
        form = CourseForm(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            form.save()
            return redirect('AddManageCourse')
        else:
            return render(request, 'EditCourse.html', {'form': form, 'data': obj})

class DeleteCourse(View):
    def get(self, request, id):
        obj = CourseTable.objects.get(id=id)
        obj.delete()
        return redirect('AddManageCourse')

class DeleteDepartment(View):
    def get(self, request, id):
        obj = DepartmentTable.objects.get(id=id)
        obj.delete()
        return redirect('AddManageDepartment')

class EditHostel(View):
    def get(self, request, id):
        obj = HostelTable.objects.get(id=id)
        return render(request, 'EditHostel.html', {'hostel': obj})
    def post(self, request, id):
        obj = HostelTable.objects.get(id=id)
        form = HostelForm(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            form.save()
            return redirect('AddManageHostel')
        else:
            return render(request, 'EditHostel.html', {'form': form, 'data': obj})

class DeleteHostel(View):
    def get(self, request, id):
        obj = HostelTable.objects.get(id=id)
        obj.delete()
        return redirect('AddManageHostel')

class EditLab(View):
    def get(self, request, id):
        obj = LabTable.objects.get(id=id)
        dept = DepartmentTable.objects.all()
        return render(request, 'EditLab.html', {'lab': obj, 'departments': dept})
    def post(self, request, id):
        obj = LabTable.objects.get(id=id)
        form = LabForm(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            form.save()
            return redirect('AddManageLab')
        else:
            return render(request, 'EditLab.html', {'form': form, 'data': obj})

class DeleteLab(View):
    def get(self, request, id):
        obj = LabTable.objects.get(id=id)
        obj.delete()
        return redirect('AddManageLab')

class EditLibraryBook(View):
    def get(self, request, id):
        obj = LibraryBookTable.objects.get(id=id)
        return render(request, 'EditLibraryBook.html', {'book': obj})
    def post(self, request, id):
        obj = LibraryBookTable.objects.get(id=id)
        form = LibraryBookForm(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            form.save()
            return redirect('AddManageLibraryBook')
        else:
            return render(request, 'EditLibraryBook.html', {'form': form, 'data': obj})

class DeleteLibraryBook(View):
    def get(self, request, id):
        obj = LibraryBookTable.objects.get(id=id)
        obj.delete()
        return redirect('AddManageLibraryBook')

class EditMembers(View):
    def get(self, request, id):
        obj = MembersTable.objects.get(id=id)
        dept = DepartmentTable.objects.all()
        return render(request, 'EditMembers.html', {'member': obj, 'departments': dept})
    def post(self, request, id):
        obj = MembersTable.objects.get(id=id)
        form = MembersForm(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            form.save()
            return redirect('AddManageMembers')
        else:
            return render(request, 'EditMembers.html', {'form': form, 'data': obj})

class DeleteMembers(View):
    def get(self, request, id):
        obj = MembersTable.objects.get(id=id)
        obj.delete()
        return redirect('AddManageMembers')

class EditNotification(View):
    def get(self, request, id):
        obj = NotificationTable.objects.get(id=id)
        form = NotificationForm(instance=obj)
        return render(request, 'EditNotification.html', {'form': form, 'data': obj})
    def post(self, request, id):
        obj = NotificationTable.objects.get(id=id)
        form = NotificationForm(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            form.save()
            return redirect('AddManageNotification')
        else:
            return render(request, 'EditNotification.html', {'form': form, 'data': obj})

class DeleteNotification(View):
    def get(self, request, id):
        obj = NotificationTable.objects.get(id=id)
        obj.delete()
        return redirect('AddManageNotification')

class EditNSS(View):
    def get(self, request, id):
        obj = NSSTable.objects.get(id=id)
        return render(request, 'EditNSS.html', {'program': obj})
    def post(self, request, id):
        obj = NSSTable.objects.get(id=id)
        form = NSSForm(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            form.save()
            return redirect('AddManageNSS')
        else:
            return render(request, 'EditNSS.html', {'form': form, 'data': obj})

class DeleteNSS(View):
    def get(self, request, id):
        obj = NSSTable.objects.get(id=id)
        obj.delete()
        return redirect('AddManageNSS')

class EditPlacement(View):
    def get(self, request, id):
        obj = PlacementTable.objects.get(id=id)
        return render(request, 'EditPlacement.html', {'placement': obj})
    def post(self, request, id):
        obj = PlacementTable.objects.get(id=id)
        form = PlacementForm(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            form.save()
            return redirect('AddManagePlacement')
        else:
            return render(request, 'EditPlacement.html', {'form': form, 'data': obj})

class DeletePlacement(View):
    def get(self, request, id):
        obj = PlacementTable.objects.get(id=id)
        obj.delete()
        return redirect('AddManagePlacement')

class EditSyllabus(View):
    def get(self, request, id):
        obj = SyllabusTable.objects.get(id=id)
        course_obj = CourseTable.objects.all()
        return render(request, 'EditSyllabus.html', {'syllabus': obj, 'courses': course_obj})
    def post(self, request, id):
        obj = SyllabusTable.objects.get(id=id)
        form = SyllabusForm(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            form.save()
            return redirect('AddManageSyllabus')
        else:
            return render(request, 'EditSyllabus.html', {'form': form, 'data': obj})

class DeleteSyllabus(View):
    def get(self, request, id):
        obj = SyllabusTable.objects.get(id=id)
class DeleteSyllabus(View):
    def get(self, request, id):
        obj = SyllabusTable.objects.get(id=id)
        obj.delete()
        return redirect('AddManageSyllabus')

class ManageCandidateEnquiry(View):
    def get(self, request):
        obj = CandidateEnquiryTable.objects.all()
        return render(request, 'ManageCandidateEnquiry.html', {'data': obj})

class EditCandidateEnquiry(View):
    def get(self, request, id):
        obj = CandidateEnquiryTable.objects.get(id=id)
        return render(request, 'EditCandidateEnquiry.html', {'data': obj})
    def post(self, request, id):
        obj = CandidateEnquiryTable.objects.get(id=id)
        form = CandidateEnquiryForm(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            form.save()
            return redirect('AddManageCandidateEnquiry')
        else:
            return render(request, 'EditCandidateEnquiry.html', {'form': form, 'data': obj})

class DeleteCandidateEnquiry(View):
    def get(self, request, id):
        obj = CandidateEnquiryTable.objects.get(id=id)
        obj.delete()
        return redirect('ManageCandidateEnquiry')

class ChatbotView(View):
    def get(self, request):
        return render(request, 'chatbot.html')

    def post(self, request):
        import json
        data = json.loads(request.body)
        question = data.get('question', '')
        answer = self.get_answer(question)
        return JsonResponse({'answer': answer})

    def get_answer(self, question):
        question = question.lower()
        if 'department' in question:
            depts = DepartmentTable.objects.all()
            if depts:
                response = "Available departments:\n"
                for dept in depts:
                    if dept.DepartmentName:
                        response += f"- {dept.DepartmentName} (Created: {dept.created_at})\n"
                return response.strip()
            else:
                return "No departments found."
        elif 'course' in question:
            courses = CourseTable.objects.all()
            if courses:
                response = "Available courses:\n"
                for course in courses:
                    if course.CourseName:
                        dept_name = course.Department.DepartmentName if course.Department else "N/A"
                        response += f"- {course.CourseName} (Code: {course.CourseCode}, Duration: {course.Duration}, Fees: {course.Fees}, Department: {dept_name})\n"
                        if course.Description:
                            response += f"  Description: {course.Description[:100]}...\n"
                return response.strip()
            else:
                return "No courses found."
        elif 'hostel' in question:
            hostels = HostelTable.objects.all()
            if hostels:
                response = "Available hostels:\n"
                for hostel in hostels:
                    if hostel.HostelName:
                        response += f"- {hostel.HostelName} (Type: {hostel.HostelType}, Capacity: {hostel.Capacity})\n"
                        response += f"  Warden: {hostel.WardenName}, Contact: {hostel.ContactNumber}\n"
                        if hostel.Facilities:
                            response += f"  Facilities: {hostel.Facilities}\n"
                return response.strip()
            else:
                return "No hostels found."
        elif 'laboratory' in question:
            print("---------------- Inside lab query ---------------")
            labs = LabTable.objects.all()
            if labs:
                response = "Available labs:\n"
                for lab in labs:
                    if lab.LabName:
                        dept_name = lab.Department.DepartmentName if lab.Department else "N/A"
                        response += f"- {lab.LabName} (Department: {dept_name})\n"
                        response += f"  Lab Assistant: {lab.LabAssistant}, Contact: {lab.ContactNumber}\n"
                        if lab.Features:
                            response += f"  Features: {lab.Features}\n"
                        if lab.SafetyRules:
                            response += f"  Safety Rules: {lab.SafetyRules}\n"
                return response.strip()
            else:
                return "No labs found."
        elif 'library' in question or 'book' in question:
            books = LibraryBookTable.objects.all()
            if books:
                response = "Available library books:\n"
                for book in books[:10]:  # Limit to 10 for readability
                    if book.BookTitle:
                        response += f"- {book.BookTitle} by {book.Author}\n"
                        response += f"  Type: {book.TypeOfBook}\n"
                        if book.Description:
                            response += f"  Description: {book.Description[:100]}...\n"
                if len(books) > 10:
                    response += f"... and {len(books) - 10} more books."
                return response.strip()
            else:
                return "No books found."
        elif 'member' in question or 'staff' in question:
            members = MembersTable.objects.all()
            if members:
                response = "Our members:\n"
                for member in members[:10]:  # Limit to 10 for readability
                    if member.MemberName:
                        dept_name = member.Department.DepartmentName if member.Department else "N/A"
                        response += f"- {member.MemberName} ({member.Role}, Department: {dept_name})\n"
                        response += f"  Email: {member.Email}, Phone: {member.Phone}, Status: {member.Status}\n"
                        if member.SkillsAndExpertise:
                            response += f"  Skills: {member.SkillsAndExpertise[:100]}...\n"
                if len(members) > 10:
                    response += f"... and {len(members) - 10} more members."
                return response.strip()
            else:
                return "No members found."
        elif 'placement' in question or 'job' in question:
            placements = PlacementTable.objects.all()
            if placements:
                response = "Placement opportunities:\n"
                for placement in placements[:10]:  # Limit to 10 for readability
                    if placement.CompanyName:
                        response += f"- {placement.CompanyName}: {placement.JobTitle}\n"
                        response += f"  Mode: {placement.Mode}, Salary: {placement.Salary}, Location: {placement.Location}\n"
                        response += f"  Interview Date: {placement.InterviewDate}, Contact: {placement.ContactPerson} ({placement.Email})\n"
                        if placement.EligibilityCriteria:
                            response += f"  Eligibility: {placement.EligibilityCriteria[:100]}...\n"
                if len(placements) > 10:
                    response += f"... and {len(placements) - 10} more placements."
                return response.strip()
            else:
                return "No placements found."
        elif 'nss' in question or 'event' in question:
            nss = NSSTable.objects.all()
            if nss:
                response = "NSS events:\n"
                for event in nss[:10]:  # Limit to 10 for readability
                    if event.EventName:
                        response += f"- {event.EventName} ({event.EventType})\n"
                        response += f"  Date: {event.EventDate}, Location: {event.EventLocation}\n"
                        response += f"  Incharge: {event.Incharge}, Contact: {event.ContactNumber}\n"
                        response += f"  Volunteers needed: {event.VolunteersCount}\n"
                        if event.EventDescription:
                            response += f"  Description: {event.EventDescription[:100]}...\n"
                if len(nss) > 10:
                    response += f"... and {len(nss) - 10} more events."
                return response.strip()
            else:
                return "No NSS events found."
        elif 'syllabus' in question or 'syllabi' in question:
            syllabi = SyllabusTable.objects.all()
            if syllabi:
                response = "Available syllabi:\n"
                for syllabus in syllabi[:10]:  # Limit to 10 for readability
                    if syllabus.Subject:
                        course_name = syllabus.Course.CourseName if syllabus.Course else "N/A"
                        response += f"- {syllabus.Subject} (Course: {course_name}, Semester: {syllabus.Semester})\n"
                        response += f"  Instructor: {syllabus.Instructor}\n"
                        if syllabus.KeyTopics:
                            response += f"  Key Topics: {syllabus.KeyTopics[:100]}...\n"
                        if syllabus.Description:
                            response += f"  Description: {syllabus.Description[:100]}...\n"
                if len(syllabi) > 10:
                    response += f"... and {len(syllabi) - 10} more syllabi."
                return response.strip()
            else:
                return "No syllabi found."
        elif 'about' in question or 'college' in question:
            about = AboutTable.objects.first()
            if about:
                response = f"College: {about.CollegeName}\n"
                response += f"Description: {about.Description}\n"
                response += f"Email: {about.Email}\n"
                response += f"Phone: {about.Phone}\n"
                response += f"Address: {about.Address}\n"
                return response.strip()
            else:
                return "No information available."
        else:
            return "I'm sorry, I don't understand that question. Try asking about departments, courses, hostels, laboratory, library books, members, placements, NSS events, syllabi, or about the college."



# ///////////////////////////////////////////// User API /////////////////////////////////////////////

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

class ViewCourseApi(APIView):
    def get(self, request):
        courses = CourseTable.objects.all()
        print("Courses------:", courses)
        serializer = CourseTableSerializer(courses, many=True)
        return Response(serializer.data)


class UserRegApi(APIView):
    def post(self, request):
        # Extract data from the request
        data = request.data
        print("Data received:", data)
        # Ensure the 'type' field for LoginModel is set to 'user'
        data['type'] = 'user'
        
        # Initialize both serializers
        serializer = UserModelSerializer(data=data)  # Pass the updated data with 'type' included
        login_serializer = LoginModelSerializer(data=data)
        
        print(request.data)
        
        # Validate both serializers
        if serializer.is_valid() and login_serializer.is_valid():
            # Save the Login model instance first to get the LOGINID
            login_instance = login_serializer.save()
            
            # Save the User model instance with the LOGINID obtained from the login_serializer
            user_instance = serializer.save(LOGINID=login_instance)
            
            # Return the response with the created user data
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        # If any of the serializers are invalid, return an error response
        return Response({
            "errors": serializer.errors if serializer.errors else login_serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class UserLoginApi(APIView):
    def post(self, request):

        response_dict = {}

        # Get data from the request
        username = request.data.get("username")
        password = request.data.get("password")
        print(username)
        print(password)

        # Validate input
        if not username or not password:
            response_dict["message"] = "failed"
            return Response(response_dict, status=status.HTTP_400_BAD_REQUEST)

        # Fetch the user from LoginTable
        t_user = LoginTable.objects.filter(Username=username,Password=password).first()

        if not t_user:
            response_dict["message"] = "failed"
            return Response(response_dict, status=status.HTTP_401_UNAUTHORIZED)

        # # Check password using check_password
        # if not check_password(password, t_user.password):
        #     response_dict["message"] = "failed"
        #     return Response(response_dict, status=status.HTTP_401_UNAUTHORIZED)
        user_obj = CandidateEnquiryTable.objects.filter(LOGINID=t_user).first()
        # Successful login response

        response_dict["message"] = "success"
        response_dict["name"] = user_obj.Name
        response_dict["login_id"] = t_user.id

        return Response(response_dict, status=status.HTTP_200_OK)
    
class ChatbotApi(APIView):
    def post(self, request):
        question = request.data.get('question', '')
        answer = self.get_answer(question)
        print("-------Answer---->", answer)
        return Response({'answer': answer})

    def get_answer(self, question):
        question = question.lower()
        if 'department' in question:
            depts = DepartmentTable.objects.all()
            if depts:
                response = "Available departments:\n"
                for dept in depts:
                    if dept.DepartmentName:
                        response += f"- {dept.DepartmentName} (Created: {dept.created_at})\n"
                return response.strip()
            else:
                return "No departments found."
        elif 'course' in question:
            courses = CourseTable.objects.all()
            if courses:
                response = "Available courses:\n"
                for course in courses:
                    if course.CourseName:
                        dept_name = course.Department.DepartmentName if course.Department else "N/A"
                        response += f"- {course.CourseName} (Code: {course.CourseCode}, Duration: {course.Duration}, Fees: {course.Fees}, Department: {dept_name})\n"
                        if course.Description:
                            response += f"  Description: {course.Description}.\n"
                return response.strip()
            else:
                return "No courses found."
        elif 'hostel' in question:
            hostels = HostelTable.objects.all()
            if hostels:
                response = "Available hostels:\n"
                for hostel in hostels:
                    if hostel.HostelName:
                        response += f"- {hostel.HostelName} (Type: {hostel.HostelType}, Capacity: {hostel.Capacity})\n"
                        response += f"  Warden: {hostel.WardenName}, Contact: {hostel.ContactNumber}\n"
                        if hostel.Facilities:
                            response += f"  Facilities: {hostel.Facilities}\n"
                return response.strip()
            else:
                return "No hostels found."
        elif 'laboratory' in question:
            print("---------------- Inside lab query ---------------")
            labs = LabTable.objects.all()
            if labs:
                response = "Available labs:\n"
                for lab in labs:
                    if lab.LabName:
                        dept_name = lab.Department.DepartmentName if lab.Department else "N/A"
                        response += f"- {lab.LabName} (Department: {dept_name})\n"
                        response += f"  Lab Assistant: {lab.LabAssistant}, Contact: {lab.ContactNumber}\n"
                        if lab.Features:
                            response += f"  Features: {lab.Features}\n"
                        if lab.SafetyRules:
                            response += f"  Safety Rules: {lab.SafetyRules}\n"
                return response.strip()
            else:
                return "No labs found."
        elif 'library' in question or 'book' in question:
            books = LibraryBookTable.objects.all()
            if books:
                response = "Available library books:\n"
                for book in books[:10]:  # Limit to 10 for readability
                    if book.BookTitle:
                        response += f"- {book.BookTitle} by {book.Author}\n"
                        response += f"  Type: {book.TypeOfBook}\n"
                        if book.Description:
                            response += f"  Description: {book.Description[:100]}...\n"
                if len(books) > 10:
                    response += f"... and {len(books) - 10} more books."
                return response.strip()
            else:
                return "No books found."
        elif 'member' in question or 'staff' in question:
            members = MembersTable.objects.all()
            if members:
                response = "Our members:\n"
                for member in members[:10]:  # Limit to 10 for readability
                    if member.MemberName:
                        dept_name = member.Department.DepartmentName if member.Department else "N/A"
                        response += f"- {member.MemberName} ({member.Role}, Department: {dept_name})\n"
                        response += f"  Email: {member.Email}, Phone: {member.Phone}, Status: {member.Status}\n"
                        if member.SkillsAndExpertise:
                            response += f"  Skills: {member.SkillsAndExpertise[:100]}...\n"
                if len(members) > 10:
                    response += f"... and {len(members) - 10} more members."
                return response.strip()
            else:
                return "No members found."
        elif 'placement' in question or 'job' in question:
            placements = PlacementTable.objects.all()
            if placements:
                response = "Placement opportunities:\n"
                for placement in placements[:10]:  # Limit to 10 for readability
                    if placement.CompanyName:
                        response += f"- {placement.CompanyName}: {placement.JobTitle}\n"
                        response += f"  Mode: {placement.Mode}, Salary: {placement.Salary}, Location: {placement.Location}\n"
                        response += f"  Interview Date: {placement.InterviewDate}, Contact: {placement.ContactPerson} ({placement.Email})\n"
                        if placement.EligibilityCriteria:
                            response += f"  Eligibility: {placement.EligibilityCriteria[:100]}...\n"
                if len(placements) > 10:
                    response += f"... and {len(placements) - 10} more placements."
                return response.strip()
            else:
                return "No placements found."
        elif 'nss' in question or 'event' in question:
            nss = NSSTable.objects.all()
            if nss:
                response = "NSS events:\n"
                for event in nss[:10]:  # Limit to 10 for readability
                    if event.EventName:
                        response += f"- {event.EventName} ({event.EventType})\n"
                        response += f"  Date: {event.EventDate}, Location: {event.EventLocation}\n"
                        response += f"  Incharge: {event.Incharge}, Contact: {event.ContactNumber}\n"
                        response += f"  Volunteers needed: {event.VolunteersCount}\n"
                        if event.EventDescription:
                            response += f"  Description: {event.EventDescription[:100]}...\n"
                if len(nss) > 10:
                    response += f"... and {len(nss) - 10} more events."
                return response.strip()
            else:
                return "No NSS events found."
        elif 'syllabus' in question or 'syllabi' in question:
            syllabi = SyllabusTable.objects.all()
            if syllabi:
                response = "Available syllabi:\n"
                for syllabus in syllabi[:10]:  # Limit to 10 for readability
                    if syllabus.Subject:
                        course_name = syllabus.Course.CourseName if syllabus.Course else "N/A"
                        response += f"- {syllabus.Subject} (Course: {course_name}, Semester: {syllabus.Semester})\n"
                        response += f"  Instructor: {syllabus.Instructor}\n"
                        if syllabus.KeyTopics:
                            response += f"  Key Topics: {syllabus.KeyTopics[:100]}...\n"
                        if syllabus.Description:
                            response += f"  Description: {syllabus.Description[:100]}...\n"
                if len(syllabi) > 10:
                    response += f"... and {len(syllabi) - 10} more syllabi."
                return response.strip()
            else:
                return "No syllabi found."
        elif 'about' in question or 'college' in question:
            about = AboutTable.objects.first()
            if about:
                response = f"College: {about.CollegeName}\n"
                response += f"Description: {about.Description}\n"
                response += f"Email: {about.Email}\n"
                response += f"Phone: {about.Phone}\n"
                response += f"Address: {about.Address}\n"
                return response.strip()
            else:
                return "No information available."
        else:
            return "I'm sorry, I don't understand that question. Try asking about departments, courses, hostels, laboratory, library books, members, placements, NSS events, syllabi, or about the college."


genai.configure(api_key="AIzaSyBfA-PALoDy3VxF5rIHJ03Uz0eYLzDcmZM")

class GeminiChatbotApi(APIView):
    def post(self, request):
        model = genai.GenerativeModel('gemini-2.0-flash')
        question = request.data.get('question', '')
        if not question:
            return Response({'error': 'Question is required'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            print("---------------Evaluating answer using Gemini API.-------------------")
            print(f"Prompt sent to Gemini API:- {question}")
            response = model.generate_content([question])
            print(f"Response from Gemini API:- {response.text}")
            return Response({'answer': response.text})
        except Exception as e:
            print(f"Error evaluating answer:- {e}")
            return Response("Error evaluating answer.")
