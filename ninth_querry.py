import sqlite3

updated_name = 'John Doe'
user_id = 3

def execute_querry(updated_name, user_id):
    with sqlite3.connect('tables.db') as con:
        cur = con.cursor()
        cur.execute('''
                    UPDATE users
                    SET fullname = ?
                    WHERE id = ?
                    ''',(updated_name, user_id, ))
        con.commit()
        results = cur.fetchall()
    return results

print(execute_querry(updated_name, user_id))