import customtkinter as ctk
from src.models.student import StudentModel

class BaseAuthFrame(ctk.CTkFrame):
    def __init__(self, master, bg_color="#FFFFFF"):
        super().__init__(master, fg_color=bg_color, corner_radius=0)
        
        # Centering configuration
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(2, weight=1)
        
        self.content_frame = ctk.CTkFrame(self, fg_color="#F8FAFC", corner_radius=15)
        self.content_frame.grid(row=1, column=1, padx=20, pady=20, sticky="nsew")
        self.content_frame.grid_columnconfigure(0, weight=1)

class LoginFrame(BaseAuthFrame):
    def __init__(self, master, show_frame_callback, login_success_callback):
        super().__init__(master)
        self.show_frame = show_frame_callback
        self.login_success = login_success_callback
        
        # Title
        ctk.CTkLabel(self.content_frame, text="Welcome Back", font=("Arial", 24, "bold"), text_color="#1E293B").grid(row=0, column=0, pady=(30, 10))
        ctk.CTkLabel(self.content_frame, text="Login to your account", font=("Arial", 14), text_color="#64748B").grid(row=1, column=0, pady=(0, 20))
        
        # Inputs
        self.username_entry = ctk.CTkEntry(self.content_frame, placeholder_text="Username", width=250, height=40)
        self.username_entry.grid(row=2, column=0, pady=(0, 15))
        
        self.password_entry = ctk.CTkEntry(self.content_frame, placeholder_text="Password", show="*", width=250, height=40)
        self.password_entry.grid(row=3, column=0, pady=(0, 20))
        
        # Error Label
        self.error_label = ctk.CTkLabel(self.content_frame, text="", text_color="red")
        self.error_label.grid(row=4, column=0)
        
        # Login Button
        self.login_btn = ctk.CTkButton(
            self.content_frame, text="Login", width=250, height=40,
            fg_color="#2563EB", hover_color="#1D4ED8", command=self.handle_login
        )
        self.login_btn.grid(row=5, column=0, pady=(0, 15))
        
        # Register switch
        self.register_btn = ctk.CTkButton(
            self.content_frame, text="Don't have an account? Register", width=250, height=30,
            fg_color="transparent", text_color="#2563EB", hover_color="#F1F5F9",
            command=lambda: self.show_frame("RegisterFrame")
        )
        self.register_btn.grid(row=6, column=0, pady=(0, 30))

    def handle_login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        if not username or not password:
            self.error_label.configure(text="Please fill in all fields.")
            return
            
        user = StudentModel.login(username, password)
        if user:
            self.error_label.configure(text="")
            self.username_entry.delete(0, 'end')
            self.password_entry.delete(0, 'end')
            self.login_success(user)
        else:
            self.error_label.configure(text="Invalid credentials.")

class RegisterFrame(BaseAuthFrame):
    def __init__(self, master, show_frame_callback):
        super().__init__(master)
        self.show_frame = show_frame_callback
        
        # Title
        ctk.CTkLabel(self.content_frame, text="Create Account", font=("Arial", 24, "bold"), text_color="#1E293B").grid(row=0, column=0, pady=(30, 10))
        
        # Inputs
        self.fullname_entry = ctk.CTkEntry(self.content_frame, placeholder_text="Full Name", width=250, height=40)
        self.fullname_entry.grid(row=1, column=0, pady=(0, 15))
        
        self.username_entry = ctk.CTkEntry(self.content_frame, placeholder_text="Username", width=250, height=40)
        self.username_entry.grid(row=2, column=0, pady=(0, 15))
        
        self.password_entry = ctk.CTkEntry(self.content_frame, placeholder_text="Password", show="*", width=250, height=40)
        self.password_entry.grid(row=3, column=0, pady=(0, 20))
        
        # Error/Success Label
        self.msg_label = ctk.CTkLabel(self.content_frame, text="")
        self.msg_label.grid(row=4, column=0)
        
        # Register Button
        self.register_btn = ctk.CTkButton(
            self.content_frame, text="Register", width=250, height=40,
            fg_color="#0EA5E9", hover_color="#0284C7", command=self.handle_register
        )
        self.register_btn.grid(row=5, column=0, pady=(0, 15))
        
        # Login switch
        self.login_btn = ctk.CTkButton(
            self.content_frame, text="Already have an account? Login", width=250, height=30,
            fg_color="transparent", text_color="#2563EB", hover_color="#F1F5F9",
            command=lambda: self.show_frame("LoginFrame")
        )
        self.login_btn.grid(row=6, column=0, pady=(0, 30))

    def handle_register(self):
        fullname = self.fullname_entry.get()
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        if not fullname or not username or not password:
            self.msg_label.configure(text="Please fill all fields.", text_color="red")
            return
            
        success = StudentModel.register(username, password, fullname)
        if success:
            self.msg_label.configure(text="Registration successful! Please login.", text_color="green")
            self.fullname_entry.delete(0, 'end')
            self.username_entry.delete(0, 'end')
            self.password_entry.delete(0, 'end')
        else:
            self.msg_label.configure(text="Username already exists.", text_color="red")
