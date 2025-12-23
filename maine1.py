import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime
import os

# Import our custom modules
from database import create_database
from maine import MainWindow

def main():
    # Create database if it doesn't exist
    if not os.path.exists('absence.db'):
        create_database()
    
    # Create main application window
    root = tk.Tk()
    root.title("Gestion des absences")
    root.geometry("800x600")
    root.minsize(800, 600)
    
    # Set application style
    style = ttk.Style()
    style.theme_use('clam')
    
    # Configure styles
    style.configure('TFrame', background='#f5f5f5')
    style.configure('TLabel', background='#f5f5f5', font=('Arial', 10))
    style.configure('TButton', font=('Arial', 10))
    style.configure('Header.TLabel', font=('Arial', 12, 'bold'))
    style.configure('Title.TLabel', font=('Arial', 14, 'bold'))
    
    # Start the main application window
    app = MainWindow(root)
    
    # Start the application
    root.mainloop()

if __name__ == "__main__":
    main()