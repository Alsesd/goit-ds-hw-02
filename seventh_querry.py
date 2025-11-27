import sqlite3

id = 51

def execute_querry():
    with sqlite3.connect('tables.db') as con:
        cur = con.cursor()
        cur.execute('''
                    DELETE FROM tasks
                    WHERE tasks.id = ?
                    ''',(id, ))
        con.commit()
        results = cur.fetchall()
    return results
print(execute_querry())