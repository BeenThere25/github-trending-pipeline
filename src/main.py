import requests
import sqlite3

def fetch_and_save_to_sql():
    url = "https://api.github.com/search/repositories?q=stars:>10000&sort=stars&order=desc"
    db_name = "github_data.db"

    try:
        print("Fetching data...")
        response = requests.get(url)
        response.raise_for_status()
        repositories = response.json()['items']

        # 1. Connect to SQLite (creates the file if it doesn't exist)
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()

        # 2. Create a Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS repos (
                id INTEGER PRIMARY KEY,
                name TEXT,
                stars INTEGER,
                language TEXT,
                url TEXT
            )
        ''')

        # 3. Insert Data
        for repo in repositories[:20]:
            cursor.execute('''
                INSERT OR REPLACE INTO repos (name, stars, language, url)
                VALUES (?, ?, ?, ?)
            ''', (repo["name"], repo["stargazers_count"], repo["language"], repo["html_url"]))

        # 4. Commit and Close
        conn.commit()
        conn.close()
        print(f"Successfully saved data to {db_name}!")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    fetch_and_save_to_sql()
    