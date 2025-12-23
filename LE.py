import tkinter as tk
from tkinter import ttk
import sqlite3


# إنشاء قاعدة البيانات و الجداول
def create_database():
    conn = sqlite3.connect('attendance_system.db')
    cursor = conn.cursor()

    # إنشاء جدول الطلاب
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Students (
        student_id INTEGER PRIMARY KEY,
        first_name TEXT NOT NULL,
        last_name TEXT NOT NULL,
        department TEXT,
        email TEXT,
        phone TEXT,
        photo_path TEXT
    )''')

    # إنشاء جدول الغيابات
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Absences (
        absence_id INTEGER PRIMARY KEY,
        student_id INTEGER,
        date TEXT NOT NULL,
        reason TEXT,
        motive TEXT,  -- إضافة سبب الغياب (الموتيف)
        FOREIGN KEY (student_id) REFERENCES Students(student_id)
    )''')

    conn.commit()
    conn.close()


# إدخال بيانات عينة في قاعدة البيانات
def insert_sample_data():
    conn = sqlite3.connect('attendance_system.db')
    cursor = conn.cursor()

    # إضافة طالب
    student_data = {
        'first_name': 'Ahmed',
        'last_name': 'Ali',
        'department': 'Computer Science',
        'email': 'ahmed.ali@example.com',
        'phone': '123456789',
        'photo_path': '/images/ahmed.jpg'
    }

    cursor.execute('''
        INSERT INTO Students (first_name, last_name, department, email, phone, photo_path)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (
        student_data['first_name'],
        student_data['last_name'],
        student_data['department'],
        student_data['email'],
        student_data['phone'],
        student_data['photo_path']
    ))

    # إضافة غياب مع موتيف
    absence_data = {
        'student_id': 1,
        'date': '2025-04-25',
        'reason': 'Sick leave',
        'motive': 'Flu'
    }

    cursor.execute('''
        INSERT INTO Absences (student_id, date, reason, motive)
        VALUES (?, ?, ?, ?)
    ''', (
        absence_data['student_id'],
        absence_data['date'],
        absence_data['reason'],
        absence_data['motive']
    ))

    conn.commit()
    conn.close()


# جلب الغيابات مع معلومات الطلاب
def fetch_absences_with_info():
    conn = sqlite3.connect('attendance_system.db')
    cursor = conn.cursor()
    cursor.execute('''
        SELECT Absences.absence_id, Students.first_name, Students.last_name, Absences.date, Absences.reason, Absences.motive
        FROM Absences
        JOIN Students ON Absences.student_id = Students.student_id
    ''')
    absences = cursor.fetchall()
    conn.close()
    return absences


# جلب الطلاب
def fetch_students():
    conn = sqlite3.connect('attendance_system.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Students")
    students = cursor.fetchall()
    conn.close()
    return students


# عرض الغيابات مع المعلومات
def show_absences_with_info():
    absences = fetch_absences_with_info()
    for row in absences:
        tree.insert("", "end", values=(row[0], row[1], row[2], row[3], row[4], row[5]))


# عرض الطلاب
def show_students():
    students = fetch_students()
    for row in students:
        tree.insert("", "end", values=(row[0], row[1], row[2], row[3], row[4], row[5]))


# نافذة لتغيير المحتوى حسب النقر
def show_window(window_type):
    # إخفاء النوافذ الأخرى
    for widget in root.winfo_children():
        widget.destroy()

    if window_type == "absences":
        show_absences_with_info()  # عرض بيانات الغيابات
    elif window_type == "students":
        show_students()  # عرض بيانات الطلاب


# إعداد نافذة Tkinter الرئيسية
root = tk.Tk()
root.title("Système de Gestion")

# إنشاء الأزرار للتنقل بين النوافذ
btn_absences = tk.Button(root, text="Gestion des Absences", command=lambda: show_window("absences"))
btn_absences.pack()

btn_students = tk.Button(root, text="Gestion d'Étudiant", command=lambda: show_window("students"))
btn_students.pack()

# إنشاء الجدول لعرض البيانات
columns = ("ID", "First Name", "Last Name", "Date/Dept", "Reason", "Motive")
tree = ttk.Treeview(root, columns=columns, show="headings")
tree.pack()

# إعداد الأعمدة في الجدول
for col in columns:
    tree.heading(col, text=col)

# إعداد قاعدة البيانات وادخال البيانات
create_database()
insert_sample_data()

root.mainloop()
