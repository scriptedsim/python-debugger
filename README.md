
# Python Debugger

A Django-based project exploring Python debugging and diagnostic workflows.

The goal of this project is to develop a web application that helps developers understand Python errors, inspect traceback information, and make debugging easier.

> **Project status:** Work in Progress 🚧

## Objective

Debugging is an essential part of software development, but understanding error messages and tracing their causes can be challenging, especially for beginners.

This project aims to explore how a web-based application can make Python debugging and error diagnosis more accessible.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Django | Web application framework |
| HTML, CSS | Frontend development |

## Project Structure

```text
python-debugger/
│
├── diagnostics/
│
├── mysite/
│
├── manage.py
├── sample.py
└── .gitignore
```

## Getting Started

### Prerequisites

- Python 3
- pip

### 1. Clone the repository

```bash
git clone https://github.com/scriptedsim/python-debugger.git
```

### 2. Navigate to the project

```bash
cd python-debugger
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows:

```bash
.venv\Scripts\activate
```

macOS / Linux:

```bash
source .venv/bin/activate
```

### 5. Install Django

```bash
pip install django
```

### 6. Run the development server

```bash
python manage.py runserver
```

Open the local development address displayed in your terminal.

## Planned Features

- Python traceback analysis.
- Identification of common Python exceptions.
- Clear explanations of error messages.
- Suggestions for possible debugging approaches.
- Example-based debugging exercises.
- A simple, accessible web interface.

*The features above are planned and are not yet represented as completed functionality.*

## Learning Objectives

Through this project, I aim to strengthen my understanding of:

- Django application architecture.
- Python exception handling.
- Debugging and traceback analysis.
- Backend development.
- Building practical developer tools.

## Future Improvements

- Implement the core diagnostic functionality.
- Add automated tests.
- Improve error handling and input validation.
- Build a clean frontend interface.
- Add documentation and practical examples.
