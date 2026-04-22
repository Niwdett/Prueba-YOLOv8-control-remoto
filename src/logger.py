import sqlite3
from datetime import datetime
import cv2
import os

class Logger:
    def __init__(self, db_path: str = "data/eventos.db", capturas_path: str = "data/capturas"):
        os.makedirs(capturas_path, exist_ok=True)
        self.capturas_path = capturas_path
        self.conn = sqlite3.connect(db_path)
        self._crear_tabla()

    def _crear_tabla(self):
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS detecciones (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp   TEXT NOT NULL,
                clase       TEXT NOT NULL,
                confianza   REAL NOT NULL,
                imagen_path TEXT
            )
        """)
        self.conn.commit()

    def registrar(self, clase: str, confianza: float, frame=None):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        imagen_path = None

        if frame is not None:
            nombre_archivo = datetime.now().strftime("%Y%m%d_%H%M%S%f") + ".jpg"
            imagen_path = os.path.join(self.capturas_path, nombre_archivo)
            cv2.imwrite(imagen_path, frame)

        self.conn.execute("""
            INSERT INTO detecciones (timestamp, clase, confianza, imagen_path)
            VALUES (?, ?, ?, ?)
        """, (timestamp, clase, confianza, imagen_path))
        self.conn.commit()

    def obtener_ultimas(self, n: int = 10):
        cursor = self.conn.execute("""
            SELECT timestamp, clase, confianza, imagen_path
            FROM detecciones
            ORDER BY id DESC
            LIMIT ?
        """, (n,))
        return cursor.fetchall()

    def cerrar(self):
        self.conn.close()