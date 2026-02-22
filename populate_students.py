import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'students_management.settings')
django.setup()

from students.models import Student

students_data = [
    ("Aarav Sharma", "aarav.sharma@example.com", "25122001"),
    ("Vivaan Gupta", "vivaan.gupta@example.com", "25122002"),
    ("Aditya Kumar", "aditya.kumar@example.com", "25122003"),
    ("Vihaan Singh", "vihaan.singh@example.com", "25122004"),
    ("Arjun Reddy", "arjun.reddy@example.com", "25122005"),
    ("Sai Krishna", "sai.krishna@example.com", "25122006"),
    ("Reyansh Patel", "reyansh.patel@example.com", "25122007"),
    ("Ayaan Malhotra", "ayaan.malhotra@example.com", "25122008"),
    ("Krishna Verma", "krishna.verma@example.com", "25122009"),
    ("Ishan Joshi", "ishan.joshi@example.com", "25122010"),
    ("Ananya Iyer", "ananya.iyer@example.com", "25122011"),
    ("Diya Menon", "diya.menon@example.com", "25122012"),
    ("Saanvi Rao", "saanvi.rao@example.com", "25122013"),
    ("Aadhya Nair", "aadhya.nair@example.com", "25122014"),
    ("Kiara Chatterjee", "kiara.chatterjee@example.com", "25122015"),
    ("Myra Das", "myra.das@example.com", "25122016"),
    ("Pari Kapoor", "pari.kapoor@example.com", "25122017"),
    ("Riya Sen", "riya.sen@example.com", "25122018"),
    ("Anvi Choudhury", "anvi.choudhury@example.com", "25122019"),
    ("Kavya Mehra", "kavya.mehra@example.com", "25122020"),
]

print("Starting student population...")
count = 0
for name, email, reg_no in students_data:
    if not Student.objects.filter(register_number=reg_no).exists():
        Student.objects.create(
            name=name,
            email=email,
            register_number=reg_no,
            course="MSc DS",
            batch="2025",
            department="Data Science",
            status="Active"
        )
        print(f"Created: {name}")
        count += 1
    else:
        print(f"Skipped (exists): {name}")

print(f"\nOperation complete. Added {count} new students.")
