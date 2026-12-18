from datetime import date, time
from contextlib import closing
from pathlib import Path
import sqlite3
import tempfile
import unittest

from booking_store import SERVICE_CHOICES, initialize_database, save_booking


class BookingStoreTests(unittest.TestCase):
    def test_saves_booking_fields_safely(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            database = Path(directory) / "test.sqlite3"
            initialize_database(database)

            booking_id = save_booking(
                database,
                name="O'Connor",
                phone="1234567890",
                email="client@example.com",
                service="Manicure",
                appointment_date=date(2026, 12, 20),
                appointment_time=time(10, 30),
                notes="First visit",
            )

            with closing(sqlite3.connect(database)) as connection:
                booking = connection.execute(
                    """
                    SELECT name, phone, email, service, date, time, notes
                    FROM bookings_booking
                    WHERE id = ?
                    """,
                    (booking_id,),
                ).fetchone()

            self.assertEqual(
                booking,
                (
                    "O'Connor",
                    "1234567890",
                    "client@example.com",
                    "Manicure",
                    "2026-12-20",
                    "10:30",
                    "First visit",
                ),
            )

    def test_rejects_services_outside_the_dropdown(self) -> None:
        self.assertIn("Manicure", SERVICE_CHOICES)
        with tempfile.TemporaryDirectory() as directory:
            database = Path(directory) / "test.sqlite3"
            initialize_database(database)

            with self.assertRaises(ValueError):
                save_booking(
                    database,
                    name="Client",
                    phone="1234567890",
                    email="",
                    service="Unknown",
                    appointment_date=date(2026, 12, 20),
                    appointment_time=time(10, 30),
                    notes="",
                )
