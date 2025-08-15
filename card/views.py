from django.shortcuts import render, redirect , get_object_or_404
from .models import Staff
from .models import Student
from .models import Course  
from django.contrib import messages
from .models import Teacher, Course, Subject

from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from .models import Staff


# def login_view(request):
#     return render(request, 'card/login.html')

def auth_login(request):
    if request.method == 'POST':
        email_or_username = request.POST.get('email_or_username')
        password = request.POST.get('password')
        user = authenticate(request, username=email_or_username, password=password)
        if user is not None:
            login(request, user)

            next_url = request.GET.get('next')  # ✅ handle redirect from login_required
            if next_url:
                return redirect(next_url)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password')
            return redirect('auth_login')

    return render(request, 'card/login.html')
 # ✅ Correct way to render



def logout_view(request):
    logout(request)
    return redirect('auth_login')



@login_required(login_url='auth_login')
def dashboard_view(request):
    return render(request, 'card/index.html')


# def dashboard_view(request):
#     return render(request, 'card/index.html')

# def layouts_container(request):
#     return render(request, 'card/layouts-container.html')



def layouts_container(request):
    if request.method == "POST":
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        address = request.POST.get('address')

        Staff.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            address=address
        )
        return redirect('layouts_container')  # reload with updated table

    staffs = Staff.objects.all()
    return render(request, 'card/layouts-container.html', {'staffs': staffs})




def manage_subject(request):
    subjects = Subject.objects.select_related('course', 'teacher').all()
    return render(request, 'card/manage_subject.html', {'subjects': subjects})



def add_subject(request):
    courses = Course.objects.all()
    teachers = Teacher.objects.all()

    if request.method == 'POST':
        name = request.POST.get('name')
        course_id = request.POST.get('course')
        teacher_id = request.POST.get('teacher')

        Subject.objects.create(
            name=name,
            course_id=course_id,
            teacher_id=teacher_id
        )
        return redirect('manage_subject')

    return render(request, 'card/add_subject.html', {
        'courses': courses,
        'teachers': teachers
    })

def edit_subject(request, subject_id):
    subject = get_object_or_404(Subject, id=subject_id)
    courses = Course.objects.all()
    teachers = Teacher.objects.all()

    if request.method == 'POST':
        subject.name = request.POST.get('name')
        subject.course_id = request.POST.get('course')
        subject.teacher_id = request.POST.get('teacher')
        subject.save()
        return redirect('manage_subject')

    return render(request, 'subject/edit_subject.html', {
        'subject': subject,
        'courses': courses,
        'teachers': teachers,
    })

# Delete subject
def delete_subject(request, subject_id):
    subject = get_object_or_404(Subject, id=subject_id)
    subject.delete()
    return redirect('manage_subject')






# def layouts_menu(request):
#     return render(request, 'card/layouts-without-menu.html')
def layouts_menu(request):
    students = Student.objects.all()
    return render(request, 'card/layouts_menu.html', {'students': students})




def manage_course(request):
    courses = Course.objects.all()
    return render(request, 'card/manage_course.html', {'courses': courses})

def add_course(request):
    if request.method == "POST":
        name = request.POST.get("name")
        description = request.POST.get("description")
        duration = request.POST.get("duration")
        start_date = request.POST.get("start_date")
        end_date = request.POST.get("end_date")

        # Save to the database
        Course.objects.create(
            name=name,
            description=description,
            duration=duration,
            start_date=start_date,
            end_date=end_date
        )

        return redirect('manage_course')  # URL name for course listing

    return render(request, 'card/add_course.html')


def edit_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    if request.method == "POST":
        course.name = request.POST.get("name")
        course.description = request.POST.get("description")
        course.duration = request.POST.get("duration")
        course.start_date = request.POST.get("start_date")
        course.end_date = request.POST.get("end_date")
        course.save()
        return redirect('manage_course')

    return render(request, 'card/edit_course.html', {'course': course})


def delete_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    course.delete()
    return redirect('manage_course')

def manage_teacher(request):
    teachers = Teacher.objects.all()  # Fetch all teachers
    return render(request, 'card/manage_teacher.html', {'teachers': teachers})


def add_teacher(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        qualification = request.POST.get('qualification')
        phone = request.POST.get('phone')
        address = request.POST.get('address')

        # Save teacher
        Teacher.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            qualification=qualification,
            phone=phone,
            address=address
        )
        return redirect('manage_teacher')
    
    return render(request, 'card/add_teacher.html')

def edit_teacher(request, teacher_id):
    teacher = get_object_or_404(Teacher, id=teacher_id)

    if request.method == 'POST':
        teacher.first_name = request.POST.get('first_name')
        teacher.last_name = request.POST.get('last_name')
        teacher.email = request.POST.get('email')
        teacher.qualification = request.POST.get('qualification')
        teacher.phone = request.POST.get('phone')
        teacher.address = request.POST.get('address')
        teacher.save()
        return redirect('manage_teacher')

    return render(request, 'card/edit_teacher.html', {'teacher': teacher})

def delete_teacher(request, teacher_id):
    teacher = get_object_or_404(Teacher, id=teacher_id)
    teacher.delete()
    return redirect('manage_teacher')


def page_account(request):
    return render(request, 'card/pages-account-settings-account.html')

def page_notifications(request):
    return render(request, 'card/pages-account-settings-notifications.html')

def page_connections(request):
  return render(request, 'card/pages-account-settings-connections.html')

# def auth_login(request):
#   return render(request, 'card/auth-login-basic.html')
def auth_register(request):
  return render(request, 'card/auth-register-basic.html')
def auth_forgot_password(request):
  return render(request, 'card/auth-forgot-password-basic.html')

def error(request):
  return render(request, 'card/pages-misc-error.html')
def maintenance(request):
  return render(request, 'card/pages-misc-under-maintenance.html')

def cards_basic(request):
  return render(request, 'card/cards-basic.html')



def accordion(request):
  return render(request, 'card/ui-accordion.html')
def alerts(request):
  return render(request, 'card/ui-alerts.html')
def badges(request):
  return render(request, 'card/ui-badges.html')
def buttons(request):
  return render(request, 'card/ui-buttons.html')
def carousel(request):
  return render(request, 'card/ui-carousel.html')
def collapse(request):
  return render(request, 'card/ui-collapse.html')
def dropdowns(request):
  return render(request, 'card/ui-dropdowns.html')
def footer(request):
  return render(request, 'card/ui-footer.html')
def groups(request):
  return render(request, 'card/ui-list-groups.html')
def modals(request):
  return render(request, 'card/ui-modals.html')
def navbar(request):
  return render(request, 'card/ui-navbar.html')
def offcanvas(request):
  return render(request, 'card/ui-offcanvas.html')
def pagination(request):
  return render(request, 'card/ui-pagination-breadcrumbs.html')
def progress(request):
  return render(request, 'card/ui-progress.html')
def spinners(request):
  return render(request, 'card/ui-spinners.html')
def taps_pills(request):
  return render(request, 'card/ui-tabs-pills.html')
def toasts(request):
  return render(request, 'card/ui-toasts.html')
def tooltips(request):
  return render(request, 'card/ui-tooltips-popovers.html')
def typography(request):
  return render(request, 'card/ui-typography.html')



def scrollbar(request):
  return render(request, 'card/extended-ui-perfect-scrollbar.html')
def divider(request):
  return render(request, 'card/extended-ui-text-divider.html')


def boxicons(request):
  return render(request, 'card/icons-boxicons.html')


def basic_inputs(request):
  return render(request, 'card/forms-basic-inputs.html')
def input_groups(request):
  return render(request, 'card/forms-input-groups.html')


def vertical(request):
  return render(request, 'card/form-layouts-vertical.html')

def horizontal(request):
  return render(request, 'card/form-layouts-horizontal.html')


def table(request):
  return render(request, 'card/tables-basic.html')



def add_staff(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        address = request.POST.get('address')
        
        Staff.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            address=address
        )
        return redirect('layouts_container')  # Go back to staff list

    return render(request, 'card/add_staff.html')


def edit_staff(request, staff_id):
    staff = get_object_or_404(Staff, id=staff_id)

    if request.method == 'POST':
        staff.first_name = request.POST.get('first_name')
        staff.last_name = request.POST.get('last_name')
        staff.email = request.POST.get('email')
        staff.address = request.POST.get('address')
        staff.save()
        return redirect('layouts_container')  # Back to staff list after update

    return render(request, 'card/edit_staff.html', {'staff': staff})

# Delete Staff View
def delete_staff(request, staff_id):
    staff = get_object_or_404(Staff, id=staff_id)
    staff.delete()
    return redirect('layouts_container')


def add_student(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        address = request.POST.get('address')
        gender = request.POST.get('gender')
        course = request.POST.get('course')
        start_year = request.POST.get('start_year')
        end_year = request.POST.get('end_year')

        # Create new student
        Student.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            address=address,
            gender=gender,
            course=course,
            start_year=start_year,
            end_year=end_year
        )
        return redirect('layouts_menu')  # ✅ make sure this name exists in urls.py

    return render(request, 'card/add_student.html')  # adjust path if needed


def edit_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    if request.method == 'POST':
        student.first_name = request.POST.get('first_name')
        student.last_name = request.POST.get('last_name')
        student.email = request.POST.get('email')
        student.address = request.POST.get('address')
        student.gender = request.POST.get('gender')
        student.course = request.POST.get('course')
        student.start_year = request.POST.get('start_year')
        student.end_year = request.POST.get('end_year')
        student.save()
        return redirect('layouts_menu')
    return render(request, 'card/edit_student.html', {'student': student})

def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    student.delete()
    return redirect('layouts_menu')
