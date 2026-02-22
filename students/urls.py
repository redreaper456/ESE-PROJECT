from django.urls import path
from django.contrib.auth import views as auth_views
from .views import (
    PostLoginView,
    DashboardView, AdminDashboardView,
    AchievementListView, AchievementCreateView, AchievementUpdateView, AchievementDeleteView,
    ApproveAchievementView, RejectAchievementView,
    StudentListView, StudentDetailView, StudentCreateView, StudentUpdateView, StudentDeleteView,
    CategoryListView, CategoryCreateView, CategoryUpdateView, CategoryDeleteView
)

urlpatterns = [
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('post-login/', PostLoginView.as_view(), name='post_login'),

    path('', PostLoginView.as_view(), name='root_redirect'), # Redirects based on role
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
    path('admin-dashboard/', AdminDashboardView.as_view(), name='admin_dashboard'),
    
    # Students
    path('students/', StudentListView.as_view(), name='student_list'),
    path('students/add/', StudentCreateView.as_view(), name='student_create'),
    path('students/<int:pk>/', StudentDetailView.as_view(), name='student_detail'),
    path('students/<int:pk>/edit/', StudentUpdateView.as_view(), name='student_update'),
    path('students/<int:pk>/delete/', StudentDeleteView.as_view(), name='student_delete'),

    # Categories
    path('categories/add/', CategoryCreateView.as_view(), name='category_create'),
    path('categories/<int:pk>/edit/', CategoryUpdateView.as_view(), name='category_update'),
    path('categories/<int:pk>/delete/', CategoryDeleteView.as_view(), name='category_delete'),

    # Achievements
    path('achievements/add/', AchievementCreateView.as_view(), name='achievement_create'),
    path('achievements/add/<int:student_id>/', AchievementCreateView.as_view(), name='achievement_create_for_student'),
    path('achievements/<int:pk>/edit/', AchievementUpdateView.as_view(), name='achievement_update'),
    path('achievements/<int:pk>/delete/', AchievementDeleteView.as_view(), name='achievement_delete'),
    
    # Achievement Approval
    path('achievements/<int:pk>/approve/', ApproveAchievementView.as_view(), name='achievement_approve'),
    path('achievements/<int:pk>/reject/', RejectAchievementView.as_view(), name='achievement_reject'),
]
