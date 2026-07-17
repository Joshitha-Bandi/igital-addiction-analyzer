from .database import get_connection
import datetime
from typing import List, Dict, Any

class SleepModel:
    @staticmethod
    def add_sleep_data(student_id: int, date: str, sleep_time: str, wake_time: str, duration_hours: float):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO SleepData (student_id, date, sleep_time, wake_time, duration_hours)
            VALUES (?, ?, ?, ?, ?)
            ON CONFLICT(student_id, date) DO UPDATE SET
            sleep_time = excluded.sleep_time,
            wake_time = excluded.wake_time,
            duration_hours = excluded.duration_hours
        ''', (student_id, date, sleep_time, wake_time, duration_hours))
        conn.commit()
        conn.close()

    @staticmethod
    def get_sleep_summary(student_id: int, days: int = 7) -> List[Dict[str, Any]]:
        conn = get_connection()
        cursor = conn.cursor()
        start_date = (datetime.date.today() - datetime.timedelta(days=days)).isoformat()
        cursor.execute('''
            SELECT date, duration_hours FROM SleepData 
            WHERE student_id = ? AND date >= ? ORDER BY date ASC
        ''', (student_id, start_date))
        rows = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return rows
