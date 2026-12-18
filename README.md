# Beauty Parlour Booking

A Streamlit app for exploring salon treatments and booking appointments.

## Run locally

Requires Python 3.10 or newer.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run streamlit_app.py
```

The app is then available at <http://localhost:8501/>.

## Services

- Facial
- Hair Styling
- Bridal Makeup
- Manicure

Bookings are stored in the local `db.sqlite3` file. The database is excluded
from Git, and the app creates the booking table automatically when it starts.
On Streamlit Community Cloud, local files are not durable across all app
restarts; use an external database if bookings must be retained permanently.

## Deploy to Streamlit Community Cloud

1. Push this repository to GitHub.
2. In Streamlit Community Cloud, create an app from this repository's `main`
   branch and set the app file to `streamlit_app.py`.
3. Deploy the app.

The previous Django app has been converted to Streamlit; run it with
`streamlit run streamlit_app.py`, not `manage.py`.
