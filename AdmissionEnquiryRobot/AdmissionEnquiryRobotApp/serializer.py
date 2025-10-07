from rest_framework.serializers import ModelSerializer
from .models import *

class UserModelSerializer(ModelSerializer):
    class Meta:
        model = CandidateEnquiryTable
        fields = '__all__'

class LoginModelSerializer(ModelSerializer):
    class Meta:
        model = LoginTable
        fields = '__all__'

class CourseTableSerializer(ModelSerializer):
    class Meta:
        model = CourseTable
        fields = '__all__'        