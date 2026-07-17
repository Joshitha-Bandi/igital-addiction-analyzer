from .database import get_connection
import datetime
from typing import List, Dict, Any

class UsageModel:
    @staticmethod
    def add_screen_time(student_id: int, date: str, minutes: int):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO ScreenTime (student_id, date, duration_minutes)
            VALUES (?, ?, ?)
            ON CONFLICT(student_id, date) DO UPDATE SET
            duration_minutes = duration_minutes + ?
        ''', (student_id, date, minutes, minutes))
        conn.commit()
        conn.close()

    @staticmethod
    def get_screen_time_summary(student_id: int, days: int = 7) -> List[Dict[str, Any]]:
        conn = get_connection()
        cursor = conn.cursor()
        start_date = (datetime.date.today() - datetime.timedelta(days=days)).isoformat()
        cursor.execute('''
            SELECT date, duration_minutes FROM ScreenTime 
            WHERE student_id = ? AND date >= ? ORDER BY date ASC
        ''', (student_id, start_date))
        rows = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return rows

    @staticmethod
    def add_social_media_usage(student_id: int, date: str, app_name: str, minutes: int):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO SocialMediaUsage (student_id, date, app_name, duration_minutes)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(student_id, date, app_name) DO UPDATE SET
            duration_minutes = duration_minutes + ?
        ''', (student_id, date, app_name, minutes, minutes))
        conn.commit()
        conn.close()

    @staticmethod
    def get_social_media_summary(student_id: int, date: str) -> List[Dict[str, Any]]:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT app_name, duration_minutes FROM SocialMediaUsage 
            WHERE student_id = ? AND date = ?
        ''', (student_id, date))
        rows = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return rows
