import sqlite3

user_id = 7
def first_querry(user_id):
    with sqlite3.connect('tables.db') as con:
        cur = con.cursor()
        cur.execute('''
            SELECT u.fullname, t.title
            FROM users as u
            LEFT JOIN tasks as t ON u.id = t.user_id
            WHERE t.user_id = ?
            ''', (user_id, ))
        results = cur.fetchall()
    return results

print(first_querry(user_id))   

