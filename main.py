import customtkinter as ctk
import sys
import os

# Ensure the root directory is on the path for absolute imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.models import init_db
from src.ui.app import AppWindow

def main():
    # Initialize the database
    init_db()

    # Configure CustomTkinter
    ctk.set_appearance_mode("Light")  # White interface as requested
    ctk.set_default_color_theme("blue")  # We'll customize colors in the app

    # Create and run the application
    app = AppWindow()
    app.mainloop()

if __name__ == "__main__":
    main()
