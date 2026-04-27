# GitHub Trending Repositories Pipeline

A Python-based Data Engineering pipeline that extracts trending repository data from the GitHub API, processes it, and stores it in a structured SQLite database for analytics.

## ⚙️ How it Works
1. **Extraction**: Fetches live data from GitHub REST API.
2. **Transformation**: Cleans and filters the JSON data using Python.
3. **Loading**: Stores the processed records into a SQLite database.
4. **Analytics**: Runs SQL queries to generate insights on programming language popularity.

## 🚀 Tech Stack
- **Language**: Python 3.14
- **Library**: `requests` (API communication)
- **Database**: `SQLite` (SQL storage)

## 📊 Analytics Example
The system can calculate the average stars per programming language:
- **Python**: 250,000+ avg stars
- **JavaScript**: 180,000+ avg stars