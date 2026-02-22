import MySQLdb

try:
    # Connect to MySQL server (without DB)
    db = MySQLdb.connect(host="localhost", user="root", passwd="Arnab100#", port=3306)
    cursor = db.cursor()
    
    # Create DB
    cursor.execute("CREATE DATABASE IF NOT EXISTS studentsDB CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;")
    print("Database 'studentsDB' created successfully (or already existed).")
    
    db.close()
except Exception as e:
    print(f"Error creating database: {e}")
