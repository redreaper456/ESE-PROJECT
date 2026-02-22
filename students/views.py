from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView, View
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.contrib import messages
from django.db.models import Q
from .models import Student, Category, Achievement
from .forms import StudentForm, CategoryForm, AchievementForm

# Login Redirection
class PostLoginView(LoginRequiredMixin, View):
    def get(self, request, *args, **kwargs):
        if request.user.is_superuser:
            return redirect('admin_dashboard')
        return redirect('dashboard')

# Dashboards
class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_students'] = Student.objects.count()
        context['total_achievements'] = Achievement.objects.count()
        context['approved_achievements'] = Achievement.objects.filter(status='Approved').count()
        context['pending_achievements'] = Achievement.objects.filter(status='Pending').count()
        context['rejected_achievements'] = Achievement.objects.filter(status='Rejected').count()
        return context

class AdminDashboardView(LoginRequiredMixin, UserPassesTestMixin, TemplateView):
    template_name = 'dashboard.html'

    def test_func(self):
        return self.request.user.is_superuser

    def handle_no_permission(self):
        if self.request.user.is_authenticated:
            return redirect('dashboard')
        return super().handle_no_permission()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_students'] = Student.objects.count()
        context['total_achievements'] = Achievement.objects.count()
        context['approved_achievements'] = Achievement.objects.filter(status='Approved').count()
        context['pending_achievements'] = Achievement.objects.filter(status='Pending').count()
        context['rejected_achievements'] = Achievement.objects.filter(status='Rejected').count()
        context['categories'] = Category.objects.all()
        context['pending_achievements_list'] = Achievement.objects.filter(status='Pending').select_related('student', 'category').order_by('-created_at')
        return context

# Achievement Views
class AchievementListView(LoginRequiredMixin, ListView):
    model = Achievement
    template_name = 'achievement_list.html'
    context_object_name = 'achievements'
    ordering = ['-date']

class AchievementCreateView(LoginRequiredMixin, CreateView):
    model = Achievement
    form_class = AchievementForm
    template_name = 'achievement_form.html'

    def get_initial(self):
        initial = super().get_initial()
        student_id = self.kwargs.get('student_id')
        if student_id:
            initial['student'] = student_id
        return initial

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        student_id = self.kwargs.get('student_id')
        if student_id:
            context['student'] = get_object_or_404(Student, pk=student_id)
        return context

    def form_valid(self, form):
        form.instance.status = 'Pending' # Enforce default status
        messages.success(self.request, "Achievement added successfully! Status is Pending approval.")
        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse_lazy('student_detail', kwargs={'pk': self.object.student.pk})

class AchievementUpdateView(LoginRequiredMixin, UpdateView):
    model = Achievement
    form_class = AchievementForm
    template_name = 'achievement_form.html'

    def get_success_url(self):
        return reverse_lazy('student_detail', kwargs={'pk': self.object.student.pk})

    def form_valid(self, form):
        messages.success(self.request, "Achievement updated successfully!")
        return super().form_valid(form)

class AchievementDeleteView(LoginRequiredMixin, DeleteView):
    model = Achievement
    template_name = 'achievement_confirm_delete.html'

    def get_success_url(self):
        return reverse_lazy('student_detail', kwargs={'pk': self.object.student.pk})

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, "Achievement deleted successfully!")
        return super().delete(request, *args, **kwargs)

class ApproveAchievementView(LoginRequiredMixin, UserPassesTestMixin, View):
    def test_func(self):
        return self.request.user.is_superuser

    def get(self, request, pk, *args, **kwargs):
        achievement = get_object_or_404(Achievement, pk=pk)
        achievement.status = 'Approved'
        achievement.save()
        messages.success(request, f"Achievement '{achievement.title}' approved.")
        return redirect('student_detail', pk=achievement.student.pk)

class RejectAchievementView(LoginRequiredMixin, UserPassesTestMixin, View):
    def test_func(self):
        return self.request.user.is_superuser

    def get(self, request, pk, *args, **kwargs):
        achievement = get_object_or_404(Achievement, pk=pk)
        achievement.status = 'Rejected'
        achievement.save()
        messages.warning(request, f"Achievement '{achievement.title}' rejected.")
        return redirect('student_detail', pk=achievement.student.pk)

# Student Views
class StudentListView(LoginRequiredMixin, ListView):
    model = Student
    template_name = 'student_list.html'
    context_object_name = 'students'

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(name__icontains=query) |
                Q(register_number__icontains=query) |
                Q(email__icontains=query) |
                Q(course__icontains=query)
            )
        return queryset

class StudentDetailView(LoginRequiredMixin, DetailView):
    model = Student
    template_name = 'student_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['achievements'] = self.object.achievements.all().order_by('-date')
        return context

class StudentCreateView(LoginRequiredMixin, CreateView):
    model = Student
    form_class = StudentForm
    template_name = 'student_form.html'
    success_url = reverse_lazy('student_list')

    def form_valid(self, form):
        messages.success(self.request, "Student added successfully!")
        return super().form_valid(form)

class StudentUpdateView(LoginRequiredMixin, UpdateView):
    model = Student
    form_class = StudentForm
    template_name = 'student_form.html'
    
    def get_success_url(self):
        return reverse_lazy('student_detail', kwargs={'pk': self.object.pk})

    def form_valid(self, form):
        messages.success(self.request, "Student updated successfully!")
        return super().form_valid(form)

class StudentDeleteView(LoginRequiredMixin, DeleteView):
    model = Student
    template_name = 'student_confirm_delete.html'
    success_url = reverse_lazy('student_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, "Student deleted successfully!")
        return super().delete(request, *args, **kwargs)

# Category Views
class CategoryListView(LoginRequiredMixin, UserPassesTestMixin, ListView):
    model = Category
    template_name = 'category_list.html'
    context_object_name = 'categories'

    def test_func(self):
        return self.request.user.is_superuser

class CategoryCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Category
    form_class = CategoryForm
    template_name = 'category_form.html'
    success_url = reverse_lazy('admin_dashboard')

    def test_func(self):
        return self.request.user.is_superuser

    def form_valid(self, form):
        messages.success(self.request, "Category added successfully!")
        return super().form_valid(form)

class CategoryUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Category
    form_class = CategoryForm
    template_name = 'category_form.html'
    success_url = reverse_lazy('admin_dashboard')

    def test_func(self):
        return self.request.user.is_superuser

    def form_valid(self, form):
        messages.success(self.request, "Category updated successfully!")
        return super().form_valid(form)

class CategoryDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Category
    template_name = 'category_confirm_delete.html'
    success_url = reverse_lazy('admin_dashboard')
    
    def test_func(self):
        return self.request.user.is_superuser
    
    def delete(self, request, *args, **kwargs):
        messages.success(self.request, "Category deleted successfully!")
        return super().delete(request, *args, **kwargs)
