import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# إنشاء قاعدة البيانات إذا لم تكن موجودة
conn = sqlite3.connect("absences_etudiants.db")
cursor = conn.cursor()

# إنشاء جداول للغيابات والطلاب
cursor.execute("""
CREATE TABLE IF NOT EXISTS absences (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT,
    date TEXT,
    motif TEXT,
    statut TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS etudiants (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT,
    prenom TEXT,
    age INTEGER,
    filiere TEXT
)
""")
conn.commit()

class ApplicationPrincipale:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestion des Absences et Étudiants")
        self.root.geometry("1000x600")
        self.root.configure(bg="#e0f7fa")

        label_nom = tk.Label(root, text="OFPPT", font=("Arial", 70, "bold"), bg="#e0f7fa", fg="#00695c")
        label_nom.pack(pady=10)

        canvas = tk.Canvas(root, width=200, height=200, bg="#e0f7fa", highlightthickness=0)
        canvas.create_oval(10, 10, 180, 180, fill="#4dd0e1", outline="")
        canvas.pack(pady=10)

        try:
            self.logo = tk.PhotoImage(file="ofppt-logo.png")
            canvas.create_image(100, 100, image=self.logo)
        except Exception:
            pass

        btn_etudiants = tk.Button(root, text="Infos d'étudiant", width=50, bg="#26c6da", fg="white",
                                  font=("Arial", 14, "bold"), command=self.ouvrir_etudiants)
        btn_etudiants.pack(pady=20)

        btn_absences = tk.Button(root, text="Gestion d'absences", width=50, bg="#26c6da", fg="white",
                                 font=("Arial", 14, "bold"), command=self.ouvrir_absences)
        btn_absences.pack(pady=20)

    def ouvrir_etudiants(self):
        self.root.withdraw()
        fenetre_etudiants = tk.Toplevel()
        InterfaceEtudiants(fenetre_etudiants, self.root)

    def ouvrir_absences(self):
        self.root.withdraw()
        fenetre_absences = tk.Toplevel()
        InterfaceAbsences(fenetre_absences, self.root)

class InterfaceAbsences:
    def __init__(self, window, main_root):
        self.window = window
        self.main_root = main_root
        window.title("Gestion des Absences")
        window.geometry("1000x500")
        window.configure(bg='#b2dfdb')

        # ===== Root Frame =====
        root_frame = tk.Frame(window, bg='#e0f2f1')
        root_frame.place(x=50, y=30, width=900, height=430)

        titre = tk.Label(root_frame, text="Gestion des absences", font=('Arial', 24, "bold"),
                         bg="#e0f2f1", fg="#00796b")
        titre.pack(pady=10)

        # ===== Form =====
        form_frame = tk.Frame(root_frame, bg="#e0f2f1")
        form_frame.pack(pady=10)

        self.nom_entry = self.create_labeled_entry(form_frame, "Nom:")
        self.date_entry = self.create_labeled_entry(form_frame, "Date (yyyy-mm-dd):")
        self.motif_entry = self.create_labeled_entry(form_frame, "Motif:")
        self.statut_entry = self.create_labeled_entry(form_frame, "Statut:")

        # ===== Buttons =====
        button_frame = tk.Frame(root_frame, bg="#e0f2f1")
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="Ajouter", width=12, font=('Arial', 12), bg="#009688", fg="white",
                  command=self.ajouter).grid(row=0, column=0, padx=5)
        tk.Button(button_frame, text="Modifier", width=12, font=('Arial', 12), bg="#00796b", fg="white",
                  command=self.modifier).grid(row=0, column=1, padx=5)
        tk.Button(button_frame, text="Supprimer", width=12, font=('Arial', 12), bg="#004d40", fg="white",
                  command=self.supprimer).grid(row=0, column=2, padx=5)

        # ===== Table =====
        self.tree = ttk.Treeview(root_frame, columns=("id", "nom", "date", "motif", "statut"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col.capitalize())
            self.tree.column(col, width=150)
        self.tree.pack(pady=10)
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        # ===== Retour =====
        tk.Button(window, text="⏪ Retour", font=("Arial", 12), bg="#004d40", fg="white",
                  command=self.retour).place(x=10, y=450)

        self.charger_donnees()

    def create_labeled_entry(self, parent, label_text):
        frame = tk.Frame(parent, bg="#e0f2f1")
        frame.pack(pady=5)
        tk.Label(frame, text=label_text, font=("Arial", 14), bg="#e0f2f1").pack(side="left")
        entry = tk.Entry(frame, width=30, font=('Arial', 14))
        entry.pack(side="left")
        return entry

    def charger_donnees(self):
        self.tree.delete(*self.tree.get_children())
        cursor.execute("SELECT * FROM absences")
        for row in cursor.fetchall():
            self.tree.insert("", "end", values=row)

    def ajouter(self):
        nom = self.nom_entry.get()
        date = self.date_entry.get()
        motif = self.motif_entry.get()
        statut = self.statut_entry.get()
        if nom and date:
            cursor.execute("INSERT INTO absences (nom, date, motif, statut) VALUES (?, ?, ?, ?)",
                           (nom, date, motif, statut))
            conn.commit()
            self.charger_donnees()
            self.clear_entries()
        else:
            messagebox.showerror("Erreur", "Veuillez remplir les champs obligatoires.")

    def modifier(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Avertissement", "Veuillez sélectionner une ligne.")
            return
        item = self.tree.item(selected[0])
        id_ = item["values"][0]
        nom = self.nom_entry.get()
        date = self.date_entry.get()
        motif = self.motif_entry.get()
        statut = self.statut_entry.get()
        if nom and date:
            cursor.execute("UPDATE absences SET nom=?, date=?, motif=?, statut=? WHERE id=?",
                           (nom, date, motif, statut, id_))
            conn.commit()
            self.charger_donnees()
            self.clear_entries()
        else:
            messagebox.showerror("Erreur", "Champs obligatoires manquants.")

    def supprimer(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Avertissement", "Veuillez sélectionner une ligne.")
            return
        id_ = self.tree.item(selected[0])["values"][0]
        cursor.execute("DELETE FROM absences WHERE id=?", (id_,))
        conn.commit()
        self.charger_donnees()
        self.clear_entries()

    def on_select(self, event):
        selected = self.tree.selection()
        if selected:
            values = self.tree.item(selected[0])["values"]
            self.nom_entry.delete(0, tk.END)
            self.nom_entry.insert(0, values[1])
            self.date_entry.delete(0, tk.END)
            self.date_entry.insert(0, values[2])
            self.motif_entry.delete(0, tk.END)
            self.motif_entry.insert(0, values[3])
            self.statut_entry.delete(0, tk.END)
            self.statut_entry.insert(0, values[4])

    def clear_entries(self):
        self.nom_entry.delete(0, tk.END)
        self.date_entry.delete(0, tk.END)
        self.motif_entry.delete(0, tk.END)
        self.statut_entry.delete(0, tk.END)

    def retour(self):
        self.window.destroy()
        self.main_root.deiconify()

class InterfaceEtudiants:
    def __init__(self, window, main_root):
        self.window = window
        self.main_root = main_root
        window.title("Informations d'Étudiant")
        window.geometry("1000x500")
        window.configure(bg='#b2dfdb')

        # ===== Root Frame =====
        root_frame = tk.Frame(window, bg='#e0f2f1')
        root_frame.place(x=50, y=30, width=900, height=430)

        titre = tk.Label(root_frame, text="Informations d'Étudiant", font=('Arial', 24, "bold"),
                         bg="#e0f2f1", fg="#00796b")
        titre.pack(pady=10)

        # ===== Form =====
        form_frame = tk.Frame(root_frame, bg="#e0f2f1")
        form_frame.pack(pady=10)

        self.nom_entry = self.create_labeled_entry(form_frame, "Nom:")
        self.prenom_entry = self.create_labeled_entry(form_frame, "Prénom:")
        self.age_entry = self.create_labeled_entry(form_frame, "Âge:")
        self.filiere_entry = self.create_labeled_entry(form_frame, "Filière:")

        # ===== Buttons =====
        button_frame = tk.Frame(root_frame, bg="#e0f2f1")
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="Ajouter", width=12, font=('Arial', 12), bg="#009688", fg="white",
                  command=self.ajouter).grid(row=0, column=0, padx=5)
        tk.Button(button_frame, text="Modifier", width=12, font=('Arial', 12), bg="#00796b", fg="white",
                  command=self.modifier).grid(row=0, column=1, padx=5)
        tk.Button(button_frame, text="Supprimer", width=12, font=('Arial', 12), bg="#004d40", fg="white",
                  command=self.supprimer).grid(row=0, column=2, padx=5)

        # ===== Table =====
        self.tree = ttk.Treeview(root_frame, columns=("id", "nom", "prenom", "age", "filiere"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col.capitalize())
            self.tree.column(col, width=150)
        self.tree.pack(pady=10)
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        # ===== Retour =====
        tk.Button(window, text="⏪ Retour", font=("Arial", 12), bg="#004d40", fg="white",
                  command=self.retour).place(x=10, y=450)

        self.charger_donnees()

    def create_labeled_entry(self, parent, label_text):
        frame = tk.Frame(parent, bg="#e0f2f1")
        frame.pack(pady=5)
        tk.Label(frame, text=label_text, font=("Arial", 14), bg="#e0f2f1").pack(side="left")
        entry = tk.Entry(frame, width=30, font=('Arial', 14))
        entry.pack(side="left")
        return entry

    def charger_donnees(self):
        self.tree.delete(*self.tree.get_children())
        cursor.execute("SELECT * FROM etudiants")
        for row in cursor.fetchall():
            self.tree.insert("", "end", values=row)

    def ajouter(self):
        nom = self.nom_entry.get()
        prenom = self.prenom_entry.get()
        age = self.age_entry.get()
        filiere = self.filiere_entry.get()
        if nom and prenom and age:
            cursor.execute("INSERT INTO etudiants (nom, prenom, age, filiere) VALUES (?, ?, ?, ?)",
                           (nom, prenom, age, filiere))
            conn.commit()
            self.charger_donnees()
            self.clear_entries()
        else:
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs.")

    def modifier(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Avertissement", "Veuillez sélectionner une ligne.")
            return
        item = self.tree.item(selected[0])
        id_ = item["values"][0]
        nom = self.nom_entry.get()
        prenom = self.prenom_entry.get()
        age = self.age_entry.get()
        filiere = self.filiere_entry.get()
        if nom and prenom and age:
            cursor.execute("UPDATE etudiants SET nom=?, prenom=?, age=?, filiere=? WHERE id=?",
                           (nom, prenom, age, filiere, id_))
            conn.commit()
            self.charger_donnees()
            self.clear_entries()
        else:
            messagebox.showerror("Erreur", "Champs obligatoires manquants.")

    def supprimer(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Avertissement", "Veuillez sélectionner une ligne.")
            return
        id_ = self.tree.item(selected[0])["values"][0]
        cursor.execute("DELETE FROM etudiants WHERE id=?", (id_,))
        conn.commit()
        self.charger_donnees()
        self.clear_entries()

    def on_select(self, event):
        selected = self.tree.selection()
        if selected:
            values = self.tree.item(selected[0])["values"]
            self.nom_entry.delete(0, tk.END)
            self.nom_entry.insert(0, values[1])
            self.prenom_entry.delete(0, tk.END)
            self.prenom_entry.insert(0, values[2])
            self.age_entry.delete(0, tk.END)
            self.age_entry.insert(0, values[3])
            self.filiere_entry.delete(0, tk.END)
            self.filiere_entry.insert(0, values[4])

    def clear_entries(self):
        self.nom_entry.delete(0, tk.END)
        self.prenom_entry.delete(0, tk.END)
        self.age_entry.delete(0, tk.END)
        self.filiere_entry.delete(0, tk.END)

    def retour(self):
        self.window.destroy()
        self.main_root.deiconify()

if __name__ == "__main__":
    root = tk.Tk()
    app = ApplicationPrincipale(root)
    root.mainloop()


