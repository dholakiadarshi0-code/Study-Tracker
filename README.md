# Study Tracker

A simple command-line app for recording study sessions and tracking hours by
subject.

## Run it

Requires Python 3.

```bash
python3 study.py
```

Choose **Log a study session** and enter a subject and the number of hours
studied. You can view your session history or totals for each subject from the
menu. Sessions are saved in `study_sessions.json` in the directory where you
run the program, so they are available the next time you start it.

Run the tests with:

```bash
python3 -m unittest
```
