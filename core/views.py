from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from .models import Teacher, Workload
from .forms import WorkloadForm
from django.contrib.auth import logout
from django.shortcuts import redirect

@login_required
def dashboard(request):
    teachers = Teacher.objects.all()
    total_teachers = teachers.count()
    overloaded = sum(1 for t in teachers if t.is_overloaded())
    underloaded = sum(1 for t in teachers if t.is_underloaded())
    normal = total_teachers - overloaded - underloaded
    
    context = {
        'total_teachers': total_teachers,
        'overloaded': overloaded,
        'underloaded': underloaded,
        'normal': normal,
    }
    return render(request, 'core/dashboard.html', context)

@login_required
def teacher_list(request):
    teachers = Teacher.objects.all().select_related('department', 'position')
    context = {
        'teachers': teachers,
    }
    return render(request, 'core/teacher_list.html', context)

@login_required
def teacher_detail(request, pk):
    teacher = get_object_or_404(Teacher.objects.select_related('department', 'position', 'academic_degree', 'academic_title'), pk=pk)
    workloads = teacher.workloads.all().select_related('discipline', 'lesson_type', 'study_group')
    total_hours = teacher.get_total_hours()
    max_hours = teacher.get_max_hours()
    percentage = teacher.get_load_percentage()
    
    context = {
        'teacher': teacher,
        'workloads': workloads,
        'total_hours': total_hours,
        'max_hours': max_hours,
        'percentage': percentage,
    }
    return render(request, 'core/teacher_detail.html', context)

@login_required
def workload_create(request):
    if request.method == 'POST':
        form = WorkloadForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('teacher_list')
    else:
        form = WorkloadForm()
    
    return render(request, 'core/workload_form.html', {'form': form})

@login_required
def workload_report(request):
    teachers = Teacher.objects.all().select_related('department')
    report_data = []
    
    for teacher in teachers:
        report_data.append({
            'teacher': teacher,
            'total_hours': teacher.get_total_hours(),
            'max_hours': teacher.get_max_hours(),
            'percentage': teacher.get_load_percentage(),
            'status': 'Перегрузка' if teacher.is_overloaded() else 'Недогрузка' if teacher.is_underloaded() else 'Норма',
        })
    
    context = {
        'report_data': report_data,
    }
    return render(request, 'core/workload_report.html', context)
def custom_logout(request):
    logout(request)
    return redirect('login')