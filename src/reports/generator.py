from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
import os
import datetime
from src.models.usage import UsageModel
from src.models.sleep import SleepModel
from src.models.cgpa import CGPAModel
from src.services.risk_analyzer import RiskAnalyzer

class ReportGenerator:
    @staticmethod
    def generate_pdf(student, export_dir="exports"):
        os.makedirs(export_dir, exist_ok=True)
        filename = os.path.join(export_dir, f"Report_{student['username']}_{datetime.date.today().isoformat()}.pdf")
        
        doc = SimpleDocTemplate(filename, pagesize=letter)
        styles = getSampleStyleSheet()
        elements = []
        
        # Title
        title_style = ParagraphStyle(
            'TitleStyle', parent=styles['Heading1'], alignment=1, textColor=colors.HexColor('#2563EB')
        )
        elements.append(Paragraph(f"Digital Addiction & Academic Performance Report", title_style))
        elements.append(Spacer(1, 20))
        
        # Student Info
        elements.append(Paragraph(f"<b>Student Name:</b> {student['full_name']}", styles['Normal']))
        elements.append(Paragraph(f"<b>Date:</b> {datetime.date.today().isoformat()}", styles['Normal']))
        elements.append(Spacer(1, 20))
        
        # Gather Data
        student_id = student['id']
        st_data = UsageModel.get_screen_time_summary(student_id, 1)
        st_mins = st_data[-1]['duration_minutes'] if st_data else 0
        
        sl_data = SleepModel.get_sleep_summary(student_id, 1)
        sl_hrs = sl_data[-1]['duration_hours'] if sl_data else 0.0
        
        avg_cgpa = CGPAModel.get_average_cgpa(student_id)
        
        risk = RiskAnalyzer.calculate_risk(st_mins, sl_hrs, avg_cgpa)
        
        # Summary Table
        data = [
            ['Metric', 'Value'],
            ['Daily Screen Time', f"{st_mins // 60}h {st_mins % 60}m"],
            ['Sleep Hours', f"{sl_hrs} hours"],
            ['Average CGPA', f"{avg_cgpa}"],
            ['Risk Level', risk['level']],
            ['Productivity Score', f"{risk['productivity']}/100"]
        ]
        
        t = Table(data, colWidths=[200, 200])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2563EB')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        elements.append(t)
        elements.append(Spacer(1, 20))
        
        # Recommendations
        elements.append(Paragraph("<b>Recommendations:</b>", styles['Heading2']))
        for rec in risk['recommendations']:
            elements.append(Paragraph(f"• {rec}", styles['Normal']))
            elements.append(Spacer(1, 5))
            
        doc.build(elements)
        return filename
