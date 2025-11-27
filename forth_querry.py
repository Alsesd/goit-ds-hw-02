import sqlite3

def execute_querry():
    with sqlite3.connect('tables.db') as con:
        cur = con.cursor()
        cur.execute('''
            SELECT u.fullname 
            FROM users as u
            WHERE u.id NOT IN (SELECT t.user_id FROM tasks as t)
            ''',())
        results = cur.fetchall()
    return results
