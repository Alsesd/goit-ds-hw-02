import sqlite3

def execute_querry():
    with sqlite3.connect('tables.db') as con:
        cur = con.cursor()
        cur.execute('''
                    SELECT tasks.id, tasks.title
                    FROM tasks
                    WHERE description IS NULL
                    ''', ())
        results = cur.fetchall()
    return results
print(execute_querry())