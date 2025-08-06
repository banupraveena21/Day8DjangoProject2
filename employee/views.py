from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from .models import Employee
from .forms import EmployeeForm

# List all employees, filter by department
class EmployeeListView(ListView):
    model = Employee
    template_name = 'employees/employee_list.html'
    context_object_name = 'employees'

    def get_queryset(self):
        queryset = super().get_queryset()
        department = self.request.GET.get('department')
        if department:
            queryset = queryset.filter(department__iexact=department)
        return queryset

# Employee detail with breadcrumb
class EmployeeDetailView(DetailView):
    model = Employee
    template_name = 'employees/employee_detail.html'
    context_object_name = 'employee'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['breadcrumbs'] = [
            {'name': 'Home', 'url': '/'},
            {'name': 'Employee Directory', 'url': '/'},
            {'name': self.object.name}
        ]
        return context

# HR permission check (you can use groups or user.is_staff)
class HRRequiredMixin(LoginRequiredMixin):
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_staff:  # Simulate HR check
            return redirect('employee-list')
        return super().dispatch(request, *args, **kwargs)

class EmployeeCreateView(HRRequiredMixin, CreateView):
    model = Employee
    form_class = EmployeeForm
    template_name = 'employees/employee_form.html'
    success_url = '/'

class EmployeeUpdateView(HRRequiredMixin, UpdateView):
    model = Employee
    form_class = EmployeeForm
    template_name = 'employees/employee_form.html'
    success_url = '/'

class EmployeeDeleteView(HRRequiredMixin, DeleteView):
    model = Employee
    template_name = 'employees/employee_confirm_delete.html'
    success_url = '/'
