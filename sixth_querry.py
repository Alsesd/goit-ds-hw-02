from calendar import c
import sqlite3

def execute_querry():
    with sqlite3.connect('tables.db') as con:
        cur = con.cursor()
        cur.execute('''
                    SELECT t.title, t.id
                    FROM tasks as t
                    WHERE t.status_id = (SELECT id FROM status WHERE name IS NOT 'Completed')
                    ''', ())
        results = cur.fetchall()
    return results
print(execute_querry())