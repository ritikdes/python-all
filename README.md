# Python Journey

A record of learning Python and web development, from basics to a deployed Flask app. I started with small scripts and CLI exercises and moved into web apps, databases, and full-stack deployment across separate repositories.

## Projects

* **Expense Tracker (Web):** [expense-tracker-web](https://github.com/ritikdes/expense-tracker-web) — [Live Demo](https://expense-tracker-web-0bhp.onrender.com/) *(free-tier host may take 30–50s to wake up)*
* **Text-Based Emotion Detection:** [Text_Based_Emotion_Detection](https://github.com/ritikdes/Text_Based_Emotion_Detection)
* **Market Research Agent:** [market-research-agent](https://github.com/ritikdes/market-research-agent)
* **Country Explorer CLI:** [country-explorer-cli](https://github.com/ritikdes/country-explorer-cli)
* **Portfolio Website:** [ritikdes.github.io](https://github.com/ritikdes/ritikdes.github.io) — [Live Site](https://ritikdes.github.io/)

## Progress

| Day | Topic | What You Built | Folder |
| --- | --- | --- | --- |
| 1 | Variables, types, input/output | Personal info card | [day001](./day001) |
| 2 | Strings and methods | Contact card formatter | [day002](./day002) |
| 3 | Conditionals, logic | Student grade evaluator | [day003](./day003) |
| 4 | Lists and loops | CLI todo app | [day004](./day004) |
| 5 | Functions | Todo refactor, calculator | [day005](./day005) |
| 6 | Dictionaries, file I/O, try/except | Todo app with file persistence | [day006](./day006) |
| 7 | Git and GitHub | No code, setup only | Setup / no separate folder |
| 8 | OOP | Student, BankAccount, Library tracker | [day008](./day008) |
| 9 | Modules, requests | `random`, `datetime`, `os` tasks, weather API | [day009](./day009) |
| 10 | JSON / CLI project | CLI Expense Tracker | [day010](./day010) |
| 11 | Search, sorting, two pointers | Algorithm visualizer, search, sort, two pointers | [day011](./day011) |
| 12 | Sliding window, recursion, 2D lists | Word analyzer, recursion, sliding window, 2D helpers | [day012](./day012) |
| 13 | REST APIs, caching | Country Explorer CLI | [day013](./day013) |
| 14–15 | HTML, CSS, JavaScript | Portfolio website (separate repo) | [day014](./day014), [day015](./day015) |
| — | Recap / Contact book CLI | Contact book CLI (`contact_book.py`, `contacts.json`) | [recap_d0015](./recap_d0015) |
| 16 | Flask basics | Flask todo app | [day016/flask-todo](./day016/flask-todo) |
| 17 | Persistence, template inheritance, flash messages | Flask todo & Flask expense tracker | [day017](./day017) |
| 18 | Blueprints, error pages | Expense tracker v2 & Flask todo v2 | [day018](./day018) |
| — | Consolidation | Rebuild from scratch — Contact book CLI | [consolidation](./consolidation) |
| 19 | SQLite | Contact book / SQLite practice (`contact_db.py`, `sqllite.py`) | [day019](./day019) |
| 20 | Flask-SQLAlchemy | Web app with SQLAlchemy (`app.py`, `sqlalchemy/`) | [day020](./day020) |
| 21 | SQLAlchemy models, summaries in SQL | Expense tracker on SQLAlchemy (`models.py`, `migrate.py`) | [day021](./day021) |
| 22 | Login, password hashing, per-user data | Expense tracker with accounts | [day022](./day022) |
| 23 | `pytest`, deployment | `expense-tracker-web`, live on Render | [day023](./day023) |


## What's Next (Weekly Goals)

After Day 23, I switched from daily counts to weekly goals since projects and problem-solving take varying amounts of time. Each week focuses on:

* 5 DSA practice days
* 1 hint-free build
* 1 application or deployment task

## What I Learned

Moving from small CLI scripts to a deployed Flask app showed how much work happens outside writing basic routes. Writing tests with `pytest` taught me the importance of isolating test databases so test runs don't leak state into each other, and deploying on Render highlighted the differences between local SQLite setups and production PostgreSQL with Gunicorn.

## Skills

Python · Flask · SQLAlchemy · PostgreSQL · SQLite · pytest · HTML/CSS · Git & GitHub · REST APIs · Pydantic
