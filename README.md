# Equation Solver

A free, open-source Python application for solving **linear and quadratic equations**. It includes three ways to use the same calculation engine: a command-line interface, a Tkinter desktop app, and an optional Streamlit web interface.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Tests](https://img.shields.io/badge/Tests-unittest-brightgreen)

## Features

- Solve linear equations in the form `ax + b = 0`.
- Solve quadratic equations in the form `ax² + bx + c = 0`.
- Detect no-solution, infinitely-many-solution, repeated-root, and no-real-root cases.
- Save calculations in a local SQLite database.
- Browse and clear calculation history.
- Choose CLI, Tkinter desktop, or optional Streamlit interface.
- Configurable database path and display timezone.
- Automated tests using Python's built-in `unittest`.

## Requirements

- Python 3.10 or newer.
- Tkinter is included with many Python installations (Linux users may need their distribution's `python3-tk` package).
- Streamlit is optional and only needed for the web interface.
- SQLite is part of Python's standard library; it does **not** need to be installed separately.

## Quick start

Clone the repository and enter the project directory:

```bash
git clone https://github.com/YOUR_USERNAME/equation-solver.git
cd equation-solver
```

### 1. Command line

No third-party packages are required.

```bash
python solve_cli.py linear 2 -8
python solve_cli.py quadratic 1 -3 2
python solve_cli.py history
python solve_cli.py history --limit 10
python solve_cli.py history --clear
```

### 2. Desktop app

```bash
python solve_tk.py
```

### 3. Streamlit web app (optional)

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements-streamlit.txt
streamlit run solve_st.py
```

## Data and privacy

The app stores calculation history locally. By default, the database is created at:

- Windows: `%USERPROFILE%\\.equation_solver\\history.db`
- macOS/Linux: `~/.equation_solver/history.db`

The database is not committed to the repository. To use a different location, set `EQUATION_DB_PATH` before starting the app.

To display saved timestamps in a chosen IANA timezone, set `EQUATION_TIMEZONE`, for example `Asia/Kolkata`. If omitted or set to `local`, the system's local timezone is used.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
equation-solver/
├── equation_solver/
│   ├── __init__.py
│   ├── core.py
│   ├── service.py
│   └── storage.py
├── tests/
│   ├── test_core.py
│   └── test_storage.py
├── .github/workflows/tests.yml
├── .gitignore
├── LICENSE
├── README.md
├── requirements-streamlit.txt
├── requirements.txt
├── solve_cli.py
├── solve_st.py
└── solve_tk.py
```

## Contributing

Issues and pull requests are welcome. Please add or update tests for behavior changes and run the test suite before submitting a pull request.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).

---

**Free to use, modify, and share.** If you find it useful, consider starring the repository or contributing improvements.
