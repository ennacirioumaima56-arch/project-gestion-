import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from ttkthemes import ThemedTk

class EtudiantWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Infos d'étudiant")
        self.root.geometry("1000x600")

        self.create_database()

        self.nom_var = tk.StringVar()
        self.prenom_var = tk.StringVar()
        self.classe_var = tk.StringVar()
        self.search_var = tk.StringVar()

        self.setup_ui()
        self.load_students()

    def create_database(self):
        conn = sqlite3.connect("attendance_system.db")
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS Etudiants (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT,
                prenom TEXT,
                classe TEXT
            )
        ''')
        conn.commit()
        conn.close()

    def setup_ui(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background="#2e2e2e", foreground="white", fieldbackground="#2e2e2e")
        style.configure("TCombobox", fieldbackground="#2e2e2e", background="#2e2e2e", foreground="white")

        left_frame = tk.Frame(self.root, bg="#1e1e1e")
        left_frame.place(x=0, y=0, relwidth=0.3, relheight=1)

        tk.Label(left_frame, text="Nom", bg="#1e1e1e", fg="white").grid(row=0, column=0, padx=10, pady=10, sticky="w")
        tk.Entry(left_frame, textvariable=self.nom_var).grid(row=0, column=1, padx=10, pady=10)

        tk.Label(left_frame, text="Prénom", bg="#1e1e1e", fg="white").grid(row=1, column=0, padx=10, pady=10, sticky="w")
        tk.Entry(left_frame, textvariable=self.prenom_var).grid(row=1, column=1, padx=10, pady=10)

        tk.Label(left_frame, text="Classe", bg="#1e1e1e", fg="white").grid(row=2, column=0, padx=10, pady=10, sticky="w")
        tk.Entry(left_frame, textvariable=self.classe_var).grid(row=2, column=1, padx=10, pady=10)

        ttk.Button(left_frame, text="Ajouter", command=self.ajouter_etudiant).grid(row=3, column=0, columnspan=2, pady=10)
        ttk.Button(left_frame, text="Modifier", command=self.modifier_etudiant).grid(row=4, column=0, columnspan=2, pady=10)
        ttk.Button(left_frame, text="Supprimer", command=self.supprimer_etudiant).grid(row=5, column=0, columnspan=2, pady=10)

        tk.Label(left_frame, text="Recherche", bg="#1e1e1e", fg="white").grid(row=6, column=0, padx=10, pady=10, sticky="w")
        tk.Entry(left_frame, textvariable=self.search_var).grid(row=6, column=1, padx=10, pady=10)
        ttk.Button(left_frame, text="Rechercher", command=self.rechercher_etudiant).grid(row=7, column=0, columnspan=2, pady=10)

        right_frame = tk.Frame(self.root)
        right_frame.place(relx=0.3, rely=0, relwidth=0.7, relheight=1)

        self.tree = ttk.Treeview(right_frame, columns=("id", "nom", "prenom", "classe"), show="headings")
        self.tree.heading("id", text="ID")
        self.tree.heading("nom", text="Nom")
        self.tree.heading("prenom", text="Prénom")
        self.tree.heading("classe", text="Classe")
        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<ButtonRelease-1>", self.on_tree_select)

    def load_students(self):
        self.tree.delete(*self.tree.get_children())
        conn = sqlite3.connect("attendance_system.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Etudiants")
        students = cursor.fetchall()
        conn.close()
        for student in students:
            self.tree.insert("", "end", values=student)

    def ajouter_etudiant(self):
        nom = self.nom_var.get()
        prenom = self.prenom_var.get()
        classe = self.classe_var.get()
        if nom and prenom and classe:
            conn = sqlite3.connect("attendance_system.db")
            cursor = conn.cursor()
            cursor.execute("INSERT INTO Etudiants (nom, prenom, classe) VALUES (?, ?, ?)", (nom, prenom, classe))
            conn.commit()
            conn.close()
            self.load_students()
            self.clear_form()

    def modifier_etudiant(self):
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected)
            student_id = item['values'][0]
            nom = self.nom_var.get()
            prenom = self.prenom_var.get()
            classe = self.classe_var.get()
            conn = sqlite3.connect("attendance_system.db")
            cursor = conn.cursor()
            cursor.execute("UPDATE Etudiants SET nom=?, prenom=?, classe=? WHERE id=?", (nom, prenom, classe, student_id))
            conn.commit()
            conn.close()
            self.load_students()
            self.clear_form()

    def supprimer_etudiant(self):
        selected = self.tree.selection()
        if selected:
            confirm = messagebox.askyesno("Confirmation", "Voulez-vous vraiment supprimer cet étudiant ?")
            if confirm:
                item = self.tree.item(selected)
                student_id = item['values'][0]
                conn = sqlite3.connect("attendance_system.db")
                cursor = conn.cursor()
                cursor.execute("DELETE FROM Etudiants WHERE id=?", (student_id,))
                conn.commit()
                conn.close()
                self.load_students()
                self.clear_form()

    def rechercher_etudiant(self):
        recherche = self.search_var.get()
        self.tree.delete(*self.tree.get_children())
        conn = sqlite3.connect("attendance_system.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Etudiants WHERE nom LIKE ? OR prenom LIKE ? OR classe LIKE ?",
                       (f"%{recherche}%", f"%{recherche}%", f"%{recherche}%"))
        results = cursor.fetchall()
        conn.close()
        for student in results:
            self.tree.insert("", "end", values=student)

    def on_tree_select(self, event):
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected)
            self.nom_var.set(item['values'][1])
            self.prenom_var.set(item['values'][2])
            self.classe_var.set(item['values'][3])

    def clear_form(self):
        self.nom_var.set("")
        self.prenom_var.set("")
        self.classe_var.set("")

if __name__ == '__main__':
    root = ThemedTk(theme="black")
    app = EtudiantWindow(root)
    root.mainloop()
