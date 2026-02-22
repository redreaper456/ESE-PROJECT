from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Category, Student, Achievement
from django.utils import timezone

class AchievementApprovalTests(TestCase):
    def setUp(self):
        # Create a normal user
        self.user = User.objects.create_user(username='testuser', password='password')
        # Create a superuser
        self.admin = User.objects.create_superuser(username='admin', password='password', email='admin@example.com')
        self.client = Client()
        self.category = Category.objects.create(name='Test Category', description='Test Description')
        self.student = Student.objects.create(
            name='Test Student',
            email='test@example.com',
            register_number='12345',
            course='BCA',
            batch='2024',
            department='CS'
        )
        self.achievement = Achievement.objects.create(
            student=self.student,
            title='Test Achievement',
            description='Test Description',
            category=self.category,
            date=timezone.now().date(),
            status='Pending'
        )

    def test_admin_dashboard_shows_pending_approvals(self):
        self.client.login(username='admin', password='password')
        response = self.client.get(reverse('admin_dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Pending Approvals')
        self.assertContains(response, 'Test Achievement')
        self.assertContains(response, 'Approve')
        self.assertContains(response, 'Reject')

    def test_normal_dashboard_does_not_show_pending_approvals(self):
        # Even if a superuser views the normal dashboard, they shouldn't see it there 
        # (as per the "in admin dashboard" requirement, although strictly speaking DashboardView doesn't have the context variable so it won't show anyway)
        self.client.login(username='admin', password='password')
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, 'Pending Approvals')

    def test_approve_achievement(self):
        self.client.login(username='admin', password='password')
        response = self.client.get(reverse('achievement_approve', args=[self.achievement.pk]))
        # Should redirect to student detail
        self.assertRedirects(response, reverse('student_detail', args=[self.student.pk]))
        
        self.achievement.refresh_from_db()
        self.assertEqual(self.achievement.status, 'Approved')

    def test_reject_achievement(self):
        self.client.login(username='admin', password='password')
        response = self.client.get(reverse('achievement_reject', args=[self.achievement.pk]))
        # Should redirect to student detail
        self.assertRedirects(response, reverse('student_detail', args=[self.student.pk]))
        
        self.achievement.refresh_from_db()
        self.assertEqual(self.achievement.status, 'Rejected')
