import sqlite3
import os

# Get the current directory (where this script is located)
current_dir = os.path.dirname(os.path.abspath(__file__))
print(f"Current directory: {current_dir}")

# Set the database file path
db_path = os.path.join(current_dir, 'student_module.db')
print(f"Database path: {db_path}")

# Check if the database already exists and delete it if it does
if os.path.exists(db_path):
    print(f"Database already exists at {db_path}. Deleting it.")
    os.remove(db_path)
    print(f"Database deleted.")

# Connect to the database (this will create it if it doesn't exist)
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Create tables
cursor.executescript('''
CREATE TABLE IF NOT EXISTS Student (
    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name VARCHAR(50) NOT NULL,
    family_name VARCHAR(50) NOT NULL,
    dob DATE NOT NULL
);

CREATE TABLE IF NOT EXISTS Module (
    module_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(50) NOT NULL
);

CREATE TABLE IF NOT EXISTS Attempt (
    attempt_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    module_id INTEGER NOT NULL,
    date_attempted DATE NOT NULL,
    grade VARCHAR(1) NOT NULL,
    FOREIGN KEY (student_id) REFERENCES Student(student_id),
    FOREIGN KEY (module_id) REFERENCES Module(module_id)
);
''')

# Insert sample data
cursor.executescript('''
INSERT INTO Student (first_name, family_name, dob) VALUES 
('Andy', 'Kranji', '1996-02-07'),
('Ben', 'Twins', '1998-06-08'),
('Rancor', 'Micro', '1994-01-02');

INSERT INTO Module (name) VALUES 
('Math'),
('Chemistry'),
('History'),
('Computing');

INSERT INTO Attempt (student_id, module_id, date_attempted, grade) VALUES 
(1, 1, '2014-09-07','A'),
(1, 2, '2016-02-14','C'),
(2, 1, '2012-11-09','B');
''')

# Commit changes and close connection
conn.commit()
conn.close()

print(f"Database created and populated successfully at {db_path}")

# Verify the file exists after operations
if os.path.exists(db_path):
    print(f"Confirmed: Database file exists at {db_path}")
    print(f"File size: {os.path.getsize(db_path)} bytes")
else:
    print(f"Warning: Database file not found at {db_path}")
