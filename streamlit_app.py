from datetime import date, time
from pathlib import Path
import re

import streamlit as st

from booking_store import SERVICE_CHOICES, database_path, initialize_database, save_booking


BASE_DIR = Path(__file__).resolve().parent
SERVICES = [
    {
        "name": "Facial",
        "description": "Refresh and rejuvenate your skin.",
        "image": "facial.jpg",
        "alt": "A client receiving a facial treatment",
        "key": "facial",
    },
    {
        "name": "Hair Styling",
        "description": "Modern cuts and elegant styling.",
        "image": "hair.jpg",
        "alt": "Long, styled hair",
        "key": "hair",
    },
    {
        "name": "Bridal Makeup",
        "description": "Complete looks for your special day.",
        "image": "bridal.jpg",
        "alt": "A couple on their wedding day",
        "key": "bridal",
    },
    {
        "name": "Manicure",
        "description": "Give your hands a polished, refreshing finish.",
        "image": "manicure.jpg",
        "alt": "A manicure with nail art",
        "key": "manicure",
    },
]


def open_booking(service: str | None = None) -> None:
    st.session_state["current_page"] = "Book Now"
    st.session_state["booking_service"] = service
    st.session_state["last_booking"] = None


def navigate_to(page: str) -> None:
    st.session_state["current_page"] = page


def render_service_cards() -> None:
    for row_start in range(0, len(SERVICES), 2):
        service_columns = st.columns(2, gap="large")
        for column, item in zip(service_columns, SERVICES[row_start : row_start + 2]):
            with column.container(border=True):
                st.image(
                    BASE_DIR / "static" / "images" / item["image"],
                    width="stretch",
                    alt=item["alt"],
                )
                st.subheader(item["name"])
                st.write(item["description"])
                st.button(
                    "Book this service",
                    key=f"book_{item['key']}",
                    icon=":material/arrow_forward:",
                    on_click=open_booking,
                    args=(item["name"],),
                )


st.set_page_config(
    page_title="Beauty Parlour",
    page_icon=":material/spa:",
    layout="wide",
)

st.session_state.setdefault("current_page", "Home")
st.session_state.setdefault("booking_service", None)
st.session_state.setdefault("last_booking", None)

database_file = database_path()
initialize_database(database_file)

st.html("""
<style>
.st-key-hero-panel,
.st-key-about-panel {
    background: linear-gradient(135deg, #F7E1E7 0%, #FDF0ED 100%);
    border: 1px solid #E5C2CD;
    border-radius: 1.4rem;
    padding: 1.25rem 1.5rem;
}

.st-key-hero-panel img,
.st-key-about-panel img {
    border-radius: 0.75rem;
}
</style>
""")

brand, navigation = st.columns([1.25, 2], vertical_alignment="center")
with brand:
    st.header("Beauty Parlour")
with navigation:
    with st.container(horizontal=True, horizontal_alignment="right", gap="small"):
        st.button(
            "Home",
            key="nav_home",
            on_click=navigate_to,
            args=("Home",),
        )
        st.button(
            "About",
            key="nav_about",
            on_click=navigate_to,
            args=("About",),
        )
        st.button(
            "Services",
            key="nav_services",
            on_click=navigate_to,
            args=("Services",),
        )
        st.button(
            "Book Now",
            key="header_book",
            type="primary",
            on_click=open_booking,
            args=(None,),
        )

if st.session_state["current_page"] == "Home":
    with st.container(key="hero-panel"):
        hero_copy, hero_image = st.columns(
            [1.1, 0.9],
            gap="large",
            vertical_alignment="center",
        )
        with hero_copy:
            st.caption("WELCOME TO OUR SALON")
            st.title("Beauty, care and confidence")
            st.write(
                "Thoughtful treatments, expert hands, and a little time just for you. "
                "Find your feel-good moment at our salon."
            )

        with hero_image:
            st.image(
                BASE_DIR / "static" / "images" / "hero.jpg",
                width="stretch",
                alt="A client relaxing during a facial treatment",
            )

    st.header("Explore our services", icon=":material/spa:")
    st.caption("A little care goes a long way. Find the treatment that feels right for you.")
    render_service_cards()

elif st.session_state["current_page"] == "About":
    st.title("About our salon")
    with st.container(key="about-panel"):
        about_copy, about_image = st.columns(
            [1.1, 0.9],
            gap="large",
            vertical_alignment="center",
        )
        with about_copy:
            st.write(
                "Beauty Parlour brings together facial, hair, bridal makeup, and manicure "
                "services in one place. Choose a treatment, select a time that suits you, "
                "and book your visit online."
            )
            st.button(
                "Book an appointment",
                key="about_book",
                type="primary",
                on_click=open_booking,
                args=(None,),
            )
        with about_image:
            st.image(
                BASE_DIR / "static" / "images" / "hero.jpg",
                width="stretch",
                alt="A client relaxing during a facial treatment",
            )

elif st.session_state["current_page"] == "Services":
    st.title("Our services")
    st.caption("Choose a treatment to start your appointment booking.")
    render_service_cards()

elif st.session_state["current_page"] == "Book Now":
    st.subheader("Book an appointment")
    if st.session_state["last_booking"]:
        booking = st.session_state["last_booking"]
        with st.container(border=True):
            st.success(f"Appointment confirmed for {booking['name']}.")
            date_label = booking["date"].strftime("%B %d, %Y").replace(" 0", " ")
            st.write(
                f"{booking['service']} on {date_label} "
                f"at {booking['time'].strftime('%I:%M %p')}."
            )
            st.button(
                "Book another appointment",
                key="book_another",
                on_click=open_booking,
                args=(None,),
            )
    else:
        with st.container(border=True):
            with st.form("booking_form"):
                name = st.text_input("Name", key="booking_name")
                phone = st.text_input("Phone", key="booking_phone")
                email = st.text_input("Email (optional)", key="booking_email")
                service = st.selectbox(
                    "Service",
                    options=SERVICE_CHOICES,
                    index=None,
                    placeholder="Choose a service",
                    key="booking_service",
                )
                appointment_date = st.date_input(
                    "Appointment date",
                    value=date.today(),
                    key="booking_date",
                )
                appointment_time = st.time_input(
                    "Appointment time",
                    value=time(10, 0),
                    key="booking_time",
                )
                notes = st.text_area("Notes (optional)", key="booking_notes")
                submitted = st.form_submit_button(
                    "Confirm appointment",
                    type="primary",
                    key="submit_booking",
                )

        if submitted:
            if not name.strip() or not phone.strip() or service is None:
                st.error("Enter your name and phone number, and choose a service.")
            elif email and re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email) is None:
                st.error("Enter a valid email address or leave the email field blank.")
            else:
                booking_id = save_booking(
                    database_file,
                    name=name.strip(),
                    phone=phone.strip(),
                    email=email.strip(),
                    service=service,
                    appointment_date=appointment_date,
                    appointment_time=appointment_time,
                    notes=notes.strip(),
                )
                st.session_state["last_booking"] = {
                    "id": booking_id,
                    "name": name.strip(),
                    "service": service,
                    "date": appointment_date,
                    "time": appointment_time,
                }
                date_label = appointment_date.strftime("%B %d, %Y").replace(" 0", " ")
                st.success("Your appointment is booked.")
                st.write(
                    f"{service} for {name.strip()} on "
                    f"{date_label} at "
                    f"{appointment_time.strftime('%I:%M %p')}."
                )
