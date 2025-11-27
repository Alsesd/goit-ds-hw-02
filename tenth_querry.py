import sqlite3

def execute_querry():
    with sqlite3.connect('tables.db') as con:
        cur = con.cursor()
        cur.execute('''
                    SELECT tasks.status_id, COUNT(*) as count
                    FROM tasks
                    GROUP BY tasks.status_id
                    ''', ())
        results = cur.fetchall()
    return results
print(execute_querry())