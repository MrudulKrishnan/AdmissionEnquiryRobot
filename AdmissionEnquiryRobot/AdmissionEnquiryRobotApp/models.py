from django.db import models

# Create your models here.
class LoginTable(models.Model):
    Username = models.CharField(max_length=100, null=True, blank=True)
    Password = models.CharField(max_length=100, null=True, blank=True)
    UserType = models.CharField(max_length=100, null=True, blank=True)

class AboutTable(models.Model):
    CollegeName = models.CharField(max_length=200, null=True, blank=True)
    Image = models.ImageField(upload_to='AboutImage/', null=True, blank=True)
    Description = models.TextField(null=True, blank=True)
    Date = models.DateField(auto_now_add=True, null=True, blank=True)
    Email = models.CharField(max_length=100, null=True, blank=True)
    Phone = models.CharField(max_length=15, null=True, blank=True)
    Address = models.TextField(null=True, blank=True)

class DepartmentTable(models.Model):
    DepartmentName = models.CharField(max_length=200, null=True, blank=True)
    created_at = models.DateField(auto_now_add=True, null=True, blank=True)

class CourseTable(models.Model):
    CourseName = models.CharField(max_length=200, null=True, blank=True)
    CourseCode = models.CharField(max_length=100, null=True, blank=True)
    Description = models.TextField(null=True, blank=True)
    Date = models.DateField(auto_now_add=True, null=True, blank=True)
    Duration = models.CharField(max_length=100, null=True, blank=True)
    Fees = models.CharField(max_length=100, null=True, blank=True)
    Credits = models.CharField(max_length=100, null=True, blank=True)
    Department = models.ForeignKey(DepartmentTable, on_delete=models.CASCADE, null=True, blank=True)

class HostelTable(models.Model):
    HostelName = models.CharField(max_length=200, null=True, blank=True)
    HostelType = models.CharField(max_length=100, null=True, blank=True)
    WardenName = models.CharField(max_length=200, null=True, blank=True)
    ContactNumber = models.CharField(max_length=15, null=True, blank=True)
    Address = models.TextField(null=True, blank=True)
    Date = models.DateField(auto_now_add=True, null=True, blank=True)
    Capacity = models.CharField(max_length=100, null=True, blank=True)
    Facilities = models.TextField(null=True, blank=True) 

class LabTable(models.Model):
    LabName = models.CharField(max_length=200, null=True, blank=True)
    Features = models.TextField(null=True, blank=True)
    SafetyRules = models.TextField(null=True, blank=True)
    LabAssistant = models.CharField(max_length=200, null=True, blank=True)
    ContactNumber = models.CharField(max_length=15, null=True, blank=True)
    Date = models.DateField(auto_now_add=True, null=True, blank=True)
    Department = models.ForeignKey(DepartmentTable, on_delete=models.CASCADE, null=True, blank=True)

class LibraryBookTable(models.Model):
    BookTitle = models.CharField(max_length=200, null=True, blank=True)
    Author = models.CharField(max_length=200, null=True, blank=True)
    TypeOfBook = models.CharField(max_length=100, null=True, blank=True)
    Description = models.TextField(null=True, blank=True)
    File = models.FileField(upload_to='LibraryBooks/', null=True, blank=True)
    Date = models.DateField(auto_now_add=True, null=True, blank=True)  

class MembersTable(models.Model):
    MemberName = models.CharField(max_length=200, null=True, blank=True)
    Email = models.CharField(max_length=200, null=True, blank=True)
    Role = models.CharField(max_length=100, null=True, blank=True)
    Department = models.ForeignKey(DepartmentTable, on_delete=models.CASCADE, null=True, blank=True)
    Phone = models.CharField(max_length=15, null=True, blank=True)
    Status = models.CharField(max_length=100, null=True, blank=True)
    Photo = models.ImageField(upload_to='MembersPhoto/', null=True, blank=True)
    Date = models.DateField(auto_now_add=True, null=True, blank=True)
    StartDate = models.DateField(null=True, blank=True)
    Address = models.TextField(null=True, blank=True)
    SkillsAndExpertise = models.TextField(null=True, blank=True)

class NotificationTable(models.Model):
    Title = models.CharField(max_length=20, null=True, blank=True)
    Type = models.CharField(max_length=20, null=True, blank=True)
    Notification = models.TextField(null=True, blank=True)
    Date = models.DateField(auto_now_add=True, null=True, blank=True)

class NSSTable(models.Model):
    EventName = models.CharField(max_length=200, null=True, blank=True)
    EventType = models.CharField(max_length=100, null=True, blank=True)
    EventDate = models.DateField(null=True, blank=True)
    EventDescription = models.TextField(null=True, blank=True)
    Date = models.DateField(auto_now_add=True, null=True, blank=True)
    EventLocation = models.CharField(max_length=200, null=True, blank=True)
    VolunteersCount = models.CharField(max_length=100, null=True, blank=True)    
    Incharge = models.CharField(max_length=200, null=True, blank=True)
    ContactNumber = models.CharField(max_length=15, null=True, blank=True)
    
class PlacementTable(models.Model):
    CompanyName = models.CharField(max_length=200, null=True, blank=True)
    ContactNumber = models.CharField(max_length=15, null=True, blank=True)
    Mode = models.CharField(max_length=100, null=True, blank=True)
    JobTitle = models.CharField(max_length=200, null=True, blank=True)
    JobDescription = models.TextField(null=True, blank=True)
    Date = models.DateField(auto_now_add=True, null=True, blank=True)
    InterviewDate = models.DateField(null=True, blank=True)
    EligibilityCriteria = models.TextField(null=True, blank=True)
    Salary = models.CharField(max_length=100, null=True, blank=True)
    Location = models.CharField(max_length=200, null=True, blank=True)
    ContactPerson = models.CharField(max_length=200, null=True, blank=True)
    Email = models.CharField(max_length=200, null=True, blank=True)  

class SyllabusTable(models.Model):
    Subject = models.CharField(max_length=20, null=True, blank=True)
    KeyTopics = models.TextField(null=True, blank=True)
    Course = models.ForeignKey(CourseTable, on_delete=models.CASCADE, null=True, blank=True)
    SyllabusFile = models.FileField(upload_to='SyllabusFiles/', null=True, blank=True)
    Date = models.DateField(auto_now_add=True, null=True, blank=True)
    Semester = models.CharField(max_length=100, null=True, blank=True)
    Description = models.TextField(null=True, blank=True)
    Instructor = models.CharField(max_length=30, null=True, blank=True)

class CandidateEnquiryTable(models.Model):
    LOGINID = models.ForeignKey(LoginTable, on_delete=models.CASCADE, null=True, blank=True)
    Name = models.CharField(max_length=200, null=True, blank=True)
    Email = models.CharField(max_length=200, null=True, blank=True)
    Phone = models.CharField(max_length=15, null=True, blank=True)
    Place = models.CharField(max_length=100, null=True, blank=True)
    CasteCategory = models.CharField(max_length=100, null=True, blank=True)
    Course = models.ForeignKey(CourseTable, on_delete=models.CASCADE, null=True, blank=True)
    Message = models.TextField(null=True, blank=True)
    Date = models.DateField(auto_now_add=True, null=True, blank=True)
    Status = models.CharField(max_length=100, null=True, blank=True)  
    KEAMRank = models.CharField(max_length=100, null=True, blank=True)
    BoardMarks = models.CharField(max_length=100, null=True, blank=True)
