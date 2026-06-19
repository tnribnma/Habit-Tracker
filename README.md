# Habit Tracker (Tkinter)

Desktop habit tracker. Stdlib only — no pip install needed (tkinter ships with Python on
Windows/macOS; on Linux install via your package manager if missing, e.g.
`sudo apt install python3-tk`).

## Run

```bash
cd habit_tracker
python main.py
```

A SQLite DB is auto-created at `habit_tracker/data/habits.db` on first run.

## Features

- Add/edit/delete habits with name, description, category, color, frequency
  (daily / weekly / custom weekdays)
- One-click daily check-off with live streak counter (current + best)
- Search + category filter
- Per-habit stats window: 12-week calendar heatmap, 30-day bar chart,
  7d/30d completion rate, total completions
- Top summary bar: habits due today vs completed

## Project layout

```
habit_tracker/
├── main.py                  # entry point
├── app/
│   ├── database.py          # SQLite layer (HabitDB)
│   ├── models.py             # Habit dataclass
│   ├── utils.py              # date/streak/heatmap math
│   └── ui/
│       ├── main_window.py       # list view, search, filter, summary
│       ├── habit_card.py        # single habit row widget
│       ├── add_habit_dialog.py  # add/edit modal
│       └── stats_window.py      # heatmap + bar chart popup
└── data/habits.db           # created at runtime
```

## Extend ideas

- Reminders via `schedule` lib + OS notifications
- Export to CSV
- Multiple users / profiles
- Dark mode toggle
