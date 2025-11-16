from django.urls import path,include
from rest_framework import routers
from testapp.api.views import EmployeeCRUDCBV 
 
router=routers.DefaultRouter()
router.register('emp',EmployeeCRUDCBV)
 
urlpatterns = [
   
   path('',include(router.urls))
]
 
