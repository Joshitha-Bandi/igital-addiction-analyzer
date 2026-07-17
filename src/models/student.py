from .database import get_connection, hash_password
from typing import Optional, Dict, Any

class StudentModel:
    @staticmethod
    def register(username: str, password: str, full_name: str) -> bool:
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO Students (username, password_hash, full_name) VALUES (?, ?, ?)",
                (username, hash_password(password), full_name)
            )
            conn.commit()
            return True
        except Exception:
            return False
        finally:
            conn.close()

    @staticmethod
    def login(username: str, password: str) -> Optional[Dict[str, Any]]:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, username, full_name FROM Students WHERE username = ? AND password_hash = ?",
            (username, hash_password(password))
        )
        row = cursor.fetchone()
        conn.close()
        if row:
            return dict(row)
        return None
