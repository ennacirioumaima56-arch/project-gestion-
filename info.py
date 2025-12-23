import tkinter as tk
from tkinter import ttk, messagebox
import database as db

class StudentInfoFrame(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent, padding=10)
        self.pack(fill=tk.BOTH, expand=True)
        
        self.current_page = 0
        self.page_size = 10
        self.current_filter = ""
        
        # Create main layout
        self.create_header()
        self.create_filter_controls()
        self.create_table()
        self.create_navigation_controls()
        self.create_form()
        self.create_action_buttons()
        
        # Load initial data
        self.load_students()
    
    def create_header(self):
        """Create the header section"""
        header_frame = ttk.Frame(self)
        header_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Title
        title_label = ttk.Label(header_frame, text="Infos de stagiaire", 
                               font=('Arial', 14, 'bold'))
        title_label.pack(side=tk.LEFT)
        
        # Close button to return to main view
        close_btn = ttk.Button(header_frame, text="×", width=3,
                              command=self.master.master.show_main_view)
        close_btn.pack(side=tk.RIGHT)
    
    def create_filter_controls(self):
        """Create the filter controls"""
        filter_frame = ttk.Frame(self)
        filter_frame.pack(fill=tk.X, pady=5)
        
        # Back button
        back_btn = ttk.Button(filter_frame, text="←")
        back_btn.pack(side=tk.LEFT)
        
        # Class filter combobox
        classes = db.get_classes()
        filter_var = tk.StringVar()
        
        # Label for the filter
        filter_label = ttk.Label(filter_frame, text="Classe:")
        filter_label.pack(side=tk.LEFT, padx=(20, 5))
        
        self.filter_combo = ttk.Combobox(filter_frame, textvariable=filter_var, 
                                       values=classes, width=15)
        self.filter_combo.pack(side=tk.LEFT)
        self.filter_combo.bind("<<ComboboxSelected>>", self.on_filter_change)
        
        # Forward button
        forward_btn = ttk.Button(filter_frame, text="→")
        forward_btn.pack(side=tk.RIGHT)
    
    def create_table(self):
        """Create the students table"""
        # Create frame for table
        table_frame = ttk.Frame(self)
        table_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Student table with columns
        columns = ('id', 'nom', 'prenom', 'age', 'classe')
        self.student_table = ttk.Treeview(table_frame, columns=columns, show='headings',
                                        yscrollcommand=scrollbar.set)
        
        # Define headings
        self.student_table.heading('id', text='Id')
        self.student_table.heading('nom', text='Nom')
        self.student_table.heading('prenom', text='Prenom')
        self.student_table.heading('age', text='Age')
        self.student_table.heading('classe', text='Classe')
        
        # Define columns
        self.student_table.column('id', width=50, anchor=tk.CENTER)
        self.student_table.column('nom', width=150)
        self.student_table.column('prenom', width=150)
        self.student_table.column('age', width=50, anchor=tk.CENTER)
        self.student_table.column('classe', width=100)
        
        # Pack table
        self.student_table.pack(fill=tk.BOTH, expand=True)
        
        # Configure scrollbar
        scrollbar.config(command=self.student_table.yview)
        
        # Bind selection event
        self.student_table.bind('<<TreeviewSelect>>', self.on_student_select)
    
    def create_navigation_controls(self):
        """Create the pagination controls"""
        nav_frame = ttk.Frame(self)
        nav_frame.pack(fill=tk.X, pady=5)
        
        # Previous page button
        self.prev_btn = ttk.Button(nav_frame, text="Précédent", 
                                 command=self.previous_page)
        self.prev_btn.pack(side=tk.LEFT)
        
        # Page indicator label
        self.page_label = ttk.Label(nav_frame, text="Page 1")
        self.page_label.pack(side=tk.LEFT, padx=10)
        
        # Next page button
        self.next_btn = ttk.Button(nav_frame, text="Suivant", 
                                 command=self.next_page)
        self.next_btn.pack(side=tk.LEFT)
    
    def create_form(self):
        """Create the student form"""
        form_frame = ttk.LabelFrame(self, text="Détails de l'étudiant", padding=10)
        form_frame.pack(fill=tk.X, pady=10)
        
        # Create a grid layout for form fields
        form_grid = ttk.Frame(form_frame)
        form_grid.pack(fill=tk.X, pady=5)
        
        # Nom (Name)
        ttk.Label(form_grid, text="Nom:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
        self.nom_var = tk.StringVar()
        self.nom_entry = ttk.Entry(form_grid, textvariable=self.nom_var)
        self.nom_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=5, pady=5)
        
        # Prenom (First name)
        ttk.Label(form_grid, text="Prenom:").grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)
        self.prenom_var = tk.StringVar()
        self.prenom_entry = ttk.Entry(form_grid, textvariable=self.prenom_var)
        self.prenom_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=5, pady=5)
        
        # Age
        ttk.Label(form_grid, text="Age:").grid(row=0, column=2, sticky=tk.W, padx=5, pady=5)
        self.age_var = tk.StringVar()
        self.age_entry = ttk.Entry(form_grid, textvariable=self.age_var, width=5)
        self.age_entry.grid(row=0, column=3, sticky=tk.W, padx=5, pady=5)
        
        # Classe (Class)
        ttk.Label(form_grid, text="Classe:").grid(row=1, column=2, sticky=tk.W, padx=5, pady=5)
        self.classe_var = tk.StringVar()
        
        classes = db.get_classes()
        self.classe_entry = ttk.Combobox(form_grid, textvariable=self.classe_var, values=classes)
        self.classe_entry.grid(row=1, column=3, sticky=tk.W, padx=5, pady=5)
        
        # Make the grid columns expandable
        form_grid.columnconfigure(1, weight=1)
        form_grid.columnconfigure(3, weight=1)
        
        # Hidden ID field for editing
        self.student_id_var = tk.StringVar()
    
    def create_action_buttons(self):
        """Create the action buttons for CRUD operations"""
        button_frame = ttk.Frame(self)
        button_frame.pack(fill=tk.X, pady=10)
        
        # Style for the buttons
        style = ttk.Style()
        style.configure('Action.TButton', font=('Arial', 10))
        
        # Add button
        self.add_btn = ttk.Button(button_frame, text="Ajouter", style='Action.TButton',
                                command=self.add_student)
        self.add_btn.pack(side=tk.LEFT, padx=5)
        
        # Update button
        self.update_btn = ttk.Button(button_frame, text="Modifier", style='Action.TButton',
                                   command=self.update_student)
        self.update_btn.pack(side=tk.LEFT, padx=5)
        
        # Delete button
        self.delete_btn = ttk.Button(button_frame, text="Supprimer", style='Action.TButton',
                                   command=self.delete_student)
        self.delete_btn.pack(side=tk.LEFT, padx=5)
        
        # Clear button
        self.clear_btn = ttk.Button(button_frame, text="Effacer", style='Action.TButton',
                                  command=self.clear_form)
        self.clear_btn.pack(side=tk.RIGHT, padx=5)
    
    def load_students(self):
        """Load students data into the table"""
        # Clear existing items
        for i in self.student_table.get_children():
            self.student_table.delete(i)
        
        # Get students, filtered if needed
        students = db.get_students(self.current_filter)
        
        # Calculate pagination
        total_students = len(students)
        start_idx = self.current_page * self.page_size
        end_idx = min(start_idx + self.page_size, total_students)
        
        # Add students to the table
        for student in students[start_idx:end_idx]:
            self.student_table.insert('', tk.END, values=(
                student['id'],
                student['nom'],
                student['prenom'],
                student['age'],
                student['classe']
            ))
        
        # Update pagination controls
        self.page_label.config(text=f"Page {self.current_page + 1}")
        self.prev_btn.config(state=tk.NORMAL if self.current_page > 0 else tk.DISABLED)
        self.next_btn.config(state=tk.NORMAL if end_idx < total_students else tk.DISABLED)
    
    def on_filter_change(self, event):
        """Handle filter change event"""
        self.current_filter = self.filter_combo.get()
        self.current_page = 0  # Reset to first page
        self.load_students()
    
    def on_student_select(self, event):
        """Handle student selection event"""
        selected_items = self.student_table.selection()
        if not selected_items:
            return
        
        # Get the first selected item
        item = selected_items[0]
        values = self.student_table.item(item, 'values')
        
        # Fill the form with selected student data
        self.student_id_var.set(values[0])
        self.nom_var.set(values[1])
        self.prenom_var.set(values[2])
        self.age_var.set(values[3])
        self.classe_var.set(values[4])
    
    def clear_form(self):
        """Clear the form fields"""
        self.student_id_var.set('')
        self.nom_var.set('')
        self.prenom_var.set('')
        self.age_var.set('')
        self.classe_var.set('')
    
    def validate_form(self):
        """Validate form data"""
        # Check required fields
        if not self.nom_var.get() or not self.prenom_var.get() or not self.classe_var.get():
            messagebox.showerror("Erreur de validation", 
                                "Les champs Nom, Prénom et Classe sont obligatoires")
            return False
        
        # Validate age
        try:
            if self.age_var.get():
                age = int(self.age_var.get())
                if age < 10 or age > 100:
                    messagebox.showerror("Erreur de validation", 
                                        "L'âge doit être compris entre 10 et 100")
                    return False
        except ValueError:
            messagebox.showerror("Erreur de validation", 
                                "L'âge doit être un nombre entier")
            return False
        
        return True
    
    def add_student(self):
        """Add a new student"""
        if not self.validate_form():
            return
        
        # Get form data
        nom = self.nom_var.get()
        prenom = self.prenom_var.get()
        age = int(self.age_var.get()) if self.age_var.get() else 0
        classe = self.classe_var.get()
        
        # Add student to database
        db.add_student(nom, prenom, age, classe)
        
        # Clear form and reload data
        self.clear_form()
        self.load_students()
        
        messagebox.showinfo("Succès", "Étudiant ajouté avec succès")
    
    def update_student(self):
        """Update the selected student"""
        if not self.student_id_var.get():
            messagebox.showerror("Erreur", "Aucun étudiant sélectionné")
            return
        
        if not self.validate_form():
            return
        
        # Get form data
        student_id = int(self.student_id_var.get())
        nom = self.nom_var.get()
        prenom = self.prenom_var.get()
        age = int(self.age_var.get()) if self.age_var.get() else 0
        classe = self.classe_var.get()
        
        # Update student in database
        db.update_student(student_id, nom, prenom, age, classe)
        
        # Clear form and reload data
        self.clear_form()
        self.load_students()
        
        messagebox.showinfo("Succès", "Étudiant mis à jour avec succès")
    
    def delete_student(self):
        """Delete the selected student"""
        if not self.student_id_var.get():
            messagebox.showerror("Erreur", "Aucun étudiant sélectionné")
            return
        
        # Confirm deletion
        if not messagebox.askyesno("Confirmation", 
                                "Êtes-vous sûr de vouloir supprimer cet étudiant? Toutes ses absences seront également supprimées."):
            return
        
        # Delete student from database
        student_id = int(self.student_id_var.get())
        db.delete_student(student_id)
        
        # Clear form and reload data
        self.clear_form()
        self.load_students()
        
        messagebox.showinfo("Succès", "Étudiant supprimé avec succès")
    
    def previous_page(self):
        """Go to the previous page"""
        if self.current_page > 0:
            self.current_page -= 1
            self.load_students()
    
    def next_page(self):
        """Go to the next page"""
        total_students = len(db.get_students(self.current_filter))
        total_pages = (total_students + self.page_size - 1) // self.page_size
        
        if self.current_page < total_pages - 1:
            self.current_page += 1
            self.load_students()