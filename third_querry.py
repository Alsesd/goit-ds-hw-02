import sqlite3

task_id = 10
new_status = 'In Progress'

def execute_querry():
    with sqlite3.connect('tables.db') as con:
        cur = con.cursor()
        cur.execute('''
            UPDATE tasks
            SET status_id = (SELECT id FROM status WHERE name = ?)
            WHERE id = ?
            ''',(new_status, task_id, ))
        con.commit()
        results = cur.fetchall()
    return results

print(execute_querry())