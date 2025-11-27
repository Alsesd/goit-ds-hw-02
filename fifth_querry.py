import sqlite3

def execute_querry():
    with sqlite3.connect('tables.db') as con:
        cur = con.cursor()
        cur.execute('''
        INSERT INTO tasks (title, user_id, status_id)
        VALUES (?, ?, (SELECT id FROM status WHERE name = 'New'))
        ''', ('New Task from Query', 3, ))
        con.commit()
        results = cur.fetchall()
    return results
print(execute_querry())