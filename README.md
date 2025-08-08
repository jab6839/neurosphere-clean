# NeuroSphere

NeuroSphere is a Flask-based neurology admin assistant. It includes a clean login screen, a top navigation bar, and separate pages for Dashboard, Messages, Reminders, Calendar, Schedule, and Clinic Log. The Clinic Log uses a sticky note style. A dark mode toggle appears on all internal pages.

## Tech
Flask, Jinja2 templates, vanilla JS and CSS.

## Key Features
- Login gate with `admin` and `admin`
- Top navigation with logo, tabs, and dark mode toggle
- Dashboard tiles for Total Messages, Pending Schedules, Today’s Reminders, Urgent Reminders
- Separate pages for Messages, Reminders, Calendar, Schedule
- Sticky note style Clinic Log with persistent saving
- Consistent styling across all pages

## Run It
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt  # if present
export FLASK_APP=app.py
flask run

