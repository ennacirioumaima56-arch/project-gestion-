import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3


class ApplicationPrincipale:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestion des absences")
        self.root.geometry("1000x500")

        label_nom = tk.Label(root, text="OFPPT", font=("Arial", 70, "bold"))
        label_nom.pack(pady=10)

        canvas = tk.Canvas(root, width=200, height=200)
        canvas.create_oval(10, 10, 180, 180, fill="skyblue")
        canvas.pack(pady=10)

        self.logo = tk.PhotoImage(file="ofppt-logo.png")
        canvas.create_image(100, 100, image=self.logo)

        btn_etudiants = tk.Button(root, text="Infos d'étudiant", width=50, command=self.ouvrir_etudiants)
        btn_etudiants.pack(pady=20)

        btn_absences = tk.Button(root, text="Gestion d'absences", width=50, command=self.ouvrir_absences)
        btn_absences.pack(pady=20)

    def ouvrir_etudiants(self):
        self.root.withdraw()
        fenetre_etudiants = tk.Toplevel()
        InterfaceEtudiants(fenetre_etudiants, self.root)

    def ouvrir_absences(self):
        self.root.withdraw()
        fenetre_absences = tk.Toplevel()
        GestionAbsencesApp(fenetre_absences, self.root)


class InterfaceEtudiants:
    def __init__(self, window, main_root):
        window.title("Infos d'étudiant")
        window.geometry("1000x500")
        window.configure(bg='#9AA6B2')

        root_frame = tk.Frame(window, bg='#D9EAFD')
        root_frame.place(x=1, y=1, width=450, height=500)

        titre = tk.Label(root_frame, text="Infos d'étudiant", font=('Arial', 24, "bold"), bg="#D9EAFD", fg="#2c3e50")
        titre.place(x=10, y=10)

        labels = ["Nom", "Date", "Motif", "Statut"]
        for i, label in enumerate(labels):
            tk.Label(root_frame, text=label, font=("Arial", 16), bg="#D9EAFD").place(x=10, y=70 + i*40)
            tk.Entry(root_frame, width=20, font=('Arial', 16)).place(x=130, y=70 + i*40)

        tk.Button(root_frame, width=12, text="Ajouter", font=('Arial', 12)).place(x=10, y=250)
        tk.Button(root_frame, width=12, text="Modifier", font=('Arial', 12)).place(x=165, y=250)
        tk.Button(root_frame, width=12, text="Supprimer", font=('Arial', 12)).place(x=320, y=250)

        tk.Button(window, text="⏪ Retour", font=("Arial", 12), command=lambda: self.retour(window, main_root)).place(x=10, y=460)

    def retour(self, current, parent):
        current.destroy()
        parent.deiconify()


class GestionAbsencesApp:
    def __init__(self, root, main_root):
        self.root = root
        self.main_root = main_root
        self.root.title("Gestion des absences")
        self.root.geometry("1100x600")
        self.dark_mode = False

        self.conn = sqlite3.connect("absences.db")
        self.c = self.conn.cursor()
        self.create_table()

        self.setup_ui()
        self.load_data()

    def create_table(self):
        self.c.execute("""
            CREATE TABLE IF NOT EXISTS absences (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT,
                date TEXT,
                motif TEXT,
                statut TEXT,
                classe TEXT
            )
        """)
        self.conn.commit()

    def setup_ui(self):
        self.root.configure(bg="#e0f7fa")

        self.switch_btn = tk.Button(self.root, text="🌙 Mode Nuit", command=self.toggle_mode)
        self.switch_btn.place(x=980, y=10)

        tk.Label(self.root, text="🔍 Nom:", bg="#e0f7fa", font=("Arial", 12)).place(x=20, y=20)
        self.search_var = tk.StringVar()
        tk.Entry(self.root, textvariable=self.search_var, width=20).place(x=90, y=22)

        self.tree = ttk.Treeview(self.root, columns=("id", "nom", "date", "motif", "statut", "classe"), show='headings')
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col.capitalize())
            self.tree.column(col, anchor="center")
        self.tree.place(x=20, y=70, width=1050, height=400)

        tk.Button(self.root, text="Ajouter", command=self.ajouter_absence).place(x=20, y=500)
        tk.Button(self.root, text="Modifier", command=self.modifier_absence).place(x=120, y=500)
        tk.Button(self.root, text="Supprimer", command=self.supprimer_absence).place(x=220, y=500)
        tk.Button(self.root, text="⏪ Retour", command=self.retour).place(x=320, y=500)

    def toggle_mode(self):
        self.dark_mode = not self.dark_mode
        if self.dark_mode:
            self.root.configure(bg="#2c3e50")
            self.switch_btn.config(text="☀️ Mode Jour", bg="#34495e", fg="white")
        else:
            self.root.configure(bg="#e0f7fa")
            self.switch_btn.config(text="🌙 Mode Nuit", bg="SystemButtonFace", fg="black")

    def load_data(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        self.c.execute("SELECT * FROM absences")
        for row in self.c.fetchall():
            self.tree.insert('', 'end', values=row)

    def ajouter_absence(self):
        # Pour simplifier, on ajoute des valeurs fictives ici. À modifier pour prendre des valeurs depuis des champs d'entrée.
        self.c.execute("INSERT INTO absences (nom, date, motif, statut, classe) VALUES (?, ?, ?, ?, ?)",
                      ("Ali", "2025-04-24", "Maladie", "Justifiée", "DEV101"))
        self.conn.commit()
        self.load_data()

    def modifier_absence(self):
        selected = self.tree.focus()
        if selected:
            id = self.tree.item(selected)['values'][0]
            self.c.execute("UPDATE absences SET nom=?, date=?, motif=?, statut=?, classe=? WHERE id=?",
                           ("Ali Modifié", "2025-04-25", "Autre", "Non justifiée", "DEV101", id))
            self.conn.commit()
            self.load_data()

    def supprimer_absence(self):
        selected = self.tree.focus()
        if selected:
            id = self.tree.item(selected)['values'][0]
            self.c.execute("DELETE FROM absences WHERE id=?", (id,))
            self.conn.commit()
            self.load_data()

    def retour(self):
        self.root.destroy()
        self.main_root.deiconify()


if __name__ == "__main__":
    root = tk.Tk()
    app = ApplicationPrincipale(root)
    root.mainloop()
