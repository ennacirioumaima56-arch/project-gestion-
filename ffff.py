# import tkinter as tk
# from tkinter import ttk, filedialog
# from PIL import Image, ImageTk
# from tkinter import messagebox
# import time
#
# # Colors
# LIGHT_BG = '#F5F5F5'
# DARK_BG = '#2C2C2C'
# LIGHT_BTN = '#E0E0E0'
# DARK_BTN = '#3A3A3A'
# TEXT_LIGHT = '#000000'
# TEXT_DARK = '#FFFFFF'
#
# # Main App
# class AbsenceApp(tk.Tk):
#     def __init__(self):
#         super().__init__()
#         self.title("Gestion des absences")
#         self.geometry("1000x600")
#         self.configure(bg=LIGHT_BG)
#         self.dark_mode = False
#
#         self.container = tk.Frame(self, bg=LIGHT_BG)
#         self.container.pack(fill='both', expand=True)
#
#         self.frames = {}
#         for F in (HomePage, StudentInfoPage, AbsenceManagementPage):
#             frame = F(parent=self.container, controller=self)
#             self.frames[F] = frame
#             frame.grid(row=0, column=0, sticky="nsew")
#
#         self.show_frame(HomePage)
#
#     def show_frame(self, page):
#         frame = self.frames[page]
#         frame.tkraise()
#
#     def toggle_theme(self):
#         self.dark_mode = not self.dark_mode
#         bg = DARK_BG if self.dark_mode else LIGHT_BG
#         for frame in self.frames.values():
#             frame.update_theme(bg)
#
# # Home Page
# class HomePage(tk.Frame):
#     def __init__(self, parent, controller):
#         super().__init__(parent)
#         self.controller = controller
#         self.configure(bg=LIGHT_BG)
#
#         title = tk.Label(self, text="OFPPT ISTA NTIC SYBA", font=("Helvetica", 24, "bold"), bg=LIGHT_BG)
#         title.pack(pady=20)
#
#         self.profile_canvas = tk.Canvas(self, width=120, height=120, bg=LIGHT_BG, highlightthickness=0)
#         self.profile_canvas.create_oval(10, 10, 110, 110, outline=TEXT_LIGHT, width=2)
#         self.profile_canvas.pack(pady=20)
#
#         btn_frame = tk.Frame(self, bg=LIGHT_BG)
#         btn_frame.pack(pady=20)
#
#         stagiaire_btn = tk.Button(btn_frame, text="Infos de stagiaire", command=lambda: controller.show_frame(StudentInfoPage), bg=LIGHT_BTN, relief="flat", font=("Helvetica", 12), width=18)
#         stagiaire_btn.grid(row=0, column=0, padx=10)
#
#         absence_btn = tk.Button(btn_frame, text="gestion d'absence", command=lambda: controller.show_frame(AbsenceManagementPage), bg=LIGHT_BTN, relief="flat", font=("Helvetica", 12), width=18)
#         absence_btn.grid(row=0, column=1, padx=10)
#
#         theme_btn = tk.Button(self, text="Toggle Mode", command=controller.toggle_theme, bg=LIGHT_BTN, relief="flat")
#         theme_btn.pack(pady=10)
#
#     def update_theme(self, bg):
#         self.configure(bg=bg)
#
# # Student Info Page
# class StudentInfoPage(tk.Frame):
#     def __init__(self, parent, controller):
#         super().__init__(parent)
#         self.controller = controller
#         self.configure(bg=LIGHT_BG)
#
#         top_frame = tk.Frame(self, bg=LIGHT_BG)
#         top_frame.pack(fill='x', pady=10)
#
#         back_btn = tk.Button(top_frame, text="←", command=lambda: controller.show_frame(HomePage), bg=LIGHT_BTN, relief="flat", font=("Helvetica", 16))
#         back_btn.pack(side='left', padx=10)
#
#         search_var = tk.StringVar()
#         search_entry = tk.Entry(top_frame, textvariable=search_var)
#         search_entry.pack(side='right', padx=10)
#
#         search_var.trace("w", lambda name, index, mode: self.search_student(search_var.get()))
#
#         self.tree = ttk.Treeview(self, columns=("ID", "Nom", "Prenom", "Age", "Classe"), show='headings')
#         for col in ("ID", "Nom", "Prenom", "Age", "Classe"):
#             self.tree.heading(col, text=col)
#             self.tree.column(col, width=100)
#         self.tree.pack(expand=True, fill='both')
#
#         students = [(1, "Ali", "Monir", 19, "dev102"), (2, "Laila", "Katif", 20, "dev102"), (3, "Rayane", "Alime", 21, "dev102"), (4, "Meryam", "Ichrak", 18, "dev102")]
#         for student in students:
#             self.tree.insert('', 'end', values=student)
#
#     def search_student(self, query):
#         for item in self.tree.get_children():
#             self.tree.delete(item)
#         filtered = [(1, "Ali", "Monir", 19, "dev102"), (2, "Laila", "Katif", 20, "dev102"), (3, "Rayane", "Alime", 21, "dev102"), (4, "Meryam", "Ichrak", 18, "dev102")]
#         for student in filtered:
#             if query.lower() in " ".join(map(str, student)).lower():
#                 self.tree.insert('', 'end', values=student)
#
#     def update_theme(self, bg):
#         self.configure(bg=bg)
#
# # Absence Management Page
# class AbsenceManagementPage(tk.Frame):
#     def __init__(self, parent, controller):
#         super().__init__(parent)
#         self.controller = controller
#         self.configure(bg=LIGHT_BG)
#
#         top_frame = tk.Frame(self, bg=LIGHT_BG)
#         top_frame.pack(fill='x', pady=10)
#
#         back_btn = tk.Button(top_frame, text="←", command=lambda: controller.show_frame(HomePage), bg=LIGHT_BTN, relief="flat", font=("Helvetica", 16))
#         back_btn.pack(side='left', padx=10)
#
#         search_var = tk.StringVar()
#         search_entry = tk.Entry(top_frame, textvariable=search_var)
#         search_entry.pack(side='right', padx=10)
#
#         search_var.trace("w", lambda name, index, mode: self.search_absence(search_var.get()))
#
#         self.tree = ttk.Treeview(self, columns=("ID", "Nom complet", "Date d'absence", "Motif", "Statut"), show='headings')
#         for col in ("ID", "Nom complet", "Date d'absence", "Motif", "Statut"):
#             self.tree.heading(col, text=col)
#             self.tree.column(col, width=120)
#         self.tree.pack(expand=True, fill='both')
#
#         absences = [(1, "Ali Monir", "-", "-", "-"), (2, "Laila Katif", "25/01/2025", "maladie", "justifiée"), (3, "Rayane Alime", "-", "-", "-")]
#         for absence in absences:
#             self.tree.insert('', 'end', values=absence)
#
#     def search_absence(self, query):
#         for item in self.tree.get_children():
#             self.tree.delete(item)
#         filtered = [(1, "Ali Monir", "-", "-", "-"), (2, "Laila Katif", "25/01/2025", "maladie", "justifiée"), (3, "Rayane Alime", "-", "-", "-")]
#         for absence in filtered:
#             if query.lower() in " ".join(map(str, absence)).lower():
#                 self.tree.insert('', 'end', values=absence)
#
#     def update_theme(self, bg):
#         self.configure(bg=bg)
#
#
# if __name__ == "__main__":
#     app = AbsenceApp()
#     app.mainloop()
"""
import tkinter as tk
from tkinter import ttk
from tkinter import PhotoImage
import time

class ApplicationPrincipale:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestion des absences")
        self.root.geometry("1000x600")
        self.root.resizable(False, False)

        self.mode_sombre = False

        self.couleurs = {
            "clair": {
                "bg": "#e0f7fa",
                "fg": "#00695c",
                "button": "#26c6da",
                "text": "white"
            },
            "sombre": {
                "bg": "#263238",
                "fg": "#ffffff",
                "button": "#546e7a",
                "text": "#ffffff"
            }
        }

        self.init_interface()

    def init_interface(self):
        couleurs = self.couleurs["sombre" if self.mode_sombre else "clair"]

        self.root.configure(bg=couleurs["bg"])

        frame = tk.Frame(self.root, bg=couleurs["bg"])
        frame.place(relx=0.5, rely=0.5, anchor="center")

        # Logo circulaire
        canvas = tk.Canvas(frame, width=200, height=200, bg=couleurs["bg"], highlightthickness=0)
        canvas.grid(row=0, column=0, columnspan=2, pady=(10, 20))
        canvas.create_oval(10, 10, 190, 190, fill=couleurs["button"], outline="")
        try:
            self.logo = PhotoImage(file="ofppt-logo.png")
            canvas.create_image(100, 100, image=self.logo)
        except:
            canvas.create_text(100, 100, text="LOGO", fill=couleurs["text"], font=("Arial", 18, "bold"))

        # Titre
        label = tk.Label(frame, text="OFPPT", font=("Arial", 40, "bold"), bg=couleurs["bg"], fg=couleurs["fg"])
        label.grid(row=1, column=0, columnspan=2, pady=10)

        # Boutons
        style = ttk.Style()
        style.configure("Custom.TButton", font=("Arial", 14, "bold"), padding=10)

        btn1 = tk.Button(frame, text="Infos d'étudiant", width=30, bg=couleurs["button"], fg=couleurs["text"],
                         font=("Arial", 14, "bold"), bd=0, relief="ridge", command=self.open_etudiant)
        btn1.grid(row=2, column=0, columnspan=2, pady=10)

        btn2 = tk.Button(frame, text="Gestion d'absences", width=30, bg=couleurs["button"], fg=couleurs["text"],
                         font=("Arial", 14, "bold"), bd=0, relief="ridge", command=self.open_absence)
        btn2.grid(row=3, column=0, columnspan=2, pady=10)

        # Bouton Mode sombre/clair
        mode_btn = tk.Button(self.root, text="🌓", font=("Arial", 14), bg=couleurs["bg"], fg=couleurs["fg"],
                             bd=0, command=self.toggle_mode)
        mode_btn.place(x=950, y=20)

    def toggle_mode(self):
        self.mode_sombre = not self.mode_sombre
        for widget in self.root.winfo_children():
            widget.destroy()
        self.init_interface()

    def fade_to(self, callback):
        for i in range(0, 11):
            self.root.attributes("-alpha", 1 - i * 0.1)
            self.root.update()
            time.sleep(0.02)
        callback()
        for i in range(0, 11):
            self.root.attributes("-alpha", i * 0.1)
            self.root.update()
            time.sleep(0.02)
        self.root.attributes("-alpha", 1)

    def open_etudiant(self):
        self.fade_to(lambda: self.launch_page("étudiants"))

    def open_absence(self):
        self.fade_to(lambda: self.launch_page("absences"))

    def launch_page(self, type_):
        self.root.withdraw()
        new_win = tk.Toplevel()
        new_win.geometry("1000x600")
        new_win.configure(bg=self.couleurs["sombre" if self.mode_sombre else "clair"]["bg"])

        # Retour
        tk.Button(new_win, text="⏪ Retour", font=("Arial", 12), bg="#004d40", fg="white",
                  command=lambda: self.back_to_main(new_win)).pack(anchor="nw", padx=10, pady=10)

        # Titre
        titre = "Gestion des absences" if type_ == "absences" else "Infos d'étudiant"
        tk.Label(new_win, text=titre, font=("Arial", 24, "bold"),
                 bg=self.couleurs["sombre" if self.mode_sombre else "clair"]["bg"],
                 fg=self.couleurs["sombre" if self.mode_sombre else "clair"]["fg"]).pack(pady=30)

        # Exemple : قسم وبحث حي
        control_frame = tk.Frame(new_win, bg=self.couleurs["sombre" if self.mode_sombre else "clair"]["bg"])
        control_frame.pack()

        section_var = tk.StringVar()
        section_cb = ttk.Combobox(control_frame, textvariable=section_var, font=("Arial", 12))
        section_cb["values"] = ["Tous", "Dev102", "Dev109"]
        section_cb.current(0)
        section_cb.pack(side="right", padx=10)

        search_var = tk.StringVar() 
        tk.Entry(control_frame, textvariable=search_var, font=("Arial", 12)).pack(side="left", padx=10)

        # البحث الحي
        def search_live(*args):
            print("Recherche:", search_var.get())

        search_var.trace("w", search_live)

        # جدول بيانات
        tree = ttk.Treeview(new_win, columns=("id", "nom", "prenom", "class"), show="headings")
        tree.heading("id", text="ID")
        tree.heading("nom", text="Nom")
        tree.heading("prenom", text="Prénom")
        tree.heading("class", text="Classe")
        tree.pack(padx=20, pady=20, fill="both", expand=True)

    def back_to_main(self, win):
        win.destroy()
        self.root.deiconify()

if __name__ == "__main__":
    root = tk.Tk()
    app = ApplicationPrincipale(root)
    root.mainloop()
"""
import tkinter as tk
from tkinter import ttk, messagebox
from tkinter import PhotoImage
import time

class ApplicationPrincipale:
    import tkinter as tk
    from tkinter import ttk

    def open_infos():
        print("Infos de stagiaire")

    def open_absence():
        print("gestion d'absence")

    def toggle_dark_mode():
        global dark_mode
        dark_mode = not dark_mode
        apply_theme()

    def apply_theme():
        if dark_mode:
            root.configure(bg="#222222")
            main_frame.configure(bg="#222222")
            label_title.configure(bg="#222222", fg="white")
            canvas.configure(bg="#222222", highlightbackground="#222222")
            canvas.itemconfig(circle, outline="white")
            buttons_frame.configure(bg="#222222")
            toggle_btn.configure(text="☀")
        else:
            root.configure(bg="SystemButtonFace")
            main_frame.configure(bg="SystemButtonFace")
            label_title.configure(bg="SystemButtonFace", fg="black")
            canvas.configure(bg="SystemButtonFace", highlightbackground="SystemButtonFace")
            canvas.itemconfig(circle, outline="black")
            buttons_frame.configure(bg="SystemButtonFace")
            toggle_btn.configure(text="🌙")

    # إنشاء النافذة
    root = tk.Tk()
    root.title("Gestion des absence")
    root.geometry("1000x600")
    root.state('zoomed')

    # إعداد الخط
    font_large = ("Arial", 24, "bold")
    font_button = ("Arial", 16)
    dark_mode = False

    # إطار رئيسي لتوسيط المحتوى
    main_frame = tk.Frame(root)
    main_frame.place(relx=0.5, rely=0.5, anchor='center')

    # العنوان
    label_title = tk.Label(main_frame, text="OFPPT ISTA NTIC SYBA", font=font_large)
    label_title.pack(pady=20)

    # رسم دائرة
    canvas = tk.Canvas(main_frame, width=300, height=300)
    canvas.pack(pady=20)
    circle = canvas.create_oval(10, 10, 290, 290, width=2)

    # تحميل صورة الشعار وإضافتها داخل الدائرة
    logo_img = tk.PhotoImage(file="ofppt-logo.png")  # تأكد من وجود الصورة بنفس المجلد
    canvas.create_image(150, 150, image=logo_img)  # وسط الدائرة
    root.logo_img = logo_img  # حفظ الصورة لمنع حذفها من الذاكرة

    # الإطارات للأزرار
    buttons_frame = tk.Frame(main_frame)
    buttons_frame.pack(pady=20)

    style = ttk.Style()
    style.configure("TButton", font=font_button, padding=10)

    btn_infos = ttk.Button(buttons_frame, text="Infos de stagiaire", command=open_infos, width=20)
    btn_infos.grid(row=0, column=0, padx=20)

    btn_absence = ttk.Button(buttons_frame, text="gestion d'absence", width=20)
    btn_absence.grid(row=0, column=1, padx=20)

    toggle_btn = ttk.Button(main_frame, text="🌙 Mode Sombre", command=toggle_dark_mode, width=2)
    toggle_btn.pack(pady=20)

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

        tk.Button(btn_frame, text="Ajouter", font=("Arial", 12), bg="#009688", fg="white", command=self.add_student).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Modifier", font=("Arial", 12), bg="#00796b", fg="white", command=self.update_student).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Supprimer", font=("Arial", 12), bg="#004d40", fg="white", command=self.delete_student).pack(side="left", padx=5)

        self.tree = ttk.Treeview(self.window, columns=("id", "nom", "prenom", "classe"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col.capitalize())
        self.tree.pack(side="right", fill="both", expand=True, padx=10, pady=10)
        self.tree.bind("<<TreeviewSelect>>", self.on_tree_select)

        tk.Button(self.window, text="⏪ Retour", font=("Arial", 12), bg="#263238", fg="white", command=self.retour).place(x=10, y=500)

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
                    date DATE NOT NULL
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

            # Absence
            tk.Label(left_frame, text="Absent(e)", fg="white", bg="#1c1c1c", font=("Segoe UI", 10)).grid(row=3,
                                                                                                         column=0,
                                                                                                         sticky="w")
            self.absent_combo = ttk.Combobox(left_frame, values=["Oui", "Non"])
            self.absent_combo.grid(row=3, column=1, pady=5)

            # Motif
            tk.Label(left_frame, text="Motif", fg="white", bg="#1c1c1c", font=("Segoe UI", 10)).grid(row=4, column=0,
                                                                                                     sticky="w")
            self.motif_entry = tk.Entry(left_frame, bg="#2e2e2e", fg="white", insertbackground="white")
            self.motif_entry.grid(row=4, column=1, pady=5)

            # Statut
            tk.Label(left_frame, text="Statut", fg="white", bg="#1c1c1c", font=("Segoe UI", 10)).grid(row=5, column=0,
                                                                                                      sticky="w")
            self.statut_combo = ttk.Combobox(left_frame, values=["Justifiée", "Non justifiée"])
            self.statut_combo.grid(row=5, column=1, pady=5)

            # Date
            tk.Label(left_frame, text="Date", fg="white", bg="#1c1c1c", font=("Segoe UI", 10)).grid(row=6, column=0,
                                                                                                    sticky="w")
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

            tk.Label(search_frame, text="Rechercher", fg="white", bg="#1c1c1c").grid(row=1, column=0, sticky="w",
                                                                                     padx=(10, 0))
            self.search_entry = tk.Entry(search_frame, bg="#2e2e2e", fg="white", insertbackground="white")
            self.search_entry.grid(row=1, column=1, padx=5)
            self.search_entry.bind("<KeyRelease>", lambda event: self.search_student())

            tk.Label(search_frame, text="Classe", fg="white", bg="#1c1c1c").grid(row=0, column=0, sticky="w",
                                                                                 padx=(10, 0))
            self.classe_search_combo = ttk.Combobox(search_frame, values=["1ère", "2ème", "3ème"])
            self.classe_search_combo.grid(row=0, column=1, padx=5)
            self.classe_search_combo.bind("<<ComboboxSelected>>", lambda event: self.search_student())

            # Table
            self.tree = ttk.Treeview(right_frame,
                                     columns=("ID", "Nom", "Classe", "Absent(e)", "Motif", "Statut", "Date"),
                                     show="headings")
            for col in ("ID", "Nom", "Classe", "Absent(e)", "Motif", "Statut", "Date"):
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
                    "INSERT INTO etudiants (nom, classe, absent, motif, statut, date) VALUES (?, ?, ?, ?, ?, ?)",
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
                self.tree.insert("", "end", values=row)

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
    root = tk.Tk()
    app = ApplicationPrincipale(root)
    root.mainloop()
