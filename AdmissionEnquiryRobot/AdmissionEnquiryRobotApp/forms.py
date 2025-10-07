
from django.forms import ModelForm

from AdmissionEnquiryRobotApp.models import *


class AboutForm(ModelForm):
    class Meta:
        model = AboutTable
        fields = '__all__'


class DepartmentForm(ModelForm):
    class Meta:
        model = DepartmentTable
        fields = '__all__'


class CourseForm(ModelForm):
    class Meta:
        model = CourseTable
        fields = '__all__'


class HostelForm(ModelForm):
    class Meta:
        model = HostelTable
        fields = '__all__'


class LabForm(ModelForm):
    class Meta:
        model = LabTable
        fields = '__all__'


class LibraryBookForm(ModelForm):
    class Meta:
        model = LibraryBookTable
        fields = '__all__'


class MembersForm(ModelForm):
    class Meta:
        model = MembersTable
        fields = '__all__'


class NotificationForm(ModelForm):
    class Meta:
        model = NotificationTable
        fields = '__all__'


class NSSForm(ModelForm):
    class Meta:
        model = NSSTable
        fields = '__all__'


class PlacementForm(ModelForm):
    class Meta:
        model = PlacementTable
        fields = '__all__'


class SyllabusForm(ModelForm):
    class Meta:
        model = SyllabusTable
        fields = '__all__'


class CandidateEnquiryForm(ModelForm):
    class Meta:
        model = CandidateEnquiryTable
        fields = '__all__'