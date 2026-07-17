import customtkinter as ctk
from .auth import LoginFrame, RegisterFrame
from .dashboard import DashboardFrame
from src.services.monitor import MonitorService

class AppWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Digital Addiction Analyzer")
        self.geometry("1000x700")
        
        # Color definitions based on requirements
        self.PRIMARY_COLOR = "#2563EB"
        self.ACCENT_COLOR = "#0EA5E9"
        self.BG_COLOR = "#FFFFFF"
        self.TEXT_COLOR = "#333333"
        
        self.configure(fg_color=self.BG_COLOR)
        
        # Grid layout
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        
        self.frames = {}
        self.current_user = None
        self.monitor = MonitorService()
        
        # Initialize views
        self.setup_frames()
        self.show_frame("LoginFrame")

    def setup_frames(self):
        # Create frames
        self.frames["LoginFrame"] = LoginFrame(self, self.show_frame, self.on_login_success)
        self.frames["RegisterFrame"] = RegisterFrame(self, self.show_frame)
        self.frames["DashboardFrame"] = DashboardFrame(self, self.on_logout)
        
        # Grid them all in the same spot
        for frame in self.frames.values():
            frame.grid(row=0, column=0, sticky="nsew")

    def show_frame(self, frame_name):
        frame = self.frames[frame_name]
        frame.tkraise()

    def on_login_success(self, user_data):
        self.current_user = user_data
        self.monitor.start(user_data['id'])
        # Update dashboard with user data
        self.frames["DashboardFrame"].load_user_data(user_data)
        self.show_frame("DashboardFrame")
        
    def on_logout(self):
        self.monitor.stop()
        self.current_user = None
        self.show_frame("LoginFrame")
