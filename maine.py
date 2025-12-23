import tkinter as tk
from tkinter import ttk
from info import StudentInfoFrame
from absence import AbsenceManagementFrame
import os

class MainWindow:
    def __init__(self, master):
        self.master = master
        self.master.configure(bg='#f5f5f5')
        
        # Set window icon if available
        try:
            self.master.iconbitmap('assets/icon.ico')
        except:
            pass
        
        # Create a frame for the main content
        self.main_frame = ttk.Frame(self.master, padding=20)
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create a title bar with minimize, maximize and close buttons
        self.create_title_bar()
        
        # Create the header section
        self.create_header()
        
        # Create the navigation frame
        self.create_navigation()
        
        # Create a frame for the current view
        self.content_frame = ttk.Frame(self.main_frame)
        self.content_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Initialize with the main view
        self.show_main_view()
        
    def create_title_bar(self):
        """Create a custom title bar"""
        title_bar = tk.Frame(self.master, bg='#3a7ebf', height=30)
        title_bar.pack(fill=tk.X, side=tk.TOP)
        
        title_label = tk.Label(title_bar, text="Gestion des absences", bg='#3a7ebf', fg='white', font=('Arial', 10))
        title_label.pack(side=tk.LEFT, padx=10)
        
        # Close button
        close_btn = tk.Button(title_bar, text="×", bg='#3a7ebf', fg='white', bd=0, font=('Arial', 12), 
                             command=self.master.destroy)
        close_btn.pack(side=tk.RIGHT)
        
        # Maximize button
        max_btn = tk.Button(title_bar, text="□", bg='#3a7ebf', fg='white', bd=0, font=('Arial', 10),
                           command=self.toggle_maximize)
        max_btn.pack(side=tk.RIGHT)
        
        # Minimize button
        min_btn = tk.Button(title_bar, text="_", bg='#3a7ebf', fg='white', bd=0, font=('Arial', 10),
                           command=self.master.iconify)
        min_btn.pack(side=tk.RIGHT)
        
        # Bind dragging events to the title bar
        title_bar.bind('<Button-1>', self.start_drag)
        title_bar.bind('<B1-Motion>', self.drag_window)
        
    def start_drag(self, event):
        self.x = event.x
        self.y = event.y
        
    def drag_window(self, event):
        x = self.master.winfo_pointerx() - self.x
        y = self.master.winfo_pointery() - self.y
        self.master.geometry(f"+{x}+{y}")
        
    def toggle_maximize(self):
        """Toggle between maximized and normal state"""
        if self.master.state() == 'normal':
            self.master.state('zoomed')
        else:
            self.master.state('normal')
    
    def create_header(self):
        """Create the header with institution name and logo"""
        header_frame = ttk.Frame(self.main_frame)
        header_frame.pack(fill=tk.X, pady=10)
        
        # Institution name
        institution_label = ttk.Label(header_frame, text="OFPPT ISTA NTIC SYBA", 
                                     font=('Arial', 18, 'bold'))
        institution_label.pack(pady=5)
        
        # Create a canvas for the circle
        canvas = tk.Canvas(header_frame, width=100, height=100, 
                          bg='#f5f5f5', highlightthickness=0)
        canvas.pack(pady=5)
        
        # Draw a circle in the canvas
        canvas.create_oval(10, 10, 90, 90, outline='#3a7ebf', width=2)
        
    def create_navigation(self):
        """Create the navigation buttons"""
        nav_frame = ttk.Frame(self.main_frame)
        nav_frame.pack(fill=tk.X, pady=10)
        
        # Style for the buttons
        style = ttk.Style()
        style.configure('Nav.TButton', font=('Arial', 11))
        
        # Student Info button
        self.info_btn = ttk.Button(nav_frame, text="Infos de stagiaire",
                                         style='Nav.TButton',
                                         command=self.show_student_info())
        self.info_btn.pack(side=tk.LEFT, padx=10)
        
        # Absence Management button
        self.absence_btn = ttk.Button(nav_frame, text="Gestion d'absence", 
                                    style='Nav.TButton',
                                    command=self.show_absence_management())
        self.absence_btn.pack(side=tk.RIGHT, padx=10)
    
    def clear_content(self):
        """Clear the content frame"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()
    
    def show_main_view(self):
        """Show the main welcome view"""
        self.clear_content()
        
        welcome_frame = ttk.Frame(self.content_frame)
        welcome_frame.pack(fill=tk.BOTH, expand=True)
        
        welcome_label = ttk.Label(welcome_frame, 
                                text="Bienvenue dans le système de gestion des absences",
                                font=('Arial', 16, 'bold'))
        welcome_label.pack(pady=20)
        
        instruction_label = ttk.Label(welcome_frame,
                                    text="Veuillez sélectionner une option de navigation ci-dessus",
                                    font=('Arial', 12))
        instruction_label.pack(pady=10)
        
    def show_student_info(self):
        """Show the student information view"""
        self.clear_content()
        StudentInfoFrame(self.content_frame)
    
    def show_absence_management(self):
        """Show the absence management view"""

        AbsenceManagementFrame(self.content_frame)