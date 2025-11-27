import sqlite3

def execute_querry():
    with sqlite3.connect('tables.db') as con:
        cur = con.cursor()
        cur.execute('''
                    SELECT tasks.title, tasks.id, users.email, users.fullname, users.id
                    FROM tasks
                    LEFT JOIN users ON tasks.user_id = users.id
                    WHERE users.email LIKE '%@example.net'
                    ''',())
        results = cur.fetchall()
    return results
print(execute_querry())
