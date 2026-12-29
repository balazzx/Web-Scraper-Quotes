# 🕸️ Web Scraper for Headlines & Quotes

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/BeautifulSoup-Web%20Scraping-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/InternCircle-Project%2004-purple?style=for-the-badge" />
</p>

<p align="center">
  **Extracting Quotes, Authors and Tags from the Web Using Python**
</p>

---

## 📌 About the Project

Web Scraper for Headlines & Quotes is a Python-based web scraping application developed to collect quotes from a public practice website.

Using the Requests library and BeautifulSoup, this application extracts quote text, author names and associated tags from multiple web pages.

The collected information is automatically stored in JSON and text files for easy access and analysis.

## ✨ Features

| Feature | Description |
|---|---|
| 🌐 Web Scraping | Collect quotes from a public website |
| 🔍 Data Extraction | Extract quotes, authors and tags |
| 📄 Multiple Pages | Automatically navigate through pages |
| 📦 JSON Storage | Save structured data in JSON format |
| 📝 Text Storage | Generate a readable text file |
| 📊 Summary Report | Display scraping statistics |
| 🏆 Author Analysis | Find the most quoted author |
| 🏷️ Tag Analysis | Find the most common tag |
| ⚠️ Error Handling | Handle request failures and timeouts |
| ⏳ Polite Scraping | Include a delay between requests |

## 🛠️ Technologies Used

- Python
- Requests
- BeautifulSoup4
- JSON
- Collections Counter
- Time Module

## 🌍 Data Source

**Website:** [Quotes to Scrape](https://quotes.toscrape.com/)

This website is designed for practising web scraping and is used as the project's data source.

## 📂 Project Structure

```text
Web-Scraper-Quotes/
│
├── scraper.py
├── requirements.txt
├── quotes.json
├── quotes.txt
└── README.md
```

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/balazzx/Web-Scraper-Quotes.git
```

### 2. Open the Project Folder

```bash
cd Web-Scraper-Quotes
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python scraper.py
```

## 📊 Scraping Results

The application successfully collected **100 quotes** during testing.

- Total quotes collected: 100
- First extracted author: Albert Einstein
- Output formats: JSON and TXT

## 📁 Output Files

**quotes.json**

Stores all extracted quotes in structured JSON format, including quote text, author and tags.

**quotes.txt**

Stores the extracted information in a clean, readable text format.

## 🎯 Learning Outcomes

Through this project, I practised:

- Sending HTTP requests using Python
- Understanding HTML page structures
- Extracting website content using BeautifulSoup
- Navigating multiple web pages
- Handling request errors and timeouts
- Working with JSON files
- Analysing collected data

## 🔐 Responsible Web Scraping

- Used a public website designed for scraping practice.
- Included request timeouts.
- Added a one-second delay between page requests.
- Used a descriptive User-Agent.
- Avoided scraping private or login-protected information.

## 🔮 Future Improvements

- Extract technology news headlines from permitted sources.
- Add CSV export functionality.
- Create a graphical user interface.
- Add keyword-based search and filtering.

## 👨‍💻 Author

**Balasubramaniyam S**

Python Programming Intern | Computer Science and Engineering Student

---

<p align="center">
  ⭐ Thank you for visiting this project!
</p>

<p align="center">
  **Built with ❤️ using Python**
</p>