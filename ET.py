import tkinter as tk
from tkinter import ttk, messagebox

# بيانات تجريبية
students = [
    {"id": 1, "name": "Ali", "class": "A", "absence": 2},
    {"id": 2, "name": "Sara", "class": "B", "absence": 0},
    {"id": 3, "name": "Youssef", "class": "A", "absence": 1},
]

class StudentApp:
    def __init__(self, root):
        self.root = root
        self.root.title("إدارة الطلاب")
        self.root.geometry("900x500")

        # --- القسم العلوي ---
        top_frame = tk.Frame(root)
        top_frame.pack(fill="x", pady=5)

        # اختيار القسم
        self.class_var = tk.StringVar()
        self.class_cb = ttk.Combobox(top_frame, textvariable=self.class_var)
        self.class_cb['values'] = ["الكل", "A", "B"]
        self.class_cb.current(0)
        self.class_cb.pack(side="left", padx=5)
        self.class_cb.bind("<<ComboboxSelected>>", self.filter_students)

        # البحث بالاسم
        self.search_var = tk.StringVar()
        tk.Entry(top_frame, textvariable=self.search_var).pack(side="left", padx=5)
        tk.Button(top_frame, text="بحث", command=self.search_student).pack(side="left", padx=5)

        # --- الجهة اليسرى: فورميلير ---
        form_frame = tk.Frame(root)
        form_frame.pack(side="left", fill="y", padx=10)

        tk.Label(form_frame, text="الاسم:").pack()
        self.name_entry = tk.Entry(form_frame)
        self.name_entry.pack()

        tk.Label(form_frame, text="القسم:").pack()
        self.class_entry = tk.Entry(form_frame)
        self.class_entry.pack()

        tk.Label(form_frame, text="عدد الغيابات:").pack()
        self.absence_entry = tk.Entry(form_frame)
        self.absence_entry.pack()

        tk.Button(form_frame, text="إضافة", command=self.add_student).pack(pady=5)
        tk.Button(form_frame, text="تعديل", command=self.update_student).pack(pady=5)
        tk.Button(form_frame, text="حذف", command=self.delete_student).pack(pady=5)

        # --- الجدول ---
        self.tree = ttk.Treeview(root, columns=("id", "name", "class", "absence"), show="headings")
        self.tree.heading("id", text="رقم")
        self.tree.heading("name", text="الاسم")
        self.tree.heading("class", text="القسم")
        self.tree.heading("absence", text="الغيابات")

        self.tree.pack(side="right", fill="both", expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.on_tree_select)

        self.load_students()

    def load_students(self):
        self.tree.delete(*self.tree.get_children())
        for student in students:
            self.tree.insert("", "end", values=(student["id"], student["name"], student["class"], student["absence"]))

    def filter_students(self, event=None):
        selected_class = self.class_var.get()
        self.tree.delete(*self.tree.get_children())
        for student in students:
            if selected_class == "الكل" or student["class"] == selected_class:
                self.tree.insert("", "end", values=(student["id"], student["name"], student["class"], student["absence"]))

    def search_student(self):
        query = self.search_var.get().lower()
        self.tree.delete(*self.tree.get_children())
        for student in students:
            if query in student["name"].lower():
                self.tree.insert("", "end", values=(student["id"], student["name"], student["class"], student["absence"]))

    def add_student(self):
        name = self.name_entry.get()
        class_ = self.class_entry.get()
        absence = self.absence_entry.get()
        if name and class_ and absence.isdigit():
            new_id = max(s["id"] for s in students) + 1 if students else 1
            students.append({"id": new_id, "name": name, "class": class_, "absence": int(absence)})
            self.load_students()
            self.clear_form()
        else:
            messagebox.showerror("خطأ", "المرجو ملء جميع الحقول بشكل صحيح")

    def update_student(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("تحذير", "المرجو اختيار طالب لتعديله")
            return
        index = self.tree.index(selected[0])
        student = students[index]
        name = self.name_entry.get()
        class_ = self.class_entry.get()
        absence = self.absence_entry.get()
        if name and class_ and absence.isdigit():
            student["name"] = name
            student["class"] = class_
            student["absence"] = int(absence)
            self.load_students()
            self.clear_form()
        else:
            messagebox.showerror("خطأ", "المرجو ملء جميع الحقول بشكل صحيح")

    def delete_student(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("تحذير", "المرجو اختيار طالب لحذفه")
            return
        index = self.tree.index(selected[0])
        del students[index]
        self.load_students()
        self.clear_form()

    def on_tree_select(self, event):
        selected = self.tree.selection()
        if selected:
            values = self.tree.item(selected[0])["values"]
            self.name_entry.delete(0, tk.END)
            self.name_entry.insert(0, values[1])
            self.class_entry.delete(0, tk.END)
            self.class_entry.insert(0, values[2])
            self.absence_entry.delete(0, tk.END)
            self.absence_entry.insert(0, values[3])

    def clear_form(self):
        self.name_entry.delete(0, tk.END)
        self.class_entry.delete(0, tk.END)
        self.absence_entry.delete(0, tk.END)

# تشغيل التطبيق
root = tk.Tk()
app = StudentApp(root)
root.mainloop()
