import sqlite3

def create_database(sql):
    conn = sqlite3.connect('tables.db')
    cursor = conn.cursor()
    cursor.executescript(sql)
    conn.commit()
    conn.close()

if __name__ == "__main__":
    with open('tables.sql', 'r') as file:
        sql = file.read()
    create_database(sql)