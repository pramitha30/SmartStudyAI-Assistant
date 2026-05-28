import sqlite3

DB_PATH = "database/chat_history.db"

def initialize_db():

    conn = sqlite3.connect(
        DB_PATH
    )

    cursor = conn.cursor()

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS history(

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    question TEXT,

    answer TEXT

    )

    """)

    conn.commit()

    conn.close()


def save_chat(question, answer):

    conn = sqlite3.connect(
        DB_PATH
    )

    cursor = conn.cursor()

    cursor.execute(

    "INSERT INTO history(question,answer) VALUES (?,?)",

    (question,answer)

    )

    conn.commit()

    conn.close()


def get_history():

    conn = sqlite3.connect(
        DB_PATH
    )

    cursor = conn.cursor()

    cursor.execute(

    "SELECT question,answer FROM history ORDER BY id DESC LIMIT 10"

    )

    rows = cursor.fetchall()

    conn.close()

    return rows