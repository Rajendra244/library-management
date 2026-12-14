# LibraryDesk — Library Management System

A web-based library catalogue management application built with Python, Flask, SQLite, HTML, CSS and JavaScript.

## Current functionality

- Administrator sign-in and sign-out
- Dashboard showing book-title, copy and availability totals
- Book catalogue with add, edit and delete operations
- Search by book title, author or category
- SQLite database initialised by the application, with sample catalogue records on first run
- Responsive dashboard and catalogue interface

## Technology stack

- Python 3.10 or later
- Flask
- SQLite
- HTML, CSS and JavaScript

## Run locally on Windows

1. Install Python 3.10 or later.
2. Open this project folder in Visual Studio Code.
3. Open a terminal and create a virtual environment:

   ```powershell
   py -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

4. Install the dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

5. Start the application:

   ```powershell
   py app.py
   ```

6. Open `http://127.0.0.1:5000` in a browser.

The application creates the SQLite database file (`library.db`) when it is first run. The database file and virtual environment are excluded from version control; each developer creates them locally.

## Project structure

```text
LibraryManagementSystem/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── dashboard.html
│   └── books.html
└── static/
    ├── css/style.css
    └── js/app.js
```

## Project scope

This version covers administrator access and book-catalogue management. Member management, borrowing, returns, due-date tracking, fines and reporting are not included in the current implementation.

## Development and security notes

This is an academic demonstration application, not a production deployment. Before deployment, configure a strong secret key through an environment variable, replace the demonstration administrator credentials, disable Flask debug mode, and add appropriate protections such as CSRF protection and production-grade deployment settings. Do not store real personal or sensitive information in the demonstration database.
