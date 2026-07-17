import customtkinter as ctk
from src.charts.builder import ChartBuilder
from src.services.risk_analyzer import RiskAnalyzer
from src.models.usage import UsageModel
from src.models.sleep import SleepModel
from src.models.cgpa import CGPAModel
import datetime
from .blocker import BlockerOverlay

class DashboardFrame(ctk.CTkFrame):
    def __init__(self, master, logout_callback):
        super().__init__(master, fg_color="#F8FAFC", corner_radius=0)
        self.logout_callback = logout_callback
        self.current_user = None
        
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(1, weight=1)
        
        self.setup_sidebar()
        self.setup_main_area()

    def setup_sidebar(self):
        self.sidebar = ctk.CTkFrame(self, width=200, corner_radius=0, fg_color="#FFFFFF")
        self.sidebar.grid(row=0, column=0, rowspan=2, sticky="nsew")
        self.sidebar.grid_rowconfigure(4, weight=1)
        
        self.logo_label = ctk.CTkLabel(self.sidebar, text="DA Analyzer", font=("Arial", 20, "bold"), text_color="#2563EB")
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 30))
        
        self.user_label = ctk.CTkLabel(self.sidebar, text="User", font=("Arial", 14))
        self.user_label.grid(row=1, column=0, padx=20, pady=(0, 20))
        
        self.nav_overview = ctk.CTkButton(self.sidebar, text="Overview", fg_color="transparent", text_color="#333333", anchor="w", command=lambda: self.show_view("overview"))
        self.nav_overview.grid(row=2, column=0, padx=20, pady=5, sticky="ew")
        
        self.nav_data = ctk.CTkButton(self.sidebar, text="Enter Data", fg_color="transparent", text_color="#333333", anchor="w", command=lambda: self.show_view("data"))
        self.nav_data.grid(row=3, column=0, padx=20, pady=5, sticky="ew")
        
        # Test blocker
        self.nav_test_block = ctk.CTkButton(self.sidebar, text="Test Blocker", fg_color="#F59E0B", hover_color="#D97706", command=self.test_blocker)
        self.nav_test_block.grid(row=5, column=0, padx=20, pady=10, sticky="ew")
        
        self.export_btn = ctk.CTkButton(self.sidebar, text="Export PDF", fg_color="#10B981", hover_color="#059669", command=self.export_pdf)
        self.export_btn.grid(row=6, column=0, padx=20, pady=10, sticky="ew")
        
        self.logout_btn = ctk.CTkButton(self.sidebar, text="Logout", fg_color="#EF4444", hover_color="#DC2626", command=self.logout_callback)
        self.logout_btn.grid(row=7, column=0, padx=20, pady=20, sticky="ew")

    def setup_main_area(self):
        self.main_area = ctk.CTkFrame(self, fg_color="transparent")
        self.main_area.grid(row=0, column=1, rowspan=2, sticky="nsew", padx=20, pady=20)
        self.main_area.grid_rowconfigure(0, weight=1)
        self.main_area.grid_columnconfigure(0, weight=1)
        
        self.views = {}
        
        # Overview View
        self.views["overview"] = ctk.CTkScrollableFrame(self.main_area, fg_color="transparent")
        self.views["overview"].grid_columnconfigure((0, 1), weight=1)
        
        # Data View
        self.views["data"] = ctk.CTkFrame(self.main_area, fg_color="#FFFFFF", corner_radius=10)
        self.setup_data_view()

    def setup_data_view(self):
        frame = self.views["data"]
        frame.grid_columnconfigure((0, 1), weight=1)
        
        ctk.CTkLabel(frame, text="Log Data", font=("Arial", 20, "bold")).grid(row=0, column=0, columnspan=2, pady=20)
        
        # Sleep Entry
        sleep_frame = ctk.CTkFrame(frame, fg_color="#F8FAFC")
        sleep_frame.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")
        ctk.CTkLabel(sleep_frame, text="Sleep Data", font=("Arial", 16, "bold")).pack(pady=10)
        self.sleep_hrs_entry = ctk.CTkEntry(sleep_frame, placeholder_text="Duration (hours)")
        self.sleep_hrs_entry.pack(pady=10)
        ctk.CTkButton(sleep_frame, text="Save Sleep", command=self.save_sleep).pack(pady=10)
        
        # CGPA Entry
        cgpa_frame = ctk.CTkFrame(frame, fg_color="#F8FAFC")
        cgpa_frame.grid(row=1, column=1, padx=10, pady=10, sticky="nsew")
        ctk.CTkLabel(cgpa_frame, text="Academic Data", font=("Arial", 16, "bold")).pack(pady=10)
        self.sem_entry = ctk.CTkEntry(cgpa_frame, placeholder_text="Semester")
        self.sem_entry.pack(pady=10)
        self.cgpa_entry = ctk.CTkEntry(cgpa_frame, placeholder_text="CGPA")
        self.cgpa_entry.pack(pady=10)
        ctk.CTkButton(cgpa_frame, text="Save CGPA", command=self.save_cgpa).pack(pady=10)

    def save_sleep(self):
        hrs = self.sleep_hrs_entry.get()
        if hrs and self.current_user:
            try:
                SleepModel.add_sleep_data(self.current_user['id'], datetime.date.today().isoformat(), "00:00", "00:00", float(hrs))
                self.sleep_hrs_entry.delete(0, 'end')
                self.refresh_overview()
            except ValueError:
                pass

    def save_cgpa(self):
        sem = self.sem_entry.get()
        cgpa = self.cgpa_entry.get()
        if sem and cgpa and self.current_user:
            try:
                CGPAModel.add_cgpa(self.current_user['id'], int(sem), float(cgpa))
                self.sem_entry.delete(0, 'end')
                self.cgpa_entry.delete(0, 'end')
                self.refresh_overview()
            except ValueError:
                pass

    def load_user_data(self, user_data):
        self.current_user = user_data
        self.user_label.configure(text=f"Hi, {user_data['full_name']}")
        self.refresh_overview()
        self.show_view("overview")

    def refresh_overview(self):
        if not self.current_user: return
        
        view = self.views["overview"]
        for widget in view.winfo_children():
            widget.destroy()
            
        student_id = self.current_user['id']
        
        # Gather data
        today = datetime.date.today().isoformat()
        st_data = UsageModel.get_screen_time_summary(student_id, 1)
        st_mins = st_data[-1]['duration_minutes'] if st_data else 0
        
        sl_data = SleepModel.get_sleep_summary(student_id, 1)
        sl_hrs = sl_data[-1]['duration_hours'] if sl_data else 0.0
        
        avg_cgpa = CGPAModel.get_average_cgpa(student_id)
        
        risk = RiskAnalyzer.calculate_risk(st_mins, sl_hrs, avg_cgpa)
        
        # Top Cards
        cards_frame = ctk.CTkFrame(view, fg_color="transparent")
        cards_frame.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 20))
        cards_frame.grid_columnconfigure((0,1,2,3), weight=1)
        
        self.create_card(cards_frame, "Screen Time", f"{st_mins // 60}h {st_mins % 60}m", 0)
        self.create_card(cards_frame, "Sleep", f"{sl_hrs}h", 1)
        self.create_card(cards_frame, "Avg CGPA", f"{avg_cgpa}", 2)
        self.create_card(cards_frame, "Risk Level", risk['level'], 3, color=risk['color'])
        
        # Charts
        builder = ChartBuilder(student_id)
        
        chart_frame1 = ctk.CTkFrame(view, fg_color="#FFFFFF", corner_radius=10)
        chart_frame1.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")
        st_chart = builder.get_screen_time_chart(chart_frame1)
        st_chart.pack(fill="both", expand=True, padx=10, pady=10)
        
        chart_frame2 = ctk.CTkFrame(view, fg_color="#FFFFFF", corner_radius=10)
        chart_frame2.grid(row=1, column=1, padx=10, pady=10, sticky="nsew")
        sm_chart = builder.get_social_media_chart(chart_frame2)
        sm_chart.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Recommendations
        rec_frame = ctk.CTkFrame(view, fg_color="#FFFFFF", corner_radius=10)
        rec_frame.grid(row=2, column=0, columnspan=2, sticky="ew", padx=10, pady=10)
        ctk.CTkLabel(rec_frame, text="Smart Recommendations", font=("Arial", 16, "bold")).pack(anchor="w", padx=20, pady=(15,5))
        for r in risk['recommendations']:
            ctk.CTkLabel(rec_frame, text=f"• {r}", font=("Arial", 14), text_color="#475569").pack(anchor="w", padx=30, pady=2)

    def create_card(self, parent, title, value, col, color="#1E293B"):
        card = ctk.CTkFrame(parent, fg_color="#FFFFFF", corner_radius=10, height=100)
        card.grid(row=0, column=col, padx=10, sticky="ew")
        card.grid_propagate(False)
        ctk.CTkLabel(card, text=title, font=("Arial", 12), text_color="#64748B").place(relx=0.1, rely=0.2)
        ctk.CTkLabel(card, text=value, font=("Arial", 20, "bold"), text_color=color).place(relx=0.1, rely=0.5)

    def show_view(self, name):
        for view in self.views.values():
            view.grid_forget()
        self.views[name].grid(row=0, column=0, sticky="nsew")
        
    def test_blocker(self):
        BlockerOverlay(self.master, duration=10) # 10 second test
        
    def export_pdf(self):
        if self.current_user:
            from src.reports.generator import ReportGenerator
            try:
                ReportGenerator.generate_pdf(self.current_user)
                # Could show a success popup here
            except Exception as e:
                pass # Could show an error popup here
