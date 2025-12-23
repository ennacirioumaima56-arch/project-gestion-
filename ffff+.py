import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
import sqlite3
from datetime import datetime, timedelta

class InfosEtudiantWindow:
    def __init__(self, master, retour_callback):
        self.master = master
        self.retour_callback = retour_callback
        self.master.title("Infos d'étudiant")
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
                classe TEXT NOT NULL,
                absent TEXT NOT NULL,
                motif TEXT NOT NULL,
                statut TEXT NOT NULL,
                date DATE NOT NULL,
                count_absent INTEGER DEFAULT 0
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

        canvas = tk.Canvas(left_frame, width=180, height=180, bg="#263238", highlightthickness=0)
        canvas.grid(row=1, column=0)
        canvas.create_oval(10, 10, 170, 170, fill="#00acc1", outline="")

        # Absence
        tk.Label(left_frame, text="Absent(e)", fg="white", bg="#1c1c1c", font=("Segoe UI", 10)).grid(row=3, column=0, sticky="w")
        self.absent_combo = ttk.Combobox(left_frame, values=["Oui", "Non"])
        self.absent_combo.grid(row=3, column=1, pady=5)

        # Motif
        tk.Label(left_frame, text="Motif", fg="white", bg="#1c1c1c", font=("Segoe UI", 10)).grid(row=4, column=0, sticky="w")
        self.motif_entry = tk.Entry(left_frame, bg="#2e2e2e", fg="white", insertbackground="white")
        self.motif_entry.grid(row=4, column=1, pady=5)

        # Statut
        tk.Label(left_frame, text="Statut", fg="white", bg="#1c1c1c", font=("Segoe UI", 10)).grid(row=5, column=0, sticky="w")
        self.statut_combo = ttk.Combobox(left_frame, values=["Justifiée", "Non justifiée"])
        self.statut_combo.grid(row=5, column=1, pady=5)

        # Date
        tk.Label(left_frame, text="Date", fg="white", bg="#1c1c1c", font=("Segoe UI", 10)).grid(row=6, column=0, sticky="w")
        self.date_entry = DateEntry(left_frame,
                                    background='darkblue',
                                    foreground='white',
                                    borderwidth=2,
                                    date_pattern='yyyy-mm-dd',
                                    maxdate=datetime.now() + timedelta(days=10),
                                    mindate=datetime.now() - timedelta(days=30))
        self.date_entry.grid(row=6, column=1, pady=5)

        # Buttons
        btn_frame = tk.Frame(left_frame, bg="#1c1c1c")
        btn_frame.grid(row=7, column=0, columnspan=2, pady=20)

        ttk.Button(btn_frame, text="Ajouter", command=self.ajouter_etudiant).grid(row=0, column=0, padx=5)
        ttk.Button(btn_frame, text="Modifier", command=self.modifier_etudiant).grid(row=0, column=1, padx=5)
        ttk.Button(btn_frame, text="Supprimer", command=self.supprimer_etudiant).grid(row=0, column=2, padx=5)
        ttk.Button(btn_frame, text="← Retour", command=self.retour).grid(row=1, column=0, columnspan=3, pady=10)

        # Frame Droite
        right_frame = tk.Frame(self.master, bg="#1c1c1c")
        right_frame.grid(row=0, column=1, sticky="nsew", padx=10, pady=20)

        # Search + Classe filter
        search_frame = tk.Frame(right_frame, bg="#1c1c1c")
        search_frame.grid(row=0, column=0, sticky="ew", pady=(0, 10))

        tk.Label(search_frame, text="Rechercher", fg="white", bg="#1c1c1c").grid(row=1, column=0, sticky="w", padx=(10, 0))
        self.search_entry = tk.Entry(search_frame, bg="#2e2e2e", fg="white", insertbackground="white")
        self.search_entry.grid(row=1, column=1, padx=5)
        self.search_entry.bind("<KeyRelease>", lambda event: self.search_student())

        tk.Label(search_frame, text="Classe", fg="white", bg="#1c1c1c").grid(row=0, column=0 , sticky="w", padx=(10, 0))
        self.classe_search_combo = ttk.Combobox(search_frame, values=["1ère", "2ème", "3ème"])
        self.classe_search_combo.grid(row=0, column=1, padx=5)
        self.classe_search_combo.bind("<<ComboboxSelected>>", lambda event: self.search_student())

        # Table
        self.tree = ttk.Treeview(right_frame, columns=("ID", "Nom", "Classe", "Absent(e)", "Motif", "Statut", "Date", "Count Absent"), show="headings")
        for col in ("ID", "Nom", "Classe", "Absent(e)", "Motif", "Statut", "Date", "Count Absent"):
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
        classe = self.classe_combo.get()
        absent = self.absent_combo.get()
        motif = self.motif_entry.get()
        statut = self.statut_combo.get()
        date = self.date_entry.get_date().strftime('%Y-%m-%d')

        if nom and classe and absent and motif and statut and date:
            self.db_cursor.execute(
                "INSERT INTO etudiants (nom, classe, absent, motif, statut, date, count_absent) VALUES (?, ?, ?, ?, ?, ?, 0)",
                (nom, classe, absent, motif, statut, date)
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
            student_id = item["values"][0]

            nom = self.nom_entry.get()
            classe = self.classe_combo.get()
            absent = self.absent_combo.get()
            motif = self.motif_entry.get()
            statut = self.statut_combo.get()
            date = self.date_entry.get_date().strftime('%Y-%m-%d')

            if nom and classe and absent and motif and statut and date:
                self.db_cursor.execute(
                    "UPDATE etudiants SET nom=?, classe=?, absent=?, motif=?, statut=?, date=? WHERE id=?",
                    (nom, classe, absent, motif, statut, date, student_id)
                )
                self.db_connection.commit()
                self.load_students()
                self.clear_form()

    def supprimer_etudiant(self):
        selected = self.tree.selection()
        if selected:
            if messagebox.askyesno("Confirmation", "Voulez-vous vraiment supprimer cet étudiant ?"):
                item = self.tree.item(selected[0])
                student_id = item["values"][0]
                self.db_cursor.execute("DELETE FROM etudiants WHERE id=?", (student_id,))
                self.db_connection.commit()
                self.load_students()
                self.clear_form()

    def load_students(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.db_cursor.execute("SELECT * FROM etudiants")
        for row in self.db_cursor.fetchall():
            count_absent = 0
            if row[3] == "Oui":  # If the student is absent
                count_absent += 1
            self.tree.insert("", "end", values=row + (count_absent,))
            if count_absent > 5:  # Change color to red if absences > 5
                self.tree.item(self.tree.get_children()[-1], tags="red")

    def search_student(self):
        query = self.search_entry.get().lower()
        selected_class = self.classe_search_combo.get()

        for item in self.tree.get_children():
            self.tree.delete(item)

        self.db_cursor.execute("SELECT * FROM etudiants")
        for row in self.db_cursor.fetchall():
            if (query in row[1].lower()) and (selected_class == "" or row[2] == selected_class):
                self.tree.insert("", "end", values=row)

    def on_tree_select(self, event):
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected[0])
            self.nom_entry.delete(0, tk.END)
            self.nom_entry.insert(0, item["values"][1])
            self.classe_combo.set(item["values"][2])
            self.absent_combo.set(item["values"][3])
            self.motif_entry.delete(0, tk.END)
            self.motif_entry.insert(0, item["values"][4])
            self.statut_combo.set(item["values"][5])
            self.date_entry.set_date(item["values"][6])

    def clear_form(self):
        self.nom_entry.delete(0, tk.END)
        self.classe_combo.set("")
        self.absent_combo.set("")
        self.motif_entry.delete(0, tk.END)
        self.statut_combo.set("")
        self.date_entry.set_date(datetime.now())

    def retour(self):
        self.db_connection.close()
        self.master.destroy()
        self.retour_callback()

if __name__ == "__main__":
    def retour_principal():
        print("Retour au menu principal")

    root = tk.Tk()
    app = InfosEtudiantWindow(root, retour_principal)
    root.mainloop()
