# 🖊️ Stationery Haven

A Flask-based web application for a stationery store with user authentication and product browsing.

---

## Project Structure

```
stationery-store/
│
├── app.py                  # Main Flask application
├── images/
│   └── background.jpg      # Background image
├── templates/
│   ├── index.html          # Home/landing page
│   ├── login.html          # Login page
│   ├── register.html       # Registration page
│   └── stationary.html     # Product listing page
├── static/
│   ├── indexstyle.css      # Styles for home page
│   ├── loginstyle.css      # Styles for login page
│   ├── registyle.css       # Styles for registration page
│   └── style.css           # Global styles
└── README.md
```

---

## Features

- **User Registration** – Create an account with username, password, and email
- **User Login** – Authenticate with existing credentials
- **Product Listing** – Browse stationery products with add-to-cart functionality
- **Responsive UI** – Clean, styled interface with a frosted-glass navbar

---

## Tech Stack

| Layer      | Technology         |
|------------|--------------------|
| Backend    | Python / Flask     |
| Frontend   | HTML, CSS          |
| Database   | MySQL              |
| Connector  | mysql-connector-python |

---

## Setup & Installation

### 1. Clone the Repository
```bash
git clone https://github.com/kshama-purohit/stationery-store.git
cd stationery-store
```

### 2. Install Dependencies
```bash
pip install flask mysql-connector-python
```

### 3. Configure the Database

Create a MySQL database and update the credentials in `app.py`:

```python
dbinfo = {
    'host': 'localhost',
    'user': 'your_mysql_username',
    'password': 'your_mysql_password',
    'database': 'abcaproject'
}
```

Then create the `users` table:

```sql
CREATE DATABASE abcaproject;
USE abcaproject;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    email VARCHAR(100) NOT NULL
);
```

### 4. Organize Static Files

Make sure your project follows Flask conventions:
- HTML files go in the `templates/` folder
- CSS files and images go in the `static/` folder

### 5. Run the App
```bash
python app.py
```

Visit `http://127.0.0.1:5000` in your browser.

---

## Security Notes

> This project is intended for educational purposes.

- Passwords are currently stored as **plain text** — consider using `werkzeug.security` to hash passwords before storing them
- Never commit real credentials to GitHub — use environment variables or a `.env` file

**Recommended improvement:**
```python
from werkzeug.security import generate_password_hash, check_password_hash

# On register:
hashed = generate_password_hash(password)

# On login:
check_password_hash(stored_hash, entered_password)
```

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE)
