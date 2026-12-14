from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
from pathlib import Path
from functools import wraps

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / 'library.db'
app = Flask(__name__)
app.secret_key = 'change-this-demo-secret-key'


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as db:
        db.execute('''CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'admin'
        )''')
        db.execute('''CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            category TEXT NOT NULL,
            isbn TEXT,
            quantity INTEGER NOT NULL DEFAULT 1,
            available INTEGER NOT NULL DEFAULT 1
        )''')
        admin = db.execute('SELECT id FROM users WHERE email = ?', ('admin@library.com',)).fetchone()
        if not admin:
            db.execute('INSERT INTO users (name,email,password_hash,role) VALUES (?,?,?,?)',
                       ('Library Admin', 'admin@library.com', generate_password_hash('admin123'), 'admin'))
        count = db.execute('SELECT COUNT(*) AS total FROM books').fetchone()['total']
        if count == 0:
            sample_books = [
                ('The Great Gatsby', 'F. Scott Fitzgerald', 'Fiction', '9780743273565', 5, 4),
                ('Clean Code', 'Robert C. Martin', 'Technology', '9780132350884', 3, 2),
                ('Atomic Habits', 'James Clear', 'Self Development', '9780735211292', 4, 4),
                ('Introduction to Algorithms', 'Thomas H. Cormen', 'Technology', '9780262046305', 2, 1),
            ]
            db.executemany('INSERT INTO books (title,author,category,isbn,quantity,available) VALUES (?,?,?,?,?,?)', sample_books)


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return view(*args, **kwargs)
    return wrapped


@app.route('/', methods=['GET', 'POST'])
def login():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        with get_db() as db:
            user = db.execute('SELECT * FROM users WHERE email = ?', (email,)).fetchone()
        if user and check_password_hash(user['password_hash'], password):
            session['user_id'] = user['id']
            session['user_name'] = user['name']
            flash('Welcome back! You are now signed in.', 'success')
            return redirect(url_for('dashboard'))
        flash('Email or password is incorrect.', 'error')
    return render_template('login.html')


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))


@app.route('/dashboard')
@login_required
def dashboard():
    with get_db() as db:
        stats = {
            'total_titles': db.execute('SELECT COUNT(*) FROM books').fetchone()[0],
            'total_copies': db.execute('SELECT COALESCE(SUM(quantity),0) FROM books').fetchone()[0],
            'available': db.execute('SELECT COALESCE(SUM(available),0) FROM books').fetchone()[0],
            'unavailable': db.execute('SELECT COALESCE(SUM(quantity-available),0) FROM books').fetchone()[0],
        }
        recent = db.execute('SELECT * FROM books ORDER BY id DESC LIMIT 5').fetchall()
    return render_template('dashboard.html', stats=stats, recent=recent)


@app.route('/books', methods=['GET', 'POST'])
@login_required
def books():
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        author = request.form.get('author', '').strip()
        category = request.form.get('category', '').strip()
        isbn = request.form.get('isbn', '').strip()
        try:
            quantity = int(request.form.get('quantity', '1'))
            if quantity < 1:
                raise ValueError
        except ValueError:
            flash('Quantity must be a whole number greater than zero.', 'error')
            return redirect(url_for('books'))
        if not title or not author or not category:
            flash('Please complete the title, author and category fields.', 'error')
            return redirect(url_for('books'))
        with get_db() as db:
            db.execute('INSERT INTO books (title,author,category,isbn,quantity,available) VALUES (?,?,?,?,?,?)',
                       (title, author, category, isbn, quantity, quantity))
        flash('Book added successfully.', 'success')
        return redirect(url_for('books'))
    query = request.args.get('q', '').strip()
    with get_db() as db:
        if query:
            rows = db.execute('''SELECT * FROM books WHERE title LIKE ? OR author LIKE ? OR category LIKE ? ORDER BY title''',
                              (f'%{query}%', f'%{query}%', f'%{query}%')).fetchall()
        else:
            rows = db.execute('SELECT * FROM books ORDER BY title').fetchall()
    return render_template('books.html', books=rows, query=query)


@app.route('/books/<int:book_id>/edit', methods=['POST'])
@login_required
def edit_book(book_id):
    title = request.form.get('title', '').strip()
    author = request.form.get('author', '').strip()
    category = request.form.get('category', '').strip()
    isbn = request.form.get('isbn', '').strip()
    if not title or not author or not category:
        flash('Please complete the title, author and category fields.', 'error')
        return redirect(url_for('books'))
    try:
        quantity = int(request.form.get('quantity', '1'))
        if quantity < 1:
            raise ValueError
    except ValueError:
        flash('Quantity must be a whole number greater than zero.', 'error')
        return redirect(url_for('books'))
    with get_db() as db:
        existing = db.execute('SELECT quantity, available FROM books WHERE id = ?', (book_id,)).fetchone()
        if existing:
            borrowed = existing['quantity'] - existing['available']
            if quantity < borrowed:
                flash('Quantity cannot be lower than the number of borrowed copies.', 'error')
            else:
                available = quantity - borrowed
                db.execute('UPDATE books SET title=?,author=?,category=?,isbn=?,quantity=?,available=? WHERE id=?',
                           (title, author, category, isbn, quantity, available, book_id))
                flash('Book updated successfully.', 'success')
    return redirect(url_for('books'))


@app.route('/books/<int:book_id>/delete', methods=['POST'])
@login_required
def delete_book(book_id):
    with get_db() as db:
        db.execute('DELETE FROM books WHERE id = ?', (book_id,))
    flash('Book deleted.', 'success')
    return redirect(url_for('books'))


if __name__ == '__main__':
    init_db()
    app.run(debug=True)
