import tkinter as tk
from tkinter import ttk, messagebox
from tkinter import PhotoImage
import sqlite3


class ApplicationPrincipale:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestion des absences")
        self.root.geometry("1000x550")
        self.root.configure(bg="#263238")

        main_frame = tk.Frame(self.root, bg="#263238")
        main_frame.pack(expand=True)

        self.label_nom = tk.Label(main_frame, text="OFPPT", font=("Arial", 60, "bold"), bg="#263238", fg="#00bcd4")
        self.label_nom.grid(row=0, column=0, pady=(10, 20))
        self.animate_title()



        btn_style = {"width": 40, "font": ("Arial", 14, "bold"), "bd": 0, "relief": "flat"}

        btn_etudiants = tk.Button(main_frame, text="Infos d'étudiant", bg="#00838f", fg="white",
                                  command=self.ouvrir_etudiants, **btn_style)
        btn_etudiants.grid(row=2, column=0, pady=15)

        btn_absences = tk.Button(main_frame, text="Gestion d'absences", bg="#006064", fg="white",
                                 command=self.ouvrir_absences, **btn_style)
        btn_absences.grid(row=3, column=0, pady=5)

    def animate_title(self):
        def flash():
            current_color = self.label_nom.cget("fg")
            new_color = "#00acc1" if current_color == "#00bcd4" else "#00bcd4"
            self.label_nom.config(fg=new_color)
            self.root.after(600, flash)

        flash()

    def ouvrir_etudiants(self):
        self.root.withdraw()
        fenetre_etudiants = tk.Toplevel()
        InterfaceEtudiants(fenetre_etudiants, self.root)

    def ouvrir_absences(self):
        self.root.withdraw()
        fenetre_absences = tk.Toplevel()
        InterfaceAbsences(fenetre_absences, self.root)


class InterfaceEtudiants:
    def __init__(self, window, main_root):
        self.window = window
        self.main_root = main_root
        self.window.title("Infos d'étudiant")
        self.window.geometry("1000x550")
        self.window.configure(bg="#37474f")

        self.students = [
            {"id": 1, "nom": "Ali", "prenom": "Dali", "classe": "Dev102"},
            {"id": 2, "nom": "Sara", "prenom": "Belaatar", "classe": "Dev109"}
        ]

        top_frame = tk.Frame(self.window, bg="#37474f")
        top_frame.pack(fill="x", padx=10, pady=10)

        self.class_var = tk.StringVar()
        self.class_cb = ttk.Combobox(top_frame, textvariable=self.class_var, font=("Arial", 12), width=10)
        self.class_cb['values'] = ["Tous", "Dev102", "Dev109"]
        self.class_cb.current(0)
        self.class_cb.pack(side="left", padx=5)
        self.class_cb.bind("<<ComboboxSelected>>", self.filter_students)

        self.search_var = tk.StringVar()
        search_entry = tk.Entry(top_frame, textvariable=self.search_var, font=("Arial", 12))
        search_entry.pack(side="left", padx=5)
        search_entry.bind("<KeyRelease>", lambda e: self.search_student())

        form_frame = tk.Frame(self.window, bg="#455a64")
        form_frame.pack(side="left", fill="y", padx=10, pady=10)

        self.entries = {}
        for idx, field in enumerate(["ID", "Nom", "Prénom", "Classe"]):
            label = tk.Label(form_frame, text=field + ":", font=("Arial", 12), bg="#455a64", fg="white")
            label.grid(row=idx, column=0, sticky="w", padx=10, pady=5)
            entry = tk.Entry(form_frame, font=("Arial", 12))
            entry.grid(row=idx, column=1, padx=10, pady=5)
            self.entries[field.lower()] = entry

        btn_frame = tk.Frame(form_frame, bg="#455a64")
        btn_frame.grid(row=5, column=0, columnspan=2, pady=10)

        tk.Button(btn_frame, text="Ajouter", font=("Arial", 12), bg="#009688", fg="white",
                  command=self.add_student).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Modifier", font=("Arial", 12), bg="#00796b", fg="white",
                  command=self.update_student).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Supprimer", font=("Arial", 12), bg="#004d40", fg="white",
                  command=self.delete_student).pack(side="left", padx=5)

        self.tree = ttk.Treeview(self.window, columns=("id", "nom", "prenom", "classe"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col.capitalize())
        self.tree.pack(side="right", fill="both", expand=True, padx=10, pady=10)
        self.tree.bind("<<TreeviewSelect>>", self.on_tree_select)

        tk.Button(self.window, text="⏪ Retour", font=("Arial", 12), bg="#263238", fg="white",
                  command=self.retour).place(x=10, y=500)

        self.load_students()

    def load_students(self):
        self.tree.delete(*self.tree.get_children())
        for student in self.students:
            self.tree.insert("", "end", values=(student["id"], student["nom"], student["prenom"], student["classe"]))

    def filter_students(self, event=None):
        selected_class = self.class_var.get()
        self.tree.delete(*self.tree.get_children())
        for student in self.students:
            if selected_class == "Tous" or student["classe"] == selected_class:
                self.tree.insert("", "end", values=(student["id"], student["nom"], student["prenom"], student["classe"]))

    def search_student(self):
        query = self.search_var.get().lower()
        self.tree.delete(*self.tree.get_children())
        for student in self.students:
            if query in student["nom"].lower():
                self.tree.insert("", "end", values=(student["id"], student["nom"], student["prenom"], student["classe"]))

    def add_student(self):
        nom = self.entries["nom"].get()
        prenom = self.entries["prénom"].get()
        classe = self.entries["classe"].get()
        if nom and prenom and classe:
            new_id = max([s["id"] for s in self.students] + [0]) + 1
            self.students.append({"id": new_id, "nom": nom, "prenom": prenom, "classe": classe})
            self.load_students()
            self.clear_form()

    def update_student(self):
        selected = self.tree.selection()
        if not selected:
            return
        index = self.tree.index(selected[0])
        student = self.students[index]
        student["nom"] = self.entries["nom"].get()
        student["prenom"] = self.entries["prénom"].get()
        student["classe"] = self.entries["classe"].get()
        self.load_students()

    def delete_student(self):
        selected = self.tree.selection()
        if not selected:
            return
        index = self.tree.index(selected[0])
        del self.students[index]
        self.load_students()

    def clear_form(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)

    def on_tree_select(self, event):
        selected = self.tree.selection()
        if selected:
            values = self.tree.item(selected[0])["values"]
            self.entries["id"].delete(0, tk.END)
            self.entries["id"].insert(0, values[0])
            self.entries["nom"].delete(0, tk.END)
            self.entries["nom"].insert(0, values[1])
            self.entries["prénom"].delete(0, tk.END)
            self.entries["prénom"].insert(0, values[2])
            self.entries["classe"].delete(0, tk.END)
            self.entries["classe"].insert(0, values[3])

    def retour(self):
        self.window.destroy()
        self.main_root.deiconify()


class InterfaceAbsences:
    def __init__(self, window, main_root):
        self.window = window
        self.main_root = main_root
        self.window.title("Gestion des Absences")
        self.window.geometry("800x550")
        self.window.configure(bg="#37474f")

        self.create_database()

        self.tree = ttk.Treeview(self.window, columns=("ID", "Nom", "Date d'absence", "Motif", "Statut"), show="headings")
        self.tree.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)

        self.form_frame = tk.Frame(self.window, bg="#455a64")
        self.form_frame.grid(row=0, column=0, padx=10, pady=10, sticky="ns")

        self.entries = {}
        for idx, field in enumerate(["ID", "Nom", "Date d'absence", "Motif", "Statut"]):
            label = tk.Label(self.form_frame, text=field + ":", font=("Arial", 12), bg="#455a64", fg="white")
            label.grid(row=idx, column=0, sticky="w", padx=10, pady=5)
            entry = tk.Entry(self.form_frame, font=("Arial", 12))
            entry.grid(row=idx, column=1, padx=10, pady=5)
            self.entries[field.lower()] = entry

        btn_frame = tk.Frame(self.form_frame, bg="#455a64")
        btn_frame.grid(row=5, column=0, columnspan=2, pady=10)

        tk.Button(btn_frame, text="Ajouter", font=("Arial", 12), bg="#009688", fg="white",
                  command=self.add_absence).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Modifier", font=("Arial", 12), bg="#00796b", fg="white",
                  command=self.update_absence).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Supprimer", font=("Arial", 12), bg="#004d40", fg="white",
                  command=self.delete_absence).pack(side="left", padx=5)

        tk.Button(self.window, text="⏪ Retour", font=("Arial", 12), bg="#263238", fg="white",
                  command=self.retour).place(x=10, y=500)

        self.load_absences()

    def create_database(self):
        conn = sqlite3.connect('attendance_system.db')
        cursor = conn.cursor()
        cursor.execute('''CREATE TABLE IF NOT EXISTS Absences (
            absence_id INTEGER PRIMARY KEY,
            student_name TEXT,
            absence_date TEXT NOT NULL,
            motif TEXT,
            statut TEXT
        )''')
        conn.commit()
        conn.close()

    def load_absences(self):
        self.tree.delete(*self.tree.get_children())
        absences = self.fetch_absences()
        for absence in absences:
            self.tree.insert("", "end", values=(absence[0], absence[1], absence[2], absence[3], absence[4]))

    def fetch_absences(self):
        conn = sqlite3.connect('attendance_system.db')
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Absences")
        absences = cursor.fetchall()
        conn.close()
        return absences

    def add_absence(self):
        student_name = self.entries["nom"].get()
        absence_date = self.entries["date d'absence"].get()
        motif = self.entries["motif"].get()
        statut = self.entries["statut"].get()
        if student_name and absence_date and motif and statut:
            conn = sqlite3.connect('attendance_system.db')
            cursor = conn.cursor()
            cursor.execute('''INSERT INTO Absences (student_name, absence_date, motif, statut) 
                              VALUES (?, ?, ?, ?)''', (student_name, absence_date, motif, statut))
            conn.commit()
            conn.close()
            self.load_absences()
            self.clear_form()

    def update_absence(self):
        selected = self.tree.selection()
        if not selected:
            return
        absence_id = self.tree.item(selected[0])["values"][0]
        student_name = self.entries["nom"].get()
        absence_date = self.entries["date d'absence"].get()
        motif = self.entries["motif"].get()
        statut = self.entries["statut"].get()

        conn = sqlite3.connect('attendance_system.db')
        cursor = conn.cursor()
        cursor.execute('''UPDATE Absences SET student_name = ?, absence_date = ?, motif = ?, statut = ?
                          WHERE absence_id = ?''', (student_name, absence_date, motif, statut, absence_id))
        conn.commit()
        conn.close()
        self.load_absences()

    def delete_absence(self):
        selected = self.tree.selection()
        if not selected:
            return
        absence_id = self.tree.item(selected[0])["values"][0]
        conn = sqlite3.connect('attendance_system.db')
        cursor = conn.cursor()
        cursor.execute('''DELETE FROM Absences WHERE absence_id = ?''', (absence_id,))
        conn.commit()
        conn.close()
        self.load_absences()

    def clear_form(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)

    def retour(self):
        self.window.destroy()
        self.main_root.deiconify()


if __name__ == "__main__":
    root = tk.Tk()
    app = ApplicationPrincipale(root)
    root.mainloop()
