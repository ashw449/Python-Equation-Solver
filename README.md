# 🧮 Equation Solver

**A free, open-source Python application for solving linear and quadratic equations with multiple interfaces, persistent calculation history, and a shared mathematical engine.**

Equation Solver is a lightweight, cross-platform Python application designed to make solving mathematical equations simple and accessible. Whether you prefer working in a terminal, using a desktop application, or accessing a browser-based interface, Equation Solver provides a consistent experience across all three platforms.

Built with Python, the application uses a modular architecture that separates mathematical calculations, application services, and data storage.

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/Tests-unittest-brightgreen)](.github/workflows/tests.yml)
[![Database](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Platform](https://img.shields.io/badge/Platform-Cross--Platform-orange)](#requirements)

---

## ✨ Features

### Mathematical Capabilities

- **Linear equations:** Solve equations in the form `ax + b = 0`.
- **Quadratic equations:** Solve equations in the form `ax² + bx + c = 0`.
- **Root classification:** Identify real, repeated, complex, and nonexistent roots.
- **Special cases:** Detect equations with no solution or infinitely many solutions.
- **Mathematical validation:** Handle invalid coefficients and unsupported inputs.
- **Consistent calculations:** All interfaces use the same underlying calculation engine.

### Multiple Interfaces

Choose the interface that best suits your workflow.

| Interface | Description | Dependencies |
|---|---|---|
| CLI | Command-line equation solving and history management | Python standard library |
| Tkinter | Desktop application with a graphical interface | Tkinter |
| Streamlit | Browser-based interactive application | Streamlit |

### Calculation History

- Automatically save completed calculations.
- Store calculation records in a local SQLite database.
- Browse previously solved equations.
- Clear calculation history when needed.
- Configure a custom database location.
- Maintain persistent records between application sessions.

### Developer-Friendly Features

- Modular Python architecture.
- Separation of mathematical logic and application interfaces.
- Automated unit testing using `unittest`.
- GitHub Actions continuous integration.
- Configurable environment variables.
- Minimal mandatory dependencies.
- MIT open-source licensing.

---

## 📸 Application Interfaces

Equation Solver supports three different ways to interact with the mathematical engine.

### Command-Line Interface

Run calculations directly from your terminal.

```bash
python solve_cli.py linear 2 -8
python solve_cli.py quadratic 1 -3 2
```

### Desktop Application

Use the Tkinter interface for a graphical desktop experience.

```bash
python solve_tk.py
```

### Web Application

Launch the optional Streamlit interface in your browser.

```bash
streamlit run solve_st.py
```

> **Screenshots:** Add screenshots of the CLI, Tkinter, and Streamlit interfaces here when available.

---

## 🛠️ Requirements

Before installing Equation Solver, ensure that you have the following:

| Requirement | Version |
|---|---|
| Python | 3.10 or newer |
| SQLite | Included with Python |
| Tkinter | Required for desktop interface |
| Streamlit | Optional, for web interface |

**Note:** The CLI application does not require third-party packages. Tkinter may need to be installed separately on certain Linux distributions.

---

## 🚀 Installation

### 1. Clone the Repository

Replace `YOUR_USERNAME` with your GitHub username.

```bash
git clone https://github.com/YOUR_USERNAME/equation-solver.git
cd equation-solver
```

### 2. Create a Virtual Environment

Creating a virtual environment is recommended, particularly when using the optional web interface.

**Windows:**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS/Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

The core CLI and Tkinter application use the Python standard library. Install the optional Streamlit dependencies with:

```bash
pip install -r requirements-streamlit.txt
```

---

## 💻 Usage

### 1. Command-Line Interface

The CLI supports solving equations and managing calculation history.

**Solve a linear equation:**

```bash
python solve_cli.py linear 2 -8
```

This represents:

\[
2x - 8 = 0
\]

**Solve a quadratic equation:**

```bash
python solve_cli.py quadratic 1 -3 2
```

This represents:

\[
x^2 - 3x + 2 = 0
\]

**View calculation history:**

```bash
python solve_cli.py history
```

**Display the latest 10 calculations:**

```bash
python solve_cli.py history --limit 10
```

**Clear calculation history:**

```bash
python solve_cli.py history --clear
```

### 2. Tkinter Desktop Application

Start the desktop application:

```bash
python solve_tk.py
```

The desktop interface provides a graphical way to interact with the equation-solving functionality without requiring terminal commands.

### 3. Streamlit Web Application

Start the Streamlit application:

```bash
streamlit run solve_st.py
```

Once started, Streamlit provides a local browser address where you can access the application.

---

## 🗄️ Data Storage and Privacy

Equation Solver uses SQLite to store calculation history locally.

### Default Database Location

| Operating System | Database Location |
|---|---|
| Windows | `%USERPROFILE%\.equation_solver\history.db` |
| macOS | `~/.equation_solver/history.db` |
| Linux | `~/.equation_solver/history.db` |

### Custom Database Location

You can configure a different database location using the `EQUATION_DB_PATH` environment variable.

**Windows PowerShell:**

```powershell
$env:EQUATION_DB_PATH = "D:\EquationData\history.db"
```

**macOS/Linux:**

```bash
export EQUATION_DB_PATH="/home/user/EquationData/history.db"
```

### Timezone Configuration

If supported by your installation, calculation timestamps can be displayed using a preferred IANA timezone through the `EQUATION_TIMEZONE` environment variable.

For example, to use India Standard Time:

**Windows PowerShell:**

```powershell
$env:EQUATION_TIMEZONE = "Asia/Kolkata"
```

**macOS/Linux:**

```bash
export EQUATION_TIMEZONE="Asia/Kolkata"
```

If the variable is omitted or set to `local`, the system's local timezone is used.

### Privacy

- Calculation history is stored locally.
- No external database service is required.
- The application does not need a cloud account.
- Database files should be excluded from Git tracking.

Your calculation history remains on your device unless you explicitly share the database.

---

## 🧪 Testing

Equation Solver includes automated unit tests using Python's built-in testing framework.

Run the complete test suite:

```bash
python -m unittest discover -s tests -v
```

The tests cover the mathematical calculation engine and database functionality.

### Continuous Integration

The repository includes a GitHub Actions workflow at:

```text
.github/workflows/tests.yml
```

This allows automated tests to run when changes are pushed to the repository or submitted through pull requests.

---

## 📁 Project Structure

```text
equation-solver/
│
├── equation_solver/
│   ├── __init__.py
│   ├── core.py
│   ├── service.py
│   └── storage.py
│
├── tests/
│   ├── test_core.py
│   └── test_storage.py
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── .gitignore
├── LICENSE
├── README.md
├── requirements.txt
├── requirements-streamlit.txt
├── solve_cli.py
├── solve_st.py
└── solve_tk.py
```

### Core Modules

| File | Responsibility |
|---|---|
| `core.py` | Mathematical equation-solving algorithms |
| `service.py` | Application-level calculation services |
| `storage.py` | SQLite database operations |
| `solve_cli.py` | Command-line interface |
| `solve_tk.py` | Tkinter desktop interface |
| `solve_st.py` | Streamlit web interface |

---

## 🏗️ Architecture

The application follows a modular architecture in which all interfaces communicate with the same mathematical engine.

```text
                 USER
                   |
          +--------+--------+
          |        |        |
         CLI    Tkinter  Streamlit
          |        |        |
          +--------+--------+
                   |
          Application Service
                   |
           Mathematical Core
                   |
           Equation Solutions
                   |
             Storage Service
                   |
             SQLite Database
```

This architecture helps maintain consistent mathematical results regardless of the interface being used.

---

## 🤝 Contributing

Contributions, bug reports, feature requests, and suggestions are welcome!

If you would like to contribute:

1. Fork this repository.
2. Create a new feature branch.
3. Implement your improvements.
4. Add or update relevant unit tests.
5. Run the test suite.
6. Submit a pull request.

Example:

```bash
git checkout -b feature/new-feature
```

Run the tests before submitting:

```bash
python -m unittest discover -s tests -v
```

Please ensure that your contributions follow the existing project structure and coding conventions.

---

## 🗺️ Future Improvements

Potential enhancements for future releases include:

- Support for cubic and higher-degree polynomial equations.
- Polynomial equations with configurable degrees.
- Graphical visualization of mathematical functions.
- Step-by-step equation-solving explanations.
- Advanced mathematical analysis.
- Export calculation history to CSV and JSON.
- Improved graphical interfaces.
- Additional mathematical operations.
- More comprehensive automated testing.

---

## 📜 License

Equation Solver is released under the **MIT License**.

You are free to:

- Use the software for personal and commercial purposes.
- Modify the source code.
- Distribute original or modified versions.
- Include the software in other projects.

See the [LICENSE](LICENSE) file for the complete license terms.

---

## 💚 Support the Project

If you find Equation Solver useful:

- ⭐ Star this repository on GitHub.
- 🐛 Report bugs through GitHub Issues.
- 💡 Suggest new features.
- 🔧 Contribute improvements.
- 📢 Share the project with other developers and students.

Your support helps keep this project free, accessible, and open-source.

## ☕ Support the Developer

If you enjoy using Equation Solver and would like to support its continued development, consider making a contribution.

Your support helps fund:

- Development of new mathematical features.
- Bug fixes and performance improvements.
- Development of future Python projects.
- Maintenance of free and open-source software.
- Research and development of advanced features.

### Support through Buy Me a Coffee

<a href="https://buymeacoffee.com/ashw449">
  <img src="https://img.shields.io/badge/Buy_Me_a_Coffee-Support_Development-FFDD00?style=for-the-badge&logo=buy-me-a-coffee&logoColor=black" alt="Buy Me a Coffee">
</a>

### Become a Patreon Supporter

<a href="https://www.patreon.com/AshwinRaghu">
  <img src="https://img.shields.io/badge/Patreon-Become_a_Supporter-FF424D?style=for-the-badge&logo=patreon&logoColor=white" alt="Become a Patreon Supporter">
</a>

Whether it's a one-time contribution or ongoing support, every contribution is appreciated.

**Thank you for supporting independent development and open-source software!**

---

**Made with Python. Built for simplicity. Open-source for everyone.**

*Free to use, modify, and share under the MIT License.*
