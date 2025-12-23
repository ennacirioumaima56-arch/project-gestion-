import tkinter as tk
from tkinter import messagebox 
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
        InterfaceAbsences(fenetre_absences, self.root)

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
        entries = {}
        for i, label in enumerate(labels):
            tk.Label(root_frame, text=label, font=("Arial", 16), bg="#D9EAFD").place(x=10, y=70 + i*40)
            entries[label] = tk.Entry(root_frame, width=20, font=('Arial', 16))
            entries[label].place(x=130, y=70 + i*40)

        tk.Button(root_frame, width=12, text="Ajouter", font=('Arial', 12)).place(x=10, y=250)
        tk.Button(root_frame, width=12, text="Modifier", font=('Arial', 12)).place(x=165, y=250)
        tk.Button(root_frame, width=12, text="Supprimer", font=('Arial', 12)).place(x=320, y=250)

        tk.Button(window, text="⏪ Retour", font=("Arial", 12), command=lambda: self.retour(window, main_root)).place(x=10, y=460)

    def retour(self, current, parent):
        current.destroy()
        parent.deiconify()

class InterfaceAbsences:
    def __init__(self, window, main_root):
        window.title("Gestion des absences")
        window.geometry("1000x500")
        window.configure(bg='#9AA6B2')

        root_frame = tk.Frame(window, bg='#D9EAFD')
        root_frame.place(x=1, y=1, width=450, height=500)

        titre = tk.Label(root_frame, text="Gestion des absences", font=('Arial', 24, "bold"), bg="#D9EAFD", fg="#2c3e50")
        titre.place(x=10, y=10)

        labels = ["Nom", "Date d'absence", "Motif", "Statut"]
        entries = {}
        for i, label in enumerate(labels):
            tk.Label(root_frame, text=label, font=("Arial", 16), bg="#D9EAFD").place(x=10, y=70 + i*40)
            entries[label] = tk.Entry(root_frame, width=20, font=('Arial', 16))
            entries[label].place(x=130, y=70 + i*40)

        tk.Button(root_frame, width=12, text="Ajouter", font=('Arial', 12)).place(x=10, y=250)
        tk.Button(root_frame, width=12, text="Modifier", font=('Arial', 12)).place(x=165, y=250)
        tk.Button(root_frame, width=12, text="Supprimer", font=('Arial', 12)).place(x=320, y=250)

        tk.Button(window, text="⏪ Retour", font=("Arial", 12), command=lambda: self.retour(window, main_root)).place(x=10, y=460)

    def retour(self, current, parent):
        current.destroy()
        parent.deiconify()



class GestionAbsencesApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestion des absences")
        self.root.geometry("1100x600")

        # وضع افتراضي: عادي
        self.dark_mode = False

        # إنشاء قاعدة البيانات
        self.conn = sqlite3.connect("absences.db")
        self.c = self.conn.cursor()
        self.create_table()

        self.setup_ui()
        self.load_data()


if __name__ == "__main__":
    root = tk.Tk()
    app = ApplicationPrincipale(root)
    root.mainloop()
