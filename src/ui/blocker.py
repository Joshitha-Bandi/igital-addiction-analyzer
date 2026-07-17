import customtkinter as ctk
import time
import threading

class BlockerOverlay(ctk.CTkToplevel):
    def __init__(self, master, duration=60):
        super().__init__(master)
        
        self.duration = duration
        self.remaining = duration
        
        self.title("Usage Limit Exceeded")
        self.attributes('-fullscreen', True)
        self.attributes('-topmost', True)
        self.configure(fg_color="#0F172A")
        
        # Prevent closing
        self.protocol("WM_DELETE_WINDOW", self.disable_event)
        
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(4, weight=1)
        self.grid_columnconfigure(0, weight=1)
        
        ctk.CTkLabel(self, text="Take a Break!", font=("Arial", 40, "bold"), text_color="#F8FAFC").grid(row=1, column=0, pady=20)
        ctk.CTkLabel(self, text="You have exceeded your healthy screen time limit.", font=("Arial", 20), text_color="#94A3B8").grid(row=2, column=0, pady=10)
        
        self.timer_label = ctk.CTkLabel(self, text=self.format_time(self.remaining), font=("Arial", 60, "bold"), text_color="#38BDF8")
        self.timer_label.grid(row=3, column=0, pady=40)
        
        self.update_timer()

    def disable_event(self):
        pass

    def update_timer(self):
        if self.remaining > 0:
            self.timer_label.configure(text=self.format_time(self.remaining))
            self.remaining -= 1
            self.after(1000, self.update_timer)
        else:
            self.destroy()

    def format_time(self, seconds):
        m, s = divmod(seconds, 60)
        h, m = divmod(m, 60)
        if h > 0:
            return f"{int(h):02d}:{int(m):02d}:{int(s):02d}"
        return f"{int(m):02d}:{int(s):02d}"
