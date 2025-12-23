import sqlite3
from datetime import datetime

def create_database():
    """Create the SQLite database and tables if they don't exist"""
    conn = sqlite3.connect('absence_management.db')
    cursor = conn.cursor()
    
    # Create students table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nom TEXT NOT NULL,
        prenom TEXT NOT NULL,
        age INTEGER,
        classe TEXT NOT NULL
    )
    ''')
    
    # Create absences table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS absences (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER NOT NULL,
        date_absence TEXT NOT NULL,
        motif TEXT,
        statut TEXT,
        FOREIGN KEY (student_id) REFERENCES students (id)
    )
    ''')
    
    # Insert sample data if the tables are empty
    cursor.execute("SELECT COUNT(*) FROM students")
    if cursor.fetchone()[0] == 0:
        # Insert sample students
        sample_students = [
            (1, 'Ali', 'Monir', 19, 'dev102'),
            (2, 'Laila', 'Katif', 20, 'dev102'),
            (3, 'Rayane', 'Aime', 21, 'dev102'),
            (4, 'Meryam', 'Ichrak', 18, 'dev102')
        ]
        cursor.executemany('''
        INSERT INTO students (id, nom, prenom, age, classe)
        VALUES (?, ?, ?, ?, ?)
        ''', sample_students)
        
        # Insert sample absences
        sample_absences = [
            (1, 1, '2023-01-15', '', ''),
            (2, 2, '2023-01-25', 'maladie', 'justifiée')
        ]
        cursor.executemany('''
        INSERT INTO absences (id, student_id, date_absence, motif, statut)
        VALUES (?, ?, ?, ?, ?)
        ''', sample_absences)
    
    conn.commit()
    conn.close()

def get_students(classe=None):
    """Get all students, optionally filtered by class"""
    conn = sqlite3.connect('absence_management.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    if classe and classe != "":
        cursor.execute("SELECT * FROM students WHERE classe = ? ORDER BY id", (classe,))
    else:
        cursor.execute("SELECT * FROM students ORDER BY id")
    
    students = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return students

def get_student_by_id(student_id):
    """Get a student by ID"""
    conn = sqlite3.connect('absence_management.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
    student = cursor.fetchone()
    
    if student:
        student = dict(student)
    
    conn.close()
    return student

def add_student(nom, prenom, age, classe):
    """Add a new student"""
    conn = sqlite3.connect('absence_management.db')
    cursor = conn.cursor()
    
    cursor.execute('''
    INSERT INTO students (nom, prenom, age, classe)
    VALUES (?, ?, ?, ?)
    ''', (nom, prenom, age, classe))
    
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return new_id

def update_student(student_id, nom, prenom, age, classe):
    """Update a student's information"""
    conn = sqlite3.connect('absence_management.db')
    cursor = conn.cursor()
    
    cursor.execute('''
    UPDATE students
    SET nom = ?, prenom = ?, age = ?, classe = ?
    WHERE id = ?
    ''', (nom, prenom, age, classe, student_id))
    
    conn.commit()
    conn.close()
    return cursor.rowcount > 0

def delete_student(student_id):
    """Delete a student"""
    conn = sqlite3.connect('absence_management.db')
    cursor = conn.cursor()
    
    # First delete related absences
    cursor.execute("DELETE FROM absences WHERE student_id = ?", (student_id,))
    
    # Then delete the student
    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
    
    conn.commit()
    conn.close()
    return cursor.rowcount > 0

def get_absences(classe=None):
    """Get all absences with student information, optionally filtered by class"""
    conn = sqlite3.connect('absence_management.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    if classe and classe != "":
        cursor.execute('''
        SELECT a.id, a.student_id, s.nom, s.prenom, a.date_absence, a.motif, a.statut, s.classe
        FROM absences a
        JOIN students s ON a.student_id = s.id
        WHERE s.classe = ?
        ORDER BY a.id
        ''', (classe,))
    else:
        cursor.execute('''
        SELECT a.id, a.student_id, s.nom, s.prenom, a.date_absence, a.motif, a.statut, s.classe
        FROM absences a
        JOIN students s ON a.student_id = s.id
        ORDER BY a.id
        ''')
    
    absences = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return absences

def add_absence(student_id, date_absence, motif, statut):
    """Add a new absence"""
    conn = sqlite3.connect('absence_management.db')
    cursor = conn.cursor()
    
    cursor.execute('''
    INSERT INTO absences (student_id, date_absence, motif, statut)
    VALUES (?, ?, ?, ?)
    ''', (student_id, date_absence, motif, statut))
    
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return new_id

def update_absence(absence_id, date_absence, motif, statut):
    """Update an absence"""
    conn = sqlite3.connect('absence_management.db')
    cursor = conn.cursor()
    
    cursor.execute('''
    UPDATE absences
    SET date_absence = ?, motif = ?, statut = ?
    WHERE id = ?
    ''', (date_absence, motif, statut, absence_id))
    
    conn.commit()
    conn.close()
    return cursor.rowcount > 0

def delete_absence(absence_id):
    """Delete an absence"""
    conn = sqlite3.connect('absence_management.db')
    cursor = conn.cursor()
    
    cursor.execute("DELETE FROM absences WHERE id = ?", (absence_id,))
    
    conn.commit()
    conn.close()
    return cursor.rowcount > 0

def get_classes():
    """Get all unique classes"""
    conn = sqlite3.connect('absence_management.db')
    cursor = conn.cursor()
    
    cursor.execute("SELECT DISTINCT classe FROM students ORDER BY classe")
    
    classes = [row[0] for row in cursor.fetchall()]
    conn.close()
    return classes
