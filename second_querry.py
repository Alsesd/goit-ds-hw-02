import sqlite3

status_name = 'New'
user_id = 5

def first_querry(user_id, status_name = None):
    with sqlite3.connect('tables.db') as con:
        cur = con.cursor()
        cur.execute('''
            SELECT u.fullname, t.title
            FROM users as u
            LEFT JOIN tasks as t ON u.id = t.user_id
            WHERE (t.user_id = ?) AND ( ? is NULL OR t.status_id = (SELECT id FROM status WHERE name = ?))
            ''', (user_id, status_name, status_name))
        results = cur.fetchall()
    return results

print(first_querry(user_id, status_name))   
