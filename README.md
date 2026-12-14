# LibraryDesk – Library Management System

A web-based Library Management System developed using Python Flask and SQLite. The application provides an administrator interface for managing book records, monitoring library inventory and searching the book catalogue.

## 1. Project Overview

LibraryDesk is a web-based application designed to simplify basic library catalogue management. It provides an administrator dashboard and a centralised database for storing and managing book information.

The project is developed as an initial working prototype for ICT308 – Project 2.

## 2. Features

### Administrator Authentication
- Administrator login and logout.
- Password verification using password hashing.
- Protected dashboard and book management pages.

### Dashboard
- Total number of book titles.
- Total number of book copies.
- Available book copies.
- Unavailable book copies.
- Recently added books.

### Book Management
- Add new book records.
- Edit existing book information.
- Delete book records.
- Search books by title, author or category.
- Validate required fields and book quantities.

### Database Management
- SQLite database integration.
- Automatic database and table creation.
- Sample book records inserted during initial setup.
- Persistent storage of book information.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| SQLite | Database management |
| HTML5 | Web page structure |
| CSS3 | Interface styling |
| JavaScript | Frontend functionality |
| Git | Version control |
| GitHub | Source code management |

## 4. System Requirements

- Python 3.10 or later
- pip package manager
- Visual Studio Code or another Python editor
- Modern web browser

## 5. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with the actual repository URL.

### Step 2: Open the Project

Open the downloaded project folder in Visual Studio Code.

### Step 3: Create a Virtual Environment

On Windows:

```bash
py -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
python app.py
```

### Step 6: Open the Application

Open your browser and visit:

```text
http://127.0.0.1:5000
```

The application automatically initialises the SQLite database and creates the required tables and initial sample records when started.

## 6. Project Structure

```text
LibraryManagementSystem/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── database/
│
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── dashboard.html
│   └── books.html
│
└── static/
    ├── css/
    │   └── style.css
    │
    └── js/
        └── app.js
```

Note: The SQLite database file is generated locally when the application runs and is excluded from version control.

## 7. Database Design

The application uses SQLite with the following main tables:

**Users**
- id
- name
- email
- password_hash
- role

**Books**
- id
- title
- author
- category
- isbn
- quantity
- available

The database stores administrator account information and book catalogue records.

## 8. Current Project Scope

The current prototype focuses on administrator authentication, dashboard statistics and book catalogue management.

The following functionalities are outside the current implementation scope and may be considered for future development:

- Member and student management
- Book borrowing and issuing
- Book return processing
- Due-date tracking
- Fine calculation
- Library reports and analytics
- Notifications

## 9. Version Control

Git and GitHub are used to manage the source code and track development changes.

The repository uses the following branches:

- `main` – Main project version.
- `development` – Development and testing changes.

Changes are reviewed and merged into the main branch through pull requests when appropriate.

## 10. Security Considerations

This project is an academic demonstration prototype. Before production deployment, additional security measures should be implemented, including secure secret-key configuration, replacement of demonstration credentials, disabling debug mode, CSRF protection and production-grade hosting.

The application should not be used to store real personal or sensitive information in its current demonstration configuration.

---

**Project:** LibraryDesk – Library Management System  
**Unit:** ICT308 – Project 2  
**Project Type:** Web-Based Application  
**Backend:** Python Flask  
**Database:** SQLite
