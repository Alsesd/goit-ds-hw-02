import sqlite3

def execute_querry():
    with sqlite3.connect('tables.db') as con:
        cur = con.cursor()
        cur.execute('''
            SELECT u.fullname, COUNT(t.id) as task_count 
            FROM users as u
            LEFT JOIN tasks as t ON u.id = t.user_id
            GROUP BY u.id, u.fullname
            ''',())
        results = cur.fetchall()
    return results
print(execute_querry())