import os
import django
import random
from datetime import date, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'students_management.settings')
django.setup()

from students.models import Student, Category, Achievement

# 1. Setup Categories
categories_data = [
    ("Research", "Research papers, publications, patents", 10),
    ("Technical", "Hackathons, coding competitions, technical projects", 8),
    ("Academic", "Class topper, subject proficiency, certifications", 7),
    ("Internship", "Industry internships, summer training", 6),
    ("Sports", "Inter-college, state, or national level sports", 5),
    ("Cultural", "Dance, music, drama, art competitions", 4),
    ("Others", "Volunteering, social work, miscellaneous", 3),
]

categories = {}
print("Setting up Categories...")
for name, desc, weight in categories_data:
    category, created = Category.objects.get_or_create(name=name)
    category.description = desc
    category.weight = weight
    category.save()
    categories[name] = category
    if created:
        print(f"Created Category: {name}")
    else:
        print(f"Updated Category: {name}")

# 2. Generate Achievements
titles_descriptions = [
    ("Research", [
        ("Published a paper on AI in Healthcare", "Published a research paper titled 'AI in Modern Healthcare' in the International Journal of Computer Science. This research explores the impact of machine learning algorithms on early disease detection."),
        ("Presented at National Conference", "Presented a paper on 'Blockchain for Data Security' at the National Conference on Emerging Technologies. The paper discusses decentralized security mechanisms."),
    ]),
    ("Technical", [
        ("Winner of Smart India Hackathon", "Secured 1st rank in the Smart India Hackathon 2025. Developed a smart traffic management system using computer vision and IoT sensors."),
        ("Completed Python Bootcamp", "Successfully completed a 6-week intensive Python Bootcamp covering data structures, algorithms, and web development with Django."),
        ("Developed College App", "Lead developer for the official college mobile application. The app allows students to check attendance, marks, and announcements."),
    ]),
    ("Academic", [
        ("Semester Topper", "Achieved the highest GPA (9.8) in the 2nd semester. Consistently performed well in all core subjects including Data Structures and DBMS."),
        ("Certified in Data Science", "Earned a professional certification in Data Science from IBM. The course covered Python, SQL, Data Analysis, and Machine Learning."),
    ]),
    ("Internship", [
        ("Summer Internship at Google", "Completed a 3-month summer internship at Google as a Software Engineering Intern. Worked on the Google Cloud Platform team."),
        ("Data Analyst Intern", "Worked as a Data Analyst Intern at a local startup. Analyzed customer behavior data to improve marketing strategies."),
    ]),
    ("Sports", [
        ("Gold Medal in Inter-College Football", "Captain of the college football team that won the Gold Medal in the Inter-College Football Tournament."),
        ("State Level Swimmer", "Represented the state in the National Swimming Championship. Secured 4th position in 100m freestyle."),
    ]),
    ("Cultural", [
        ("Best Actor Award", "Won the Best Actor award in the annual college drama competition. Played the lead role in Shakespeare's Hamlet."),
        ("First Prize in Singing", "Secured first prize in the solo singing competition held during the college cultural fest 'Utsav'."),
    ]),
    ("Others", [
        ("NSS Volunteer", "Active volunteer for the National Service Scheme (NSS). Organized a blood donation camp and a tree plantation drive."),
        ("Organized Tech Fest", "Core committee member for the annual technical festival. Managed logistics and sponsorship for the event."),
    ]),
]

print("\nGenerating Achievements...")
students = Student.objects.all()
count = 0

for student in students:
    # Assign 1-3 achievements per student randomly
    num_achievements = random.randint(1, 3)
    
    for _ in range(num_achievements):
        # Pick a random category
        cat_name, items = random.choice(titles_descriptions)
        items_list = items # Using the list directly from the tuple
        title, desc = random.choice(items_list)
        category = categories[cat_name]
        
        # Random date within last year
        random_days = random.randint(0, 365)
        ach_date = date.today() - timedelta(days=random_days)
        
        # Check uniqueness mostly to avoid double run issues
        if not Achievement.objects.filter(student=student, title=title).exists():
            Achievement.objects.create(
                student=student,
                title=title,
                description=desc,
                category=category,
                date=ach_date,
                status='Pending' # As requested
            )
            print(f"Added achievement for {student.name}: {title}")
            count += 1

print(f"\nOperation complete. Added {count} new pending achievements.")
