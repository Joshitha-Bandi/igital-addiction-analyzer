import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from src.models.usage import UsageModel
from src.models.sleep import SleepModel
from src.models.cgpa import CGPAModel
import datetime

class ChartBuilder:
    def __init__(self, student_id: int):
        self.student_id = student_id
        
    def _create_base_figure(self, figsize=(5, 4)):
        fig = plt.Figure(figsize=figsize, dpi=100)
        fig.patch.set_facecolor('#FFFFFF')
        return fig

    def get_screen_time_chart(self, master):
        data = UsageModel.get_screen_time_summary(self.student_id, days=7)
        fig = self._create_base_figure(figsize=(6, 3))
        ax = fig.add_subplot(111)
        
        if not data:
            ax.text(0.5, 0.5, 'No Data Available', horizontalalignment='center', verticalalignment='center')
        else:
            dates = [d['date'][-5:] for d in data] # show MM-DD
            minutes = [d['duration_minutes'] / 60 for d in data] # convert to hours
            ax.bar(dates, minutes, color='#2563EB', alpha=0.8, width=0.5)
            ax.set_ylabel('Hours')
            ax.set_title('Screen Time (Last 7 Days)', fontsize=10, pad=10)
            ax.spines['top'].set_visible(False)
            ax.spines['right'].set_visible(False)
            
        canvas = FigureCanvasTkAgg(fig, master=master)
        return canvas.get_tk_widget()

    def get_social_media_chart(self, master):
        today = datetime.date.today().isoformat()
        data = UsageModel.get_social_media_summary(self.student_id, today)
        fig = self._create_base_figure(figsize=(4, 3))
        ax = fig.add_subplot(111)
        
        if not data:
            ax.text(0.5, 0.5, 'No Data Available', horizontalalignment='center', verticalalignment='center')
        else:
            labels = [d['app_name'] for d in data]
            sizes = [d['duration_minutes'] for d in data]
            colors = ['#0EA5E9', '#2563EB', '#F59E0B', '#10B981', '#8B5CF6']
            ax.pie(sizes, labels=labels, colors=colors[:len(labels)], autopct='%1.1f%%', startangle=90)
            ax.set_title("Today's Social Media", fontsize=10, pad=10)
            
        canvas = FigureCanvasTkAgg(fig, master=master)
        return canvas.get_tk_widget()
