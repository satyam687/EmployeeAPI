from django.shortcuts import render
from django.views.generic import ListView,DetailView,CreateView,UpdateView,DeleteView
from django.urls import reverse_lazy
from testapp.models import Employee
# Create your views here.
class EmployeeListView(ListView):
 model=Employee 

class EmployeeDetailView(DetailView):
 model=Employee 

class EmployeeCreateView(CreateView):
 model=Employee
 fields='__all__' 

class EmployeeUpdateView(UpdateView):
 model=Employee
 fields=('esalary','eaddress')

class EmployeeDeleteView(DeleteView):
 model=Employee
 success_url=reverse_lazy('list')
