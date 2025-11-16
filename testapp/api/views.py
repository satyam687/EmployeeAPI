from rest_framework import viewsets
 
from testapp.api.Serializers import EmployeeSerializer
from testapp.models import Employee
class EmployeeCRUDCBV(viewsets.ModelViewSet):
 queryset=Employee.objects.all()
 serializer_class = EmployeeSerializer  

 