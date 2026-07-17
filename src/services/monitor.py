import time
import threading
import datetime
import pygetwindow as gw
from src.models.usage import UsageModel

class MonitorService:
    def __init__(self):
        self.running = False
        self.thread = None
        self.current_student_id = None
        
        # Social media apps to track based on window title keywords
        self.social_media_keywords = {
            'Instagram': ['instagram'],
            'Facebook': ['facebook'],
            'Snapchat': ['snapchat'],
            'WhatsApp': ['whatsapp'],
            'YouTube': ['youtube']
        }

    def start(self, student_id: int):
        self.current_student_id = student_id
        if not self.running:
            self.running = True
            self.thread = threading.Thread(target=self._monitor_loop, daemon=True)
            self.thread.start()

    def stop(self):
        self.running = False
        if self.thread:
            self.thread.join(timeout=2)
            self.thread = None

    def _monitor_loop(self):
        # We track usage per minute to reduce DB writes
        # Wait 60 seconds, check active window, log it.
        # For a real app we might poll every 10 seconds and accumulate locally, then flush to DB every minute.
        
        poll_interval = 10
        ticks_per_minute = 60 // poll_interval
        ticks = 0
        
        active_app_counts = {}
        
        while self.running:
            time.sleep(poll_interval)
            
            if not self.running:
                break
                
            try:
                active_window = gw.getActiveWindow()
                if active_window:
                    title = active_window.title.lower()
                    
                    # Accumulate screen time (any active window)
                    active_app_counts['SCREEN_TIME'] = active_app_counts.get('SCREEN_TIME', 0) + 1
                    
                    # Check social media
                    for app_name, keywords in self.social_media_keywords.items():
                        if any(kw in title for kw in keywords):
                            active_app_counts[app_name] = active_app_counts.get(app_name, 0) + 1
                            break # Count for first matched app
                            
            except Exception:
                pass # Ignore errors in getting active window
                
            ticks += 1
            if ticks >= ticks_per_minute:
                self._flush_to_db(active_app_counts)
                active_app_counts.clear()
                ticks = 0

    def _flush_to_db(self, counts: dict):
        if not self.current_student_id:
            return
            
        today = datetime.date.today().isoformat()
        
        # We polled every 10 seconds. If an app was active for all 6 polls in a minute, it was used for 1 minute.
        # If it was active for 3 polls, it was used for 0.5 minutes. We'll round up to the nearest integer for simplicity,
        # or just add 1 minute if it was active at all in that minute block to be conservative.
        
        if counts.get('SCREEN_TIME', 0) > 0:
            UsageModel.add_screen_time(self.current_student_id, today, 1)
            
        for app_name, count in counts.items():
            if app_name != 'SCREEN_TIME' and count > 0:
                UsageModel.add_social_media_usage(self.current_student_id, today, app_name, 1)
