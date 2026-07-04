# 📚 Book Parser

Production-ready Python scraper for collecting book data from [books.toscrape.com](https://books.toscrape.com/) with storage in PostgreSQL.

---

## 🚀 Features

* Scrapes:

  * Book title
  * Genre
  * Price
  * Product URL
* Automatic pagination handling
* Randomized User-Agent rotation
* Request throttling (2–5 seconds delay)
* PostgreSQL integration
* Modular and scalable project structure

---

## 🏗 Project Structure

```
book_parser/
│
├── main.py              # Entry point
├── config.py            # Configuration (DB, URLs)
├── db.py                # Database logic
│
├── parser/
│   ├── scraper.py       # Core scraping logic
│   └── utils.py         # Helper functions
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```
git clone https://github.com/yourusername/book_parser.git
cd book_parser
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

---

## 🛢 Database Setup

Make sure PostgreSQL is installed and running.

Create database:

```
CREATE DATABASE books_db;
```

Update credentials in `config.py`:

```
DB_CONFIG = {
    "dbname": "books_db",
    "user": "postgres",
    "password": "your_password",
    "host": "localhost",
    "port": "5432"
}
```

---

## ▶️ Usage

Run the parser:

```
python main.py
```

Data will be automatically stored in the `books` table.

---

## 🧠 Technical Notes

* Uses `requests` + `BeautifulSoup` for static HTML parsing
* Implements basic anti-bot evasion:

  * Random User-Agent (`fake-useragent`)
  * Random delays between requests
* Designed for extensibility and easy scaling

---

## ⚠️ Disclaimer

This project is intended for educational purposes only.
Always review a website’s Terms of Service before scraping.

---

## 📦 Dependencies

* requests
* beautifulsoup4
* psycopg2-binary
* fake-useragent

---

## 🔮 Future Improvements

* Async scraping (aiohttp / asyncio)
* Retry & error handling
* Logging system
* Docker support
* Environment variables (.env)
* Data validation & normalization

---

## 👨‍💻 Author

Developed as a learning project to practice web scraping, clean architecture, and backend integration.
