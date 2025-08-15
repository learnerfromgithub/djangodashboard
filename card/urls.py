from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.auth_login, name='auth_login'),  # ✅ login URL
    path('logout/', views.logout_view, name='logout'),
    path('', views.dashboard_view, name='dashboard'),

     path('layouts_container/', views.layouts_container, name='layouts_container'),
    path('edit_staff/<int:staff_id>/', views.edit_staff, name='edit_staff'),
    path('delete_staff/<int:staff_id>/', views.delete_staff, name='delete_staff'),

    path('manage_subject/', views.manage_subject, name='manage_subject'),
    path('add_subject/', views.add_subject, name='add_subject'),
    path('edit_subject/<int:subject_id>/', views.edit_subject, name='edit_subject'),
    path('delete_subject/<int:subject_id>/', views.delete_subject, name='delete_subject'),

    path('layouts_menu/', views.layouts_menu, name='layouts_menu'),  

    path('manage_course/', views.manage_course, name='manage_course'),
    path('add_course/', views.add_course, name='add_course'),
    path('edit_course/<int:course_id>/', views.edit_course, name='edit_course'),  # 👈 Required
    path('delete_course/<int:course_id>/', views.delete_course, name='delete_course'),  # 👈 Optional

    path('manage_teacher/', views.manage_teacher, name='manage_teacher'),
     path('add_teacher/', views.add_teacher, name='add_teacher'),
     path('edit_teacher/<int:teacher_id>/', views.edit_teacher, name='edit_teacher'),
    path('delete_teacher/<int:teacher_id>/', views.delete_teacher, name='delete_teacher'),
    

    path('page_account/', views.page_account, name='page_account'),
    path('page_notifications/', views.page_notifications, name='page_notifications'),
    path('page_connections/', views.page_connections, name='page_connections'),

     path('login/', views.auth_login, name='auth_login'),
    path('register/', views.auth_register, name='auth_register'),
    path('password/', views.auth_forgot_password, name='auth_forgot_password'),

     path('error/', views.error, name='error'),
     path('maintenance/', views.maintenance, name='maintenance'),

      path('card/', views.cards_basic, name='cards_basic'),



      path('accordion/', views.accordion, name='accordion'),
      path('alerts/', views.alerts, name='alerts'),
      path('badges/', views.badges, name='badges'),
      path('buttons/', views.buttons, name='buttons'),
      path('carousel/', views.carousel, name='carousel'),
      path('collapse/', views.collapse, name='collapse'),
      path('dropdowns/', views.dropdowns, name='dropdowns'),
      path('footer/', views.footer, name='footer'),
      path('groups/', views.groups, name='groups'),
      path('modals/', views.modals, name='modals'),
      path('navbar/', views.navbar, name='navbar'),
      path('offcanvas/', views.offcanvas, name='offcanvas'),
      path('pagination/', views.pagination, name='pagination'),
      path('progress/', views.progress, name='progress'),
      path('spinners/', views.spinners, name='spinners'),
      path('taps_pills/', views.taps_pills, name='taps_pills'),
      path('toasts/', views.toasts, name='toasts'),
      path('tooltips/', views.tooltips, name='tooltips'),
      path('typography/', views.typography, name='typography'),

      path('scrollbar/', views.scrollbar, name='scrollbar'),
      path('divider/', views.divider, name='divider'),

      path('boxicons/', views.boxicons, name='boxicons'),

 path('basic_inputs/', views.basic_inputs, name='basic_inputs'),
 path('input_groups/', views.input_groups, name='input_groups'),

  path('vertical/', views.vertical, name='vertical'),
 path('horizontal/', views.horizontal, name='horizontal'),

 path('table/', views.table, name='table'),

path('add_staff/', views.add_staff, name='add_staff'),
path('add_student/', views.add_student, name='add_student'),
path('edit_student/<int:student_id>/', views.edit_student, name='edit_student'),

path('delete_student/<int:student_id>/', views.delete_student, name='delete_student')
  # optional, if using


      

      
]



