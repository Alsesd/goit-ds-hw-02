import sqlite3

mail = '%@example.net'

def execute_query(mail):
    with sqlite3.connect('tables.db') as con:
        cur = con.cursor()
        cur.execute('''
                    SELECT u.fullname, u.id, u.email
                    FROM users as u
                    WHERE u.email LIKE ?
                    ''', (mail, ))
        results = cur.fetchall()
    return results
print(execute_query(mail))
