from datetime import date, time
from contextlib import closing
import os
from pathlib import Path
import sqlite3
import tempfile
import unittest

from streamlit.testing.v1 import AppTest


APP_PATH = Path(__file__).resolve().parents[1] / "streamlit_app.py"


class StreamlitAppTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_directory = tempfile.TemporaryDirectory()
        self.database_path = Path(self.temp_directory.name) / "test.sqlite3"
        self.previous_database_path = os.environ.get("BOOKING_DB_PATH")
        os.environ["BOOKING_DB_PATH"] = str(self.database_path)

    def tearDown(self) -> None:
        if self.previous_database_path is None:
            os.environ.pop("BOOKING_DB_PATH", None)
        else:
            os.environ["BOOKING_DB_PATH"] = self.previous_database_path
        self.temp_directory.cleanup()

    def test_service_card_opens_booking_form_with_service_selected(self) -> None:
        app = AppTest.from_file(str(APP_PATH)).run()
        self.assertFalse(app.exception)

        app.button(key="book_manicure").click().run()

        self.assertFalse(app.exception)
        self.assertEqual(app.selectbox(key="booking_service").value, "Manicure")

    def test_navigation_buttons_open_about_services_and_booking(self) -> None:
        app = AppTest.from_file(str(APP_PATH)).run()

        app.button(key="nav_about").click().run()
        self.assertFalse(app.exception)
        self.assertEqual(app.button(key="about_book").label, "Book an appointment")

        app.button(key="nav_services").click().run()
        self.assertFalse(app.exception)
        self.assertEqual(app.button(key="book_manicure").label, "Book this service")

        app.button(key="header_book").click().run()
        self.assertFalse(app.exception)
        self.assertEqual(app.selectbox(key="booking_service").label, "Service")

    def test_submitted_booking_is_persisted_and_confirmed(self) -> None:
        app = AppTest.from_file(str(APP_PATH)).run()
        app.button(key="header_book").click().run()
        app.text_input(key="booking_name").set_value("Test Client")
        app.text_input(key="booking_phone").set_value("1234567890")
        app.text_input(key="booking_email").set_value("client@example.com")
        app.selectbox(key="booking_service").select("Facial")
        app.date_input(key="booking_date").set_value(date(2026, 12, 20))
        app.time_input(key="booking_time").set_value(time(10, 30))
        app.text_area(key="booking_notes").set_value("Test booking")

        app.button(key="submit_booking").click().run()

        self.assertFalse(app.exception)
        self.assertTrue(app.success)
        with closing(sqlite3.connect(self.database_path)) as connection:
            booking = connection.execute(
                "SELECT name, service FROM bookings_booking"
            ).fetchone()
        self.assertEqual(booking, ("Test Client", "Facial"))
