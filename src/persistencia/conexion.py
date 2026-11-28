import os
import sqlite3
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent.parent
load_dotenv(BASE_DIR / ".env")


def obtener_motor() -> str:
    return os.getenv("DB_ENGINE", "sqlite").strip().lower()


def abrir_conexion():
    motor = obtener_motor()
    if motor == "sqlite":
        ruta_relativa = os.getenv("SQLITE_PATH", "ecotech.db").strip()
        ruta_bd = BASE_DIR / ruta_relativa
        conexion = sqlite3.connect(ruta_bd)
        conexion.execute("PRAGMA foreign_keys = ON;")
        return conexion

    if motor == "mysql":
        import pymysql

        return pymysql.connect(
            host=os.getenv("MYSQL_HOST", "localhost"),
            port=int(os.getenv("MYSQL_PORT", "3306")),
            user=os.getenv("MYSQL_USER", "root"),
            password=os.getenv("MYSQL_PASSWORD", ""),
            database=os.getenv("MYSQL_DATABASE", "ecotech"),
        )

    raise ValueError(f"Motor de base de datos no soportado: {motor}")