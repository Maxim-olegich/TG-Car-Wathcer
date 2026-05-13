import sqlite3
from pprint import pprint

MYAUTO_TABLE = "my_auto_car"

def init_db(connect):
    cursor = connect.cursor()
    create_table_if_needed(cursor)

    return cursor

def create_table_if_needed(cursor):
    result = cursor.execute("SELECT name FROM sqlite_master")
    if not result.fetchone():
        cursor.execute(f"""CREATE TABLE {MYAUTO_TABLE}(
                       id INTEGER PRIMARY KEY, 
                       title TEXT NOT NULL, 
                       year INTEGER, 
                       price INTEGER,
                       url TEXT,
                       created_at TEXT DEFAULT CURRENT_TIMESTAMP
                       )""")
    
def get_new_cars(cars):
    if not cars:
        return []
    
    with sqlite3.connect("db.sqlite") as connect:
        cursor = init_db(connect)

        ids = [car["id"] for car in cars]
        
        placeholders = ",".join("?" * len(ids))
        query = f"SELECT id FROM {MYAUTO_TABLE} WHERE id IN ({placeholders})"


        cursor.execute(query, ids)

        existing_ids = {row[0] for row in cursor.fetchall()}

    new_cars = [
        car for car in cars
        if car["id"] not in existing_ids
    ]

    print(f"And {len(new_cars)} of them are new")

    return new_cars



def save_new_cars(new_cars):
    with sqlite3.connect("db.sqlite") as connect:
        cursor = init_db(connect)

        query = f"""
        INSERT INTO {MYAUTO_TABLE} (id, title, year, price, url) 
        VALUES (?, ?, ?, ?, ?)
        """

        data = [(car["id"], car["title"], car["year"], car["price"], car["url"]) 
                for car in new_cars]

        cursor.executemany(query, data)

        connect.commit()
