import os
import django
from django.conf import settings
import pymongo

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'students_management.settings')
django.setup()

from students.models import Student, Achievement

def migrate_data():
    print("Migrating data from MySQL to MongoDB...")
    
    # 1. Connect to MongoDB
    mongo_conf = settings.MONGODB_SETTINGS
    client = pymongo.MongoClient(host=mongo_conf['host'], port=mongo_conf['port'])
    db = client[mongo_conf['db_name']]
    
    # 2. Migrate Students
    print("Migrating Students...")
    student_coll = db['students']
    # Optional: Clear existing data to avoid duplicates during this manual sync
    # student_coll.delete_many({}) 
    
    mysql_students = Student.objects.all()
    student_count = 0
    
    for s in mysql_students:
        # Check if exists to prevent duplicates
        if not student_coll.find_one({'register_number': s.register_number}):
            student_doc = {
                'mysql_id': s.pk, # Keep reference to MySQL ID
                'name': s.name,
                'email': s.email,
                'register_number': s.register_number,
                'course': s.course,
                'batch': s.batch,
                'department': s.department,
                'status': s.status,
                'created_at': s.created_at
            }
            student_coll.insert_one(student_doc)
            student_count += 1
            
    print(f" -> Synced {student_count} new students to MongoDB.")

    # 3. Migrate Achievements
    print("Migrating Achievements...")
    ach_coll = db['achievements']
    
    mysql_achievements = Achievement.objects.all()
    ach_count = 0
    
    for a in mysql_achievements:
        # Simple check based on title and student ID
        student_doc = student_coll.find_one({'mysql_id': a.student.pk})
        if student_doc:
            mongo_student_id = student_doc['_id']
            
            # Check uniqueness
            if not ach_coll.find_one({'title': a.title, 'student_id': mongo_student_id}):
                ach_doc = {
                    'mysql_id': a.pk,
                    'student_id': mongo_student_id, # Reference MongoDB _id
                    'student_name': a.student.name, # Denormalized field for easier querying
                    'title': a.title,
                    'description': a.description,
                    'category': a.category.name if a.category else None,
                    'date': str(a.date),
                    'status': a.status,
                    'created_at': a.created_at
                }
                ach_coll.insert_one(ach_doc)
                ach_count += 1

    print(f" -> Synced {ach_count} new achievements to MongoDB.")
    print("Migration Complete.")

if __name__ == '__main__':
    migrate_data()
