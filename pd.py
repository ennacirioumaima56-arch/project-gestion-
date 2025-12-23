import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import sqlite3
import csv

class GestionAbsencesApp:
    def __init__(self, root):
        self.root = root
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
        self.search_var.trace("w", self.rechercher)
        tk.Entry(self.root, textvariable=self.search_var, width=20).place(x=90, y=22)

        self.nom_var = tk.StringVar()
        self.date_var = tk.StringVar()
        self.motif_var = tk.StringVar()
        self.statut_var = tk.StringVar()
        self.classe_var = tk.StringVar()

        labels = ["Nom", "Date", "Motif", "Statut"]
        variables = [self.nom_var, self.date_var, self.motif_var, self.statut_var]

        for i, (label, var) in enumerate(zip(labels, variables)):
            tk.Label(self.root, text=label + ":", bg="#e0f7fa", font=("Arial", 12)).place(x=20, y=70 + i*40)
            tk.Entry(self.root, textvariable=var, width=30).place(x=120, y=72 + i*40)

        tk.Label(self.root, text="Classe:", bg="#e0f7fa", font=("Arial", 12)).place(x=20, y=230)
        self.classe_menu = ttk.Combobox(self.root, textvariable=self.classe_var, values=["Dev101", "Dev102", "Dev103"], state="readonly")
        self.classe_menu.place(x=120, y=232)

        tk.Button(self.root, text="Ajouter", command=self.ajouter_absence, bg="#4CAF50", fg="white").place(x=20, y=280)
        tk.Button(self.root, text="Modifier", command=self.modifier_absence, bg="#2196F3", fg="white").place(x=110, y=280)
        tk.Button(self.root, text="Supprimer", command=self.supprimer_absence, bg="#f44336", fg="white").place(x=200, y=280)
        tk.Button(self.root, text="📤 Exporter CSV", command=self.exporter_csv, bg="#4CAF50", fg="white").place(x=900, y=60)
        tk.Button(self.root, text="📊 Compter absences", command=self.compter_absences, bg="#607d8b", fg="white").place(x=760, y=60)

        self.tree = ttk.Treeview(self.root, columns=("Nom", "Date", "Motif", "Statut", "Classe"), show="headings")
        for col in ("Nom", "Date", "Motif", "Statut", "Classe"):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)
        self.tree.place(x=400, y=100, width=680, height=450)

        self.tree.bind("<ButtonRelease-1>", self.selectionner_ligne)

    def load_data(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        self.c.execute("SELECT nom, date, motif, statut, classe FROM absences")
        for row in self.c.fetchall():
            self.tree.insert("", tk.END, values=row)

    def ajouter_absence(self):
        self.c.execute("INSERT INTO absences (nom, date, motif, statut, classe) VALUES (?, ?, ?, ?, ?)",
                       (self.nom_var.get(), self.date_var.get(), self.motif_var.get(), self.statut_var.get(), self.classe_var.get()))
        self.conn.commit()
        self.load_data()

    def modifier_absence(self):
        selected = self.tree.focus()
        if not selected:
            messagebox.showwarning("Alerte", "Veuillez sélectionner une ligne à modifier.")
            return
        old_values = self.tree.item(selected, 'values')
        self.c.execute("""
            UPDATE absences SET nom=?, date=?, motif=?, statut=?, classe=?
            WHERE nom=? AND date=? AND motif=? AND statut=? AND classe=?
        """, (self.nom_var.get(), self.date_var.get(), self.motif_var.get(), self.statut_var.get(), self.classe_var.get(), *old_values))
        self.conn.commit()
        self.load_data()

    def supprimer_absence(self):
        selected = self.tree.focus()
        if not selected:
            messagebox.showwarning("Alerte", "Veuillez sélectionner une ligne à supprimer.")
            return
        values = self.tree.item(selected, 'values')
        self.c.execute("DELETE FROM absences WHERE nom=? AND date=? AND motif=? AND statut=? AND classe=?", values)
        self.conn.commit()
        self.load_data()

    def rechercher(self, *args):
        recherche = self.search_var.get()
        for row in self.tree.get_children():
            self.tree.delete(row)
        self.c.execute("SELECT nom, date, motif, statut, classe FROM absences WHERE nom LIKE ?", ('%' + recherche + '%',))
        for row in self.c.fetchall():
            self.tree.insert("", tk.END, values=row)

    def selectionner_ligne(self, event):
        selected = self.tree.focus()
        if selected:
            values = self.tree.item(selected, 'values')
            self.nom_var.set(values[0])
            self.date_var.set(values[1])
            self.motif_var.set(values[2])
            self.statut_var.set(values[3])
            self.classe_var.set(values[4])

    def exporter_csv(self):
        fichier = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("Fichiers CSV", "*.csv")])
        if fichier:
            self.c.execute("SELECT nom, date, motif, statut, classe FROM absences")
            lignes = self.c.fetchall()
            try:
                with open(fichier, mode='w', newline='', encoding='utf-8') as f:
                    writer = csv.writer(f)
                    writer.writerow(["Nom", "Date", "Motif", "Statut", "Classe"])
                    writer.writerows(lignes)
                messagebox.showinfo("Succès", "Les données ont été exportées avec succès.")
            except Exception as e:
                messagebox.showerror("Erreur", f"Erreur lors de l'exportation : {e}")

    def compter_absences(self):
        self.c.execute("SELECT nom, COUNT(*) FROM absences GROUP BY nom")
        stats = self.c.fetchall()
        message = "Nombre d'absences par étudiant :\n\n"
        for nom, count in stats:
            message += f"{nom}: {count} absences\n"
        messagebox.showinfo("Statistiques", message)

    def toggle_mode(self):
        self.dark_mode = not self.dark_mode
        if self.dark_mode:
            self.root.configure(bg="#263238")
            self.switch_btn.configure(text="☀️ Mode Jour", bg="#37474f", fg="white")
        else:
            self.root.configure(bg="#e0f7fa")
            self.switch_btn.configure(text="🌙 Mode Nuit", bg="SystemButtonFace", fg="black")


if __name__ == "__main__":
    root = tk.Tk()
    app = GestionAbsencesApp(root)
    root.mainloop()

