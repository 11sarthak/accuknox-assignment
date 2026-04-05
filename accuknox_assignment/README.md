# AccuKnox Django Assignment

## Project Structure

```
accuknox_assignment/
│
├── manage.py
├── rectangle.py                  ← Custom Rectangle class (Pure Python)
├── db.sqlite3                    ← Auto-created after migrations
│
├── accuknox_assignment/          ← Main Django project folder
│   ├── __init__.py
│   ├── settings.py
│   └── urls.py
│
└── signals_demo/                 ← Django app with all signal demos
    ├── __init__.py
    ├── apps.py                   ← Connects signals on startup
    ├── models.py                 ← MyModel + AuditLog
    ├── signals.py                ← All 3 signal handlers (Q1, Q2, Q3)
    ├── views.py                  ← Demo views for each question
    ├── urls.py
    └── migrations/
        └── __init__.py
```

---

## Setup & Run

### Step 1 — Install Django
```bash
pip install django
```

### Step 2 — Run Migrations
```bash
python manage.py makemigrations signals_demo
python manage.py migrate
```

### Step 3 — Start Server
```bash
python manage.py runserver
```

### Step 4 — Test Each Question in Browser

| URL | What it proves |
|-----|----------------|
| http://127.0.0.1:8000/test-sync/ | Q1: Signals are synchronous |
| http://127.0.0.1:8000/test-thread/ | Q2: Signals run in same thread |
| http://127.0.0.1:8000/test-transaction/ | Q3: Signals run in same transaction |

> **Important:** Watch the terminal output when you visit each URL.
> The proof is printed in the terminal, not in the browser.

---

## Django Signals — Answers

### Q1: Synchronous or Asynchronous?
**Answer: Synchronous**

Signals are executed immediately and the caller waits for all
receivers to finish before continuing. The `time.sleep(3)` in the
handler blocks the caller for 3 seconds, proving this.

### Q2: Same Thread?
**Answer: Yes — same thread**

`threading.get_ident()` returns the same ID in both the caller
and the signal handler, proving they run in the same thread.

### Q3: Same Database Transaction?
**Answer: Yes — same transaction**

An AuditLog entry created inside the signal gets rolled back
when the outer `transaction.atomic()` block raises an exception,
proving both run in the same database transaction.

---

## Rectangle Class — Answer

```python
# rectangle.py
class Rectangle:
    def __init__(self, length: int, width: int):
        self.length = length
        self.width = width

    def __iter__(self):
        yield {'length': self.length}
        yield {'width': self.width}

# Usage:
rect = Rectangle(10, 5)
for item in rect:
    print(item)

# Output:
# {'length': 10}
# {'width': 5}
```

Run it directly:
```bash
python rectangle.py
```
