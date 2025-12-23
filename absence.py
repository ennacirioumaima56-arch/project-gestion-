import tkinter as tk
from tkinter import ttk, messagebox
import database as db
from datetime import datetime

class AbsenceManagementFrame(ttk.Frame):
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
        self.load_absences()
    
    def create_header(self):
        """Create the header section"""
        header_frame = ttk.Frame(self)
        header_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Title
        title_label = ttk.Label(header_frame, text="Gestion d'absence", 
                               font=('Arial', 14, 'bold'))
        title_label.pack(side=tk.LEFT)
        
        # Close button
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
        """Create the absences table"""
        # Create frame for table
        table_frame = ttk.Frame(self)
        table_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Absences table with columns
        columns = ('id', 'nom_complet', 'date_absence', 'motif', 'statut')
        self.absence_table = ttk.Treeview(table_frame, columns=columns, show='headings',
                                        yscrollcommand=scrollbar.set)
        
        # Define headings
        self.absence_table.heading('id', text='Id')
        self.absence_table.heading('nom_complet', text='Nom complet')
        self.absence_table.heading('date_absence', text="Date d'absence")
        self.absence_table.heading('motif', text='Motif')
        self.absence_table.heading('statut', text='Statut')
        
        # Define columns
        self.absence_table.column('id', width=50, anchor=tk.CENTER)
        self.absence_table.column('nom_complet', width=200)
        self.absence_table.column('date_absence', width=150)
        self.absence_table.column('motif', width=150)
        self.absence_table.column('statut', width=100)
        
        # Pack table
        self.absence_table.pack(fill=tk.BOTH, expand=True)
        
        # Configure scrollbar
        scrollbar.config(command=self.absence_table.yview)
        
        # Bind selection event
        self.absence_table.bind('<<TreeviewSelect>>', self.on_absence_select)
    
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
        """Create the absence form"""
        form_frame = ttk.LabelFrame(self, text="Détails de l'absence", padding=10)
        form_frame.pack(fill=tk.X, pady=10)
        
        # Create a grid layout for form fields
        form_grid = ttk.Frame(form_frame)
        form_grid.pack(fill=tk.X, pady=5)
        
        # Student selection
        ttk.Label(form_grid, text="Etudiant:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
        
        # Get all students for the combobox
        students = db.get_students()
        student_names = [f"{s['id']} - {s['nom']} {s['prenom']}" for s in students]
        
        self.student_var = tk.StringVar()
        self.student_combo = ttk.Combobox(form_grid, textvariable=self.student_var, 
                                        values=student_names, width=30)
        self.student_combo.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=5, pady=5)
        
        # Date d'absence (Absence date)
        ttk.Label(form_grid, text="Date d'absence:").grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)
        self.date_var = tk.StringVar()
        self.date_entry = ttk.Entry(form_grid, textvariable=self.date_var)
        self.date_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=5, pady=5)
        
        # Date format helper text
        date_help = ttk.Label(form_grid, text="Format: YYYY-MM-DD", 
                            font=('Arial', 8), foreground='gray')
        date_help.grid(row=2, column=1, sticky=tk.W, padx=5)
        
        # Motif (Reason)
        ttk.Label(form_grid, text="Motif:").grid(row=0, column=2, sticky=tk.W, padx=5, pady=5)
        self.motif_var = tk.StringVar()
        
        motif_values = ['', 'maladie', 'familial', 'autre']
        self.motif_combo = ttk.Combobox(form_grid, textvariable=self.motif_var, 
                                      values=motif_values, width=15)
        self.motif_combo.grid(row=0, column=3, sticky=tk.W, padx=5, pady=5)
        
        # Statut (Status)
        ttk.Label(form_grid, text="Statut:").grid(row=1, column=2, sticky=tk.W, padx=5, pady=5)
        self.statut_var = tk.StringVar()
        
        statut_values = ['', 'justifiée', 'non justifiée']
        self.statut_combo = ttk.Combobox(form_grid, textvariable=self.statut_var, 
                                       values=statut_values, width=15)
        self.statut_combo.grid(row=1, column=3, sticky=tk.W, padx=5, pady=5)
        
        # Make the grid columns expandable
        form_grid.columnconfigure(1, weight=1)
        form_grid.columnconfigure(3, weight=1)
        
        # Hidden ID field for editing
        self.absence_id_var = tk.StringVar()
        self.student_id_var = tk.StringVar()  # To store just the student ID
    
    def create_action_buttons(self):
        """Create the action buttons for CRUD operations"""
        button_frame = ttk.Frame(self)
        button_frame.pack(fill=tk.X, pady=10)
        
        # Style for the buttons
        style = ttk.Style()
        style.configure('Action.TButton', font=('Arial', 10))
        
        # Add button
        self.add_btn = ttk.Button(button_frame, text="Ajouter", style='Action.TButton',
                                command=self.add_absence)
        self.add_btn.pack(side=tk.LEFT, padx=5)
        
        # Update button
        self.update_btn = ttk.Button(button_frame, text="Modifier", style='Action.TButton',
                                   command=self.update_absence)
        self.update_btn.pack(side=tk.LEFT, padx=5)
        
        # Delete button
        self.delete_btn = ttk.Button(button_frame, text="Supprimer", style='Action.TButton',
                                   command=self.delete_absence)
        self.delete_btn.pack(side=tk.LEFT, padx=5)
        
        # Clear button
        self.clear_btn = ttk.Button(button_frame, text="Effacer", style='Action.TButton',
                                  command=self.clear_form)
        self.clear_btn.pack(side=tk.RIGHT, padx=5)
    
    def load_absences(self):
        """Load absences data into the table"""
        # Clear existing items
        for i in self.absence_table.get_children():
            self.absence_table.delete(i)
        
        # Get absences, filtered if needed
        absences = db.get_absences(self.current_filter)
        
        # Calculate pagination
        total_absences = len(absences)
        start_idx = self.current_page * self.page_size
        end_idx = min(start_idx + self.page_size, total_absences)
        
        # Add absences to the table
        for absence in absences[start_idx:end_idx]:
            self.absence_table.insert('', tk.END, values=(
                absence['id'],
                f"{absence['nom']} {absence['prenom']}",
                absence['date_absence'],
                absence['motif'],
                absence['statut']
            ))
        
        # Update pagination controls
        self.page_label.config(text=f"Page {self.current_page + 1}")
        self.prev_btn.config(state=tk.NORMAL if self.current_page > 0 else tk.DISABLED)
        self.next_btn.config(state=tk.NORMAL if end_idx < total_absences else tk.DISABLED)
    
    def on_filter_change(self, event):
        """Handle filter change event"""
        self.current_filter = self.filter_combo.get()
        self.current_page = 0  # Reset to first page
        self.load_absences()
        
        # Also update student dropdown to filter by the selected class
        students = db.get_students(self.current_filter)
        student_names = [f"{s['id']} - {s['nom']} {s['prenom']}" for s in students]
        self.student_combo['values'] = student_names
    
    def on_absence_select(self, event):
        """Handle absence selection event"""
        selected_items = self.absence_table.selection()
        if not selected_items:
            return
        
        # Get the first selected item
        item = selected_items[0]
        absence_id = self.absence_table.item(item, 'values')[0]
        
        # Get the full absence data from the database
        absences = db.get_absences()
        absence = next((a for a in absences if str(a['id']) == str(absence_id)), None)
        
        if absence:
            # Set the absence ID for editing
            self.absence_id_var.set(absence['id'])
            
            # Set student ID and update combobox
            self.student_id_var.set(absence['student_id'])
            student_text = f"{absence['student_id']} - {absence['nom']} {absence['prenom']}"
            self.student_var.set(student_text)
            
            # Set other fields
            self.date_var.set(absence['date_absence'])
            self.motif_var.set(absence['motif'])
            self.statut_var.set(absence['statut'])
    
    def clear_form(self):
        """Clear the form fields"""
        self.absence_id_var.set('')
        self.student_id_var.set('')
        self.student_var.set('')
        self.date_var.set('')
        self.motif_var.set('')
        self.statut_var.set('')
    
    def validate_form(self):
        """Validate form data"""
        # Check student selection
        if not self.student_var.get():
            messagebox.showerror("Erreur de validation", "Veuillez sélectionner un étudiant")
            return False
        
        # Extract student ID from selection
        try:
            student_id = self.student_var.get().split(' - ')[0]
            self.student_id_var.set(student_id)
        except:
            messagebox.showerror("Erreur de validation", 
                                "Format de sélection d'étudiant invalide")
            return False
        
        # Check date
        if not self.date_var.get():
            messagebox.showerror("Erreur de validation", 
                                "La date d'absence est obligatoire")
            return False
        
        # Validate date format
        try:
            datetime.strptime(self.date_var.get(), '%Y-%m-%d')
        except ValueError:
            messagebox.showerror("Erreur de validation", 
                                "Format de date invalide. Utilisez YYYY-MM-DD")
            return False
        
        return True
    
    def add_absence(self):
        """Add a new absence"""
        if not self.validate_form():
            return
        
        # Get form data
        student_id = int(self.student_id_var.get())
        date_absence = self.date_var.get()
        motif = self.motif_var.get()
        statut = self.statut_var.get()
        
        # Add absence to database
        db.add_absence(student_id, date_absence, motif, statut)
        
        # Clear form and reload data
        self.clear_form()
        self.load_absences()
        
        messagebox.showinfo("Succès", "Absence ajoutée avec succès")
    
    def update_absence(self):
        """Update the selected absence"""
        if not self.absence_id_var.get():
            messagebox.showerror("Erreur", "Aucune absence sélectionnée")
            return
        
        if not self.validate_form():
            return
        
        # Get form data
        absence_id = int(self.absence_id_var.get())
        date_absence = self.date_var.get()
        motif = self.motif_var.get()
        statut = self.statut_var.get()
        
        # Update absence in database
        db.update_absence(absence_id, date_absence, motif, statut)
        
        # Clear form and reload data
        self.clear_form()
        self.load_absences()
        
        messagebox.showinfo("Succès", "Absence mise à jour avec succès")
    
    def delete_absence(self):
        """Delete the selected absence"""
        if not self.absence_id_var.get():
            messagebox.showerror("Erreur", "Aucune absence sélectionnée")
            return
        
        # Confirm deletion
        if not messagebox.askyesno("Confirmation", 
                                "Êtes-vous sûr de vouloir supprimer cette absence?"):
            return
        
        # Delete absence from database
        absence_id = int(self.absence_id_var.get())
        db.delete_absence(absence_id)
        
        # Clear form and reload data
        self.clear_form()
        self.load_absences()
        
        messagebox.showinfo("Succès", "Absence supprimée avec succès")
    
    def previous_page(self):
        """Go to the previous page"""
        if self.current_page > 0:
            self.current_page -= 1
            self.load_absences()
    
    def next_page(self):
        """Go to the next page"""
        total_absences = len(db.get_absences(self.current_filter))
        total_pages = (total_absences + self.page_size - 1) // self.page_size
        
        if self.current_page < total_pages - 1:
            self.current_page += 1
            self.load_absences()