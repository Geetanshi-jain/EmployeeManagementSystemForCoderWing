from django.shortcuts import render, redirect, get_object_or_404
from .models import Employee

def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'employees/list.html', {'employees': employees})

def add_employee(request):
    if request.method == "POST":
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        position = request.POST.get('position')
        salary = request.POST.get('salary')
        Employee.objects.create(
            first_name=first_name,
            last_name=last_name,
            position=position,
            salary=salary
        )
        return redirect('employee_list')
    return render(request, 'employees/add.html')

def remove_employee(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == "POST":
        employee.delete()
        return redirect('employee_list')
    return render(request, 'employees/remove_confirm.html', {'employee': employee})

def promote_employee(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == "POST":
        employee.position = request.POST.get('position')
        employee.salary = request.POST.get('salary')
        employee.save()
        return redirect('employee_list')
    return render(request, 'employees/promote.html', {'employee': employee})
