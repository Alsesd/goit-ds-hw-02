import sqlite3

def execute_querry():
    with sqlite3.connect('tables.db') as con:
        cur = con.cursor()
        cur.execute('''
            SELECT u.fullname, t.title 
            FROM tasks as t
            INNER JOIN users as u ON t.user_id = u.id
            WHERE t.status_id = (SELECT id FROM status WHERE name = 'In Progress')
            ''',())
        results = cur.fetchall()
    return results
print(execute_querry())