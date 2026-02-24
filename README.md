# 📚 Web Scraping Project — books.toscrape.com

A clean, modular Python web scraping project using **BeautifulSoup** and **Requests**
to extract book data from a public website, clean it, and export it for analysis.

---

## 📁 Project Structure

```
web_scraping_project/
├── config/
│   └── settings.py          # All configs: URLs, paths, delays
├── src/
│   ├── scraper.py            # HTTP fetching & page navigation
│   ├── parser.py             # HTML parsing & data extraction
│   ├── cleaner.py            # Data cleaning & transformation
│   └── exporter.py          # Save CSV, Excel, charts, report
├── data/
│   ├── raw/books_raw.csv     # Original scraped data
│   └── processed/           # Cleaned CSV + Excel
├── output/
│   ├── charts/               # PNG visualisations
│   └── reports/              # Text summary report
├── notebooks/
│   └── analysis.ipynb        # Jupyter EDA notebook
├── tests/
│   ├── test_scraper.py       # Unit tests for scraper
│   └── test_parser.py        # Unit tests for parser
├── logs/scraper.log          # Auto-generated run logs
├── main.py                   # ▶ Run this to start
├── requirements.txt
└── .gitignore
```

---

## ⚙️ Setup

### 1. Clone or download the project
```bash
git clone https://github.com/yourname/web_scraping_project.git
cd web_scraping_project
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Scraper

```bash
python main.py
```

This will:
1. Scrape 5 pages (~100 books) from books.toscrape.com
2. Save raw data to `data/raw/books_raw.csv`
3. Clean & save to `data/processed/books_cleaned.csv` + `.xlsx`
4. Generate charts in `output/charts/`
5. Write a summary report to `output/reports/summary_report.txt`
6. Log everything to `logs/scraper.log`

---

## ⚙️ Configuration

Edit `config/settings.py` to customise:

| Setting     | Default | Description                      |
|-------------|---------|----------------------------------|
| `MAX_PAGES` | `5`     | Number of pages to scrape (max 50) |
| `DELAY`     | `0.5s`  | Wait time between requests       |
| `RETRIES`   | `3`     | Retry attempts on failure        |

---

## 🧪 Run Tests

```bash
pytest tests/ -v
```

With coverage report:
```bash
pytest tests/ --cov=src --cov-report=term-missing
```

---

## 📊 Output Files

| File | Description |
|------|-------------|
| `data/raw/books_raw.csv` | Raw scraped data |
| `data/processed/books_cleaned.csv` | Cleaned data |
| `data/processed/books_cleaned.xlsx` | Excel version |
| `output/charts/price_distribution.png` | Price histogram |
| `output/charts/ratings_chart.png` | Rating bar chart |
| `output/charts/price_vs_rating.png` | Scatter plot |
| `output/reports/summary_report.txt` | Key stats |
| `logs/scraper.log` | Full run log |

---

## 🔧 Tech Stack

- **requests** — HTTP requests
- **BeautifulSoup4** — HTML parsing
- **lxml** — Fast HTML parser
- **pandas** — Data cleaning & analysis
- **openpyxl** — Excel export
- **matplotlib / seaborn** — Visualisations
- **pytest** — Unit testing

---

## 📝 License
MIT — free to use and modify.
