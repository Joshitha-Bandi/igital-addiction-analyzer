from .database import get_connection
from typing import List, Dict, Any

class CGPAModel:
    @staticmethod
    def add_cgpa(student_id: int, semester: int, gpa: float):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO CGPA (student_id, semester, gpa)
            VALUES (?, ?, ?)
            ON CONFLICT(student_id, semester) DO UPDATE SET
            gpa = excluded.gpa
        ''', (student_id, semester, gpa))
        conn.commit()
        conn.close()

    @staticmethod
    def get_cgpa_summary(student_id: int) -> List[Dict[str, Any]]:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT semester, gpa FROM CGPA 
            WHERE student_id = ? ORDER BY semester ASC
        ''', (student_id,))
        rows = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return rows
    
    @staticmethod
    def get_average_cgpa(student_id: int) -> float:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT AVG(gpa) as avg_gpa FROM CGPA WHERE student_id = ?
        ''', (student_id,))
        row = cursor.fetchone()
        conn.close()
        if row and row['avg_gpa'] is not None:
            return round(row['avg_gpa'], 2)
        return 0.0
