from django.db import models
from django.urls import reverse
import re

class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    weight = models.IntegerField(default=5, help_text="Weight for AI Score calculation (e.g., Research=10, Sports=5)")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Student(models.Model):
    STATUS_CHOICES = [
        ('Active', 'Active'),
        ('Inactive', 'Inactive'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    register_number = models.CharField(max_length=50, unique=True)
    course = models.CharField(max_length=100)
    batch = models.CharField(max_length=50)
    department = models.CharField(max_length=100)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Active')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.register_number})"

    def get_absolute_url(self):
        return reverse('student_detail', kwargs={'pk': self.pk})

    def calculate_ai_score(self):
        total_score = 0
        keywords = ['winner', 'national', 'international', 'research', 'published', 'rank']

        for achievement in self.achievements.all():
            # 1. Category Weight
            category_weight = achievement.category.weight if achievement.category else 5
            
            # 2. Status Multiplier
            status_multiplier = 0
            if achievement.status == 'Approved':
                status_multiplier = 1.0
            elif achievement.status == 'Pending':
                status_multiplier = 0.5
            elif achievement.status == 'Rejected':
                status_multiplier = 0
            
            # 3. Description Quality Score
            description_score = 0
            word_count = len(achievement.description.split())
            
            if word_count < 20:
                description_score = 1
            elif 20 <= word_count <= 50:
                description_score = 2
            else: # 50+ words
                description_score = 3
            
            # Bonus points
            description_lower = achievement.description.lower()
            if any(keyword in description_lower for keyword in keywords):
                description_score += 2
            
            # Calculate Achievement Score
            achievement_score = (category_weight * status_multiplier) + description_score
            total_score += achievement_score

        # Normalize to scale of 0-100 (Cap at 100)
        return min(round(total_score), 100)

    def get_performance_badge(self):
        score = self.calculate_ai_score()
        if score >= 85:
            return 'Excellent', 'success' # Bootstrap color classes
        elif score >= 70:
            return 'Very Good', 'primary'
        elif score >= 50:
            return 'Average', 'warning'
        else:
            return 'Needs Improvement', 'danger'

class Achievement(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='achievements')
    title = models.CharField(max_length=200)
    description = models.TextField()
    proof = models.FileField(upload_to='proofs/', blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Pending')

    def __str__(self):
        return f"{self.title} - {self.student.name}"
