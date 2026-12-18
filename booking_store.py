from datetime import date, datetime, time
from contextlib import closing
import os
from pathlib import Path
from zoneinfo import ZoneInfo

import sqlite3


SERVICE_CHOICES = (
    "Facial",
    "Hair Styling",
    "Bridal Makeup",
    "Manicure",
)

DEFAULT_DATABASE_PATH = Path(__file__).resolve().with_name("db.sqlite3")


def database_path() -> Path:
    return Path(os.environ.get("BOOKING_DB_PATH", str(DEFAULT_DATABASE_PATH)))


def initialize_database(path: Path = DEFAULT_DATABASE_PATH) -> None:
    with closing(sqlite3.connect(path)) as connection, connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS bookings_booking (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name VARCHAR(100) NOT NULL,
                phone VARCHAR(20) NOT NULL,
                email VARCHAR(254) NOT NULL,
                service VARCHAR(100) NOT NULL,
                date DATE NOT NULL,
                time TIME NOT NULL,
                notes TEXT NOT NULL,
                created_at DATETIME NOT NULL
            )
            """
        )


def save_booking(
    path: Path,
    *,
    name: str,
    phone: str,
    email: str,
    service: str,
    appointment_date: date,
    appointment_time: time,
    notes: str,
) -> int:
    if service not in SERVICE_CHOICES:
        raise ValueError(f"Unsupported service: {service}")

    created_at = datetime.now(ZoneInfo("Asia/Kolkata")).isoformat(timespec="seconds")
    with closing(sqlite3.connect(path)) as connection, connection:
        cursor = connection.execute(
            """
            INSERT INTO bookings_booking
                (name, phone, email, service, date, time, notes, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                name,
                phone,
                email,
                service,
                appointment_date.isoformat(),
                appointment_time.isoformat(timespec="minutes"),
                notes,
                created_at,
            ),
        )
        return int(cursor.lastrowid)
