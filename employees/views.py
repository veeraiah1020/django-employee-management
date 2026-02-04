from django.shortcuts import render
from .models import Employee, Department

def employee_list(request):
    employees = Employee.objects.select_related('department').all()
    departments = Department.objects.all()

    search_query = request.GET.get('search')
    dept_id = request.GET.get('department')

    if search_query:
        employees = employees.filter(name__icontains=search_query)

    if dept_id:
        employees = employees.filter(department_id=dept_id)

    context = {
        'employees': employees,
        'departments': departments,
    }
    return render(request, 'employees/employee_list.html', context)




from .forms import EmployeeForm
from django.shortcuts import redirect

def add_employee(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm()

    return render(request, 'employees/add_employee.html', {'form': form})
