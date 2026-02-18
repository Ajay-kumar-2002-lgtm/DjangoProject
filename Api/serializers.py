# model serializer
# regular serializer 


from rest_framework.serializers import ModelSerializer
from DBapp.models import employee

class EmployeeSerializer(ModelSerializer):
    class Meta:
        model = employee
        fields = '__all__'