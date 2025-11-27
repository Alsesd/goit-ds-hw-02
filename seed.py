from random import randint
import faker
import sqlite3

STATUSES_LIST = ['New', 'In Progress', 'Completed']
TASKS = 50
USERS = 10

def seed_database(tasks, users, statuses_list):
    fake = faker.Faker()

    fake_users = []
    fake_tasks = []

    for _ in range(users):
        fullname = fake.name()
        email = fake.unique.email()
        fake_users.append((fullname, email))

    fake_statuses = [(status, ) for status in statuses_list]

    for _ in range(tasks):
        title = fake.sentence(nb_words=8)
        description = fake.text(max_nb_chars=200)
        status_id = randint(1, len(statuses_list))
        user_id = randint(1, users)
        fake_tasks.append((title, description, status_id, user_id))

    return fake_users, fake_tasks, fake_statuses

def send_to_db(fake_users, fake_tasks, fake_statuses):
    with sqlite3.connect('tables.db') as con:
        cur = con.cursor()
        cur.executemany(
            "INSERT INTO users (fullname, email) VALUES (?, ?);",
            fake_users
        )

        cur.executemany(
            "INSERT INTO status (name) VALUES (?);",
            fake_statuses
        )

        cur.executemany(
            "INSERT INTO tasks (title, description, status_id, user_id) VALUES (?, ?, ?, ?);",
            fake_tasks
        )

    con.commit()

if __name__ == "__main__":
    fake_users, fake_tasks, fake_statuses = seed_database(TASKS, USERS, STATUSES_LIST)
    send_to_db(fake_users, fake_tasks, fake_statuses)