import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3


class StudentInfoWindow:
    def __init__(self, master, retour_callback):
        self.master = master
        self.retour_callback = retour_callback
        self.master.title("Infos d'Étudiant")
        self.master.configure(bg="#1c1c1c")
        self.master.geometry("1100x650")

        self.db_connection = sqlite3.connect("etudiants.db")
        self.db_cursor = self.db_connection.cursor()
        self.create_table()

        self.setup_styles()
        self.setup_widgets()
        self.load_students()

    def create_table(self):
        self.db_cursor.execute("""
            CREATE TABLE IF NOT EXISTS etudiants (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                prenom TEXT NOT NULL,
                email TEXT NOT NULL,
                section TEXT NOT NULL,
                date_naissance DATE NOT NULL
            )
        """)
        self.db_connection.commit()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure("Treeview",
                        background="#2e2e2e",
                        foreground="white",
                        fieldbackground="#2e2e2e",
                        bordercolor="#555",
                        borderwidth=1,
                        rowheight=28,
                        font=("Segoe UI", 10))
        style.map("Treeview", background=[("selected", "#444")])

        style.configure("TCombobox",
                        fieldbackground="#2e2e2e",
                        background="#2e2e2e",
                        foreground="white",
                        bordercolor="#555")

        style.configure("TButton",
                        background="#3a3a3a",
                        foreground="white",
                        font=("Segoe UI", 10, "bold"),
                        borderwidth=1)

        style.map("TButton",
                  background=[("active", "#505050")])

    def setup_widgets(self):
        # Frame Gauche
        left_frame = tk.Frame(self.master, bg="#1c1c1c")
        left_frame.grid(row=0, column=0, sticky="nsw", padx=20, pady=190)

        title_label = tk.Label(left_frame, text="Formulaire Étudiant", fg="white", bg="#1c1c1c",
                               font=("Segoe UI", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))

        # Nom
        tk.Label(left_frame, text="Nom", fg="white", bg="#1c1c1c", font=("Segoe UI", 10)).grid(row=1, column=0, sticky="w")
        self.nom_entry = tk.Entry(left_frame, bg="#2e2e2e", fg="white", insertbackground="white")
        self.nom_entry.grid(row=1, column=1, pady=5)

        # Prénom
        tk.Label(left_frame, text="Prénom", fg="white", bg="#1c1c1c", font=("Segoe UI", 10)).grid(row=2, column=0, sticky="w")
        self.prenom_entry = tk.Entry(left_frame, bg="#2e2e2e", fg="white", insertbackground="white")
        self.prenom_entry.grid(row=2, column=1, pady=5)

        # Email
        tk.Label(left_frame, text="Email", fg="white", bg="#1c1c1c", font=("Segoe UI", 10)).grid(row=3, column=0, sticky="w")
        self.email_entry = tk.Entry(left_frame, bg="#2e2e2e", fg="white", insertbackground="white")
        self.email_entry.grid(row=3, column=1, pady=5)

        # Section
        tk.Label(left_frame, text="Section", fg="white", bg="#1c1c1c", font=("Segoe UI", 10)).grid(row=4, column=0, sticky="w")
        self.section_entry = tk.Entry(left_frame, bg="#2e2e2e", fg="white", insertbackground="white")
        self.section_entry.grid(row=4, column=1, pady=5)

        # Date de naissance
        tk.Label(left_frame, text="Date de naissance", fg="white", bg="#1c1c1c", font=("Segoe UI", 10)).grid(row=5, column=0, sticky="w")
        self.dob_entry = tk.Entry(left_frame, bg="#2e2e2e", fg="white", insertbackground="white")
        self.dob_entry.grid(row=5, column=1, pady=5)

        # Buttons
        btn_frame = tk.Frame(left_frame, bg="#1c1c1c")
        btn_frame.grid(row=6, column=0, columnspan=2, pady=20)

        ttk.Button(btn_frame, text="Ajouter", command=self.ajouter_etudiant).grid(row=0, column=0, padx=5)
        ttk.Button(btn_frame, text="Modifier", command=self.modifier_etudiant).grid(row=0, column=1, padx=5)
        ttk.Button(btn_frame, text="Supprimer", command=self.supprimer_etudiant).grid(row=0, column=2, padx=5)
        ttk.Button(btn_frame, text="← Retour", command=self.retour).grid(row=1, column=0, columnspan=3, pady=10)

        # Frame Droite
        right_frame = tk.Frame(self.master, bg="#1c1c1c")
        right_frame.grid(row=0, column=1, sticky="nsew", padx=10, pady=20)

        # Search
        search_frame = tk.Frame(right_frame, bg="#1c1c1c")
        search_frame.grid(row=0, column=0, sticky="ew", pady=(0, 10))

        tk.Label(search_frame, text="Rechercher", fg="white", bg="#1c1c1c").grid(row=1, column=0, sticky="w", padx=(10, 0))
        self.search_entry = tk.Entry(search_frame, bg="#2e2e2e", fg="white", insertbackground="white")
        self.search_entry.grid(row=1, column=1, padx=5)
        self.search_entry.bind("<KeyRelease>", lambda event: self.search_student())

        # Table
        self.tree = ttk.Treeview(right_frame, columns=("ID", "Nom", "Prénom", "Email", "Section", "Date de naissance"), show="headings")
        for col in ("ID", "Nom", "Prénom", "Email", "Section", "Date de naissance"):
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor="center")
        self.tree.grid(row=1, column=0, sticky="nsew")
        self.tree.bind("<<TreeviewSelect>>", self.on_tree_select)

        # Scrollbar
        scrollbar = ttk.Scrollbar(right_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.grid(row=1, column=1, sticky="ns")

        self.master.grid_rowconfigure(0, weight=1)
        self.master.grid_columnconfigure(1, weight=1)
        right_frame.grid_rowconfigure(1, weight=1)
        right_frame.grid_columnconfigure(0, weight=1)

    def ajouter_etudiant(self):
        nom = self.nom_entry.get()
        prenom = self.prenom_entry.get()
        email = self.email_entry.get()
        section = self.section_entry.get()
        dob = self.dob_entry.get()

        if nom and prenom and email and section and dob:
            self.db_cursor.execute(
                "INSERT INTO etudiants (nom, prenom, email, section, date_naissance) VALUES (?, ?, ?, ?, ?)",
                (nom, prenom, email, section, dob)
            )
            self.db_connection.commit()
            self.load_students()
            self.clear_form()
        else:
            messagebox.showwarning("Attention", "Veuillez remplir tous les champs.")

    def modifier_etudiant(self):
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected[0])
            etudiant_id = item["values"][0]

            nom = self.nom_entry.get()
            prenom = self.prenom_entry.get()
            email = self.email_entry.get()
            section = self.section_entry.get()
            dob = self.dob_entry.get()

            if nom and prenom and email and section and dob:
                self.db_cursor.execute(
                    "UPDATE etudiants SET nom=?, prenom=?, email=?, section=?, date_naissance=? WHERE id=?",
                    (nom, prenom, email, section, dob, etudiant_id)
                )
                self.db_connection.commit()
                self.load_students()
                self.clear_form()

    def supprimer_etudiant(self):
        selected = self.tree.selection()
        if selected:
            if messagebox.askyesno("Confirmation", "Voulez-vous vraiment supprimer cet étudiant ?"):
                item = self.tree.item(selected[0])
                etudiant_id = item["values"][0]
                self.db_cursor.execute("DELETE FROM etudiants WHERE id=?", (etudiant_id,))
                self.db_connection.commit()
                self.load_students()
                self.clear_form()

    def load_students(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.db_cursor.execute("SELECT * FROM etudiants")
        for row in self.db_cursor.fetchall():
            self.tree.insert("", "end", values=row)

    def search_student(self):
        query = self.search_entry.get().lower()

        for item in self.tree.get_children():
            self.tree.delete(item)

        self.db_cursor.execute("SELECT * FROM etudiants")
        for row in self.db_cursor.fetchall():
            if query in row[1].lower() or query in row[2].lower():
                self.tree.insert("", "end", values=row)

    def on_tree_select(self, event):
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected[0])
            self.nom_entry.delete(0, tk.END)
            self.nom_entry.insert(0, item["values"][1])
            self.prenom_entry.delete(0, tk.END)
            self.prenom_entry.insert(0, item["values"][2])
            self.email_entry.delete(0, tk.END)
            self.email_entry.insert(0, item["values"][3])
            self.section_entry.delete(0, tk.END)
            self.section_entry.insert(0, item["values"][4])
            self.dob_entry.delete(0, tk.END)
            self.dob_entry.insert(0, item["values"][5])

    def clear_form(self):
        self.nom_entry.delete(0, tk.END)
        self.prenom_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.section_entry.delete(0, tk.END)
        self.dob_entry.delete(0, tk.END)

    def retour(self):
        self.db_connection.close()
        self.master.destroy()
        self.retour_callback()
if __name__ == "__main__":
    root = tk.Tk()
    app = StudentInfoWindow(root, retour_callback=lambda: print("Retour"))
    root.mainloop()
