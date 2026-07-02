import csv
from io import TextIOWrapper
from django.shortcuts import redirect, render
from .models import Department, Student
from django.http import HttpResponse

# Create your views here.

def home(request):
    return render(request, 'home.html')

def show_stu(request):
    data=Student.objects.all()
    return render(request, 'show_stu.html',{"data":data})

def upload(request):
    if request.method == 'POST':
        csv_file = request.FILES['csv_file']
        file=TextIOWrapper(csv_file.file, encoding='utf-8')
        reader = csv.reader(file)
        next(reader)

        for i in reader:
            name = i[0]
            enroll = i[1]
            email = i[2]
            dept = i[3]

            dept, created = Department.objects.get_or_create(dept=dept,
                                                             defaults={'hod': 'Unknown'})
            Student.objects.create(name=name, enroll=enroll, email=email, dept=dept)

        return redirect("show_stu")
    return render(request, 'upload.html')

# def add_department(request):

#     if request.method == "POST":

#         dept_name = request.POST['dept_name']
#         hod_name = request.POST['hod_name']

#         Department.objects.create(
#             dept=dept_name,
#             hod       =hod_name
#         )

#         return redirect('show_departments')

#     return render(request, 'add_department.html')

# def show_departments(request):

#     departments = Department.objects.all()

#     return render(
#         request,
#         'show_departments.html',
#         {'departments': departments}
#     )

# def add_student(request):

#     departments = Department.objects.all()

#     if request.method == "POST":

#         name = request.POST['name']
#         enrollment_no = request.POST['enrollment_no']
#         email = request.POST['email']

#         image = request.FILES.get('image')

#         department = Department.objects.get(
#             id=request.POST['department']
#         )

#         Student.objects.create(
#             name=name,
#             enrollment_no=enrollment_no,
#             email=email,
#             image=image,
#             department=department
#         )

#         return redirect('show_stu')

#     return render(
#         request,
#         'add_student.html',
#         {'departments': departments}
#     )


# def export_csv(request):

#     response = HttpResponse(content_type='text/csv')

#     response['Content-Disposition'] = (
#         'attachment; filename="students.csv"'
#     )

#     writer = csv.writer(response)

#     writer.writerow([
#         'Name',
#         'Enrollment',
#         'Email',
#         'Department'
#     ])

#     students = Student.objects.all()

#     for s in students:

#         writer.writerow([
#             s.name,
#             s.enrollment_no,
#             s.email,
#             s.department.dept_name
#         ])

#     return response

