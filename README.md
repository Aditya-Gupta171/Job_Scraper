# 🚀 Hirist Job Scraper

A powerful Python-based web scraper that extracts job listings from [Hirist.tech](https://www.hirist.tech)Built with Selenium and undetected-chromedriver to bypass bot detection.

## ✨ Features

- 🎯 **Smart Scraping**: Extracts 12+ data points per job including title, company, location, salary, tech stack, and more
- 🤖 **Bot Detection Bypass**: Uses undetected-chromedriver to avoid CAPTCHAs
- 📊 **Multiple Export Formats**: Saves data in both CSV and JSON formats
- 🔄 **Pagination Support**: Automatically navigates through multiple pages
- ⚡ **Configurable**: Set max jobs, headless mode, and browser type via CLI
- 🛡️ **Error Handling**: Graceful handling of missing fields and connection issues

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8+** (Download from [python.org](https://www.python.org/downloads/))
- **Google Chrome** browser (latest version)
- **Git** (optional, for cloning)

## 🔧 Installation & Setup

### Step 1: Clone or Download the Repository

```bash
git clone <repository-url>
cd hirist_scraper
```
### Step 2: Create Virtual Environment

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt.

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:

- `selenium` - Web automation
- `undetected-chromedriver` - Bypass bot detection
- `beautifulsoup4` - HTML parsing (optional)

## 🚀 Usage

### Basic Command (Default: 50 jobs)

```bash
python main.py
```

### Scrape Specific Number of Jobs

```bash
python main.py --max-jobs 10
```

### Run in Headless Mode (No Browser Window)

```bash
python main.py --max-jobs 20 --headless
```

### All Options

```bash
python main.py --max-jobs 100 --headless --browser chrome
```

## 📊 Output Files

After successful execution, you'll find two files in the `data/` folder:

### 1. `hirist_jobs.csv`

Excel-compatible spreadsheet with columns:

- Job Title
- Company Name
- Location
- Experience Required
- Tech Stack
- Salary Range
- Posted Date
- Job URL
- And more...

### 2. `hirist_jobs.json`

Structured JSON format for programmatic access.

**Example JSON Entry:**

```json
{
  "job_title": "BrowserStack - Technical Lead",
  "company_name": "BrowserStack",
  "location": "Mumbai",
  "experience_required": "5 - 10 Years",
  "tech_stack": "Backend Architecture, Ruby Programming, Node.js, Python",
  "job_description": "Full description...",
  "posted_date": "19/11/2025",
  "job_url": "https://www.hirist.tech/j/..."
}
```

## 🛠️ Project Structure

```
hirist_scraper/
├── main.py                 # Entry point - CLI interface
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── .gitignore             # Git ignore rules
├── data/                  # Output folder (auto-created)
│   ├── hirist_jobs.csv
│   └── hirist_jobs.json
└── scraper/               # Core scraper package
    ├── __init__.py
    ├── browser.py         # Browser automation
    ├── config.py          # Configuration settings
    ├── hirist_scraper.py  # Main scraping logic
    ├── models.py          # Data models (Job class)
    ├── exporters.py       # CSV/JSON export functions
    └── utils.py           # Helper functions
```

## 🎯 Command Line Options

| Option       | Short | Default  | Description                      |
| ------------ | ----- | -------- | -------------------------------- |
| `--max-jobs` | `-m`  | `50`     | Maximum number of jobs to scrape |
| `--headless` | `-hl` | `False`  | Run browser in headless mode     |
| `--browser`  | `-b`  | `chrome` | Browser to use (chrome/firefox)  |

## ⚠️ Common Issues & Solutions

### Issue 1: `PermissionError: [Errno 13] Permission denied`

**Cause:** CSV/JSON file is open in Excel or another program.

**Solution:** Close the file and run again.

---

### Issue 2: `chromedriver` version mismatch

**Solution:** The script auto-downloads the correct ChromeDriver. If issues persist:

```bash
pip uninstall undetected-chromedriver
pip install undetected-chromedriver
```

---

### Issue 3: Scraper runs but extracts no data

**Possible causes:**

- Hirist changed their HTML structure
- Bot detection triggered
- Network issues

**Solution:**

1. Try running without `--headless` to see what's happening
2. Increase sleep times in `hirist_scraper.py`
3. Check your internet connection

---

### Issue 4: `ModuleNotFoundError: No module named 'selenium'`

**Solution:** Activate virtual environment first:

```bash
# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate

# Then install dependencies
pip install -r requirements.txt
```

## 🔍 How It Works

1. **Navigation**: Opens Hirist product jobs listing page
2. **Link Collection**: Scrolls and collects job detail URLs from pagination
3. **Detail Extraction**: Visits each job page and extracts:
   - Job title, company, location
   - Experience, salary, tech stack
   - Full job description
   - Posted date and URL
4. **Export**: Saves all data to CSV and JSON files

## 🎨 Customization

### Change Job Category

Edit `scraper/config.py`:

```python
HIRIST_BASE_URL = "https://www.hirist.tech"
# Change to different category:
# /product-jobs
# /python-jobs
# /java-jobs
# etc.
```

### Adjust Scraping Speed

Edit sleep times in `scraper/hirist_scraper.py`:

```python
time.sleep(3)  # Wait 3 seconds after page load
```

Increase for slower but more reliable scraping.

### Add More Fields

1. Inspect Hirist job page HTML
2. Find CSS selector for new field
3. Add extraction in `parse_job_page()` method
4. Update `models.py` Job class

## 📚 Tech Stack

- **Python 3.8+** - Programming language
- **Selenium 4.x** - Web automation framework
- **undetected-chromedriver** - Bot detection bypass
- **Chrome/Chromium** - Browser engine

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is for educational purposes only. Please respect Hirist.tech's Terms of Service and robots.txt when scraping.

## ⚖️ Disclaimer

This scraper is intended for personal use and educational purposes. Users are responsible for:

- Respecting website terms of service
- Not overloading servers with requests
- Complying with data protection laws
- Using scraped data ethically

**Always check a website's `robots.txt` and Terms of Service before scraping.**

## 👨‍💻 Author

Built with ❤️ for job seekers and recruiters looking to analyze the tech job market.

## 🙋‍♂️ Support

Having issues? Try these:

1. ✅ Check **Common Issues** section above
2. 📖 Read through code comments in `scraper/` files
3. 🔍 Search existing GitHub issues
4. 🆕 Open a new issue with:
   - Error message
   - Python version (`python --version`)
   - OS (Windows/Mac/Linux)
   - Steps to reproduce

---

**Happy Scraping! 🎉**
