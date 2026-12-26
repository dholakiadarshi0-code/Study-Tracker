import json
import math
from collections import defaultdict
from datetime import datetime
from pathlib import Path


DATA_FILE = Path("study_sessions.json")


def load_sessions(path=DATA_FILE):
    if not path.exists():
        return []

    try:
        sessions = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise ValueError(f"{path} contains invalid JSON.") from error

    if not isinstance(sessions, list):
        raise ValueError(f"{path} must contain a list of study sessions.")

    for session in sessions:
        if (
            not isinstance(session, dict)
            or not isinstance(session.get("subject"), str)
            or not session["subject"].strip()
            or isinstance(session.get("hours"), bool)
            or not isinstance(session.get("hours"), (int, float))
            or not math.isfinite(session["hours"])
            or session["hours"] <= 0
            or not isinstance(session.get("date"), str)
        ):
            raise ValueError(f"{path} contains an invalid study session.")
        try:
            datetime.fromisoformat(session["date"])
        except ValueError as error:
            raise ValueError(f"{path} contains an invalid session date.") from error

    return sessions


def save_sessions(sessions, path=DATA_FILE):
    path.write_text(json.dumps(sessions, indent=2) + "\n", encoding="utf-8")


def read_hours():
    while True:
        try:
            hours = float(input("How many hours did you study? "))
        except ValueError:
            print("Please enter a number.")
            continue

        if not math.isfinite(hours) or hours <= 0:
            print("Hours must be greater than zero.")
            continue
        return hours


def log_session(sessions):
    subject = input("Which subject did you study? ").strip()
    if not subject:
        print("Subject cannot be empty.")
        return

    session = {
        "subject": subject,
        "hours": read_hours(),
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
    }

    sessions.append(session)
    try:
        save_sessions(sessions)
    except OSError as error:
        sessions.pop()
        print(f"Could not save your session: {error}")
        return

    print(f"Saved {session['hours']:g} study hours for {subject}.")


def show_history(sessions):
    if not sessions:
        print("No study sessions recorded yet.")
        return

    print("\nStudy history")
    for session in sessions:
        date = datetime.fromisoformat(session["date"]).strftime("%Y-%m-%d %H:%M")
        print(f"{date} | {session['subject']} | {session['hours']:g} hours")


def show_totals(sessions):
    if not sessions:
        print("No study sessions recorded yet.")
        return

    totals = defaultdict(float)
    for session in sessions:
        totals[session["subject"]] += session["hours"]

    print("\nStudy hours by subject")
    for subject in sorted(totals, key=str.casefold):
        print(f"{subject}: {totals[subject]:.2f} hours")


def main():
    try:
        sessions = load_sessions()
    except (OSError, ValueError) as error:
        print(f"Could not load study sessions: {error}")
        return 1

    print("Welcome to Study Tracker!")
    while True:
        print("\n1. Log a study session")
        print("2. View study history")
        print("3. View totals by subject")
        print("4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            log_session(sessions)
        elif choice == "2":
            show_history(sessions)
        elif choice == "3":
            show_totals(sessions)
        elif choice == "4":
            print("Keep up the good work!")
            return 0
        else:
            print("Please choose an option from 1 to 4.")


if __name__ == "__main__":
    raise SystemExit(main())
