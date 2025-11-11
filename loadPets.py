import sqlite3

create_tables_sql = """
CREATE TABLE IF NOT EXISTS person (
    id INTEGER PRIMARY KEY,
    first_name TEXT,
    last_name TEXT,
    age INTEGER
);

CREATE TABLE IF NOT EXISTS pet (
    id INTEGER PRIMARY KEY,
    name TEXT,
    breed TEXT,
    age INTEGER,
    dead INTEGER
);

CREATE TABLE IF NOT EXISTS person_pet (
    person_id INTEGER,
    pet_id INTEGER
);
"""

people_data = [
    (1, 'James', 'Smith', 41),
    (2, 'Diana', 'Greene', 23),
    (3, 'Sara', 'White', 27),
    (4, 'William', 'Gibson', 23)
]

pet_data = [
    (1, 'Rusty', 'Dalmation', 4, 1),
    (2, 'Bella', 'Alaskan Malamute', 3, 0),
    (3, 'Max', 'Cocker Spaniel', 1, 0),
    (4, 'Rocky', 'Beagle', 7, 0),
    (5, 'Rufus', 'Cocker Spaniel', 1, 0),
    (6, 'Spot', 'Bloodhound', 2, 1)
]

person_pet_data = [
    (1, 1),
    (1, 2),
    (2, 3),
    (2, 4),
    (3, 5),
    (4, 6)
]

try:
    with sqlite3.connect('pets.db') as con:
        cur = con.cursor()
        cur.executescript(create_tables_sql)
        cur.executemany("INSERT INTO person VALUES(?, ?, ?, ?)", people_data)
        cur.executemany("INSERT INTO pet VALUES(?, ?, ?, ?, ?)", pet_data)
        cur.executemany("INSERT INTO person_pet VALUES(?, ?)", person_pet_data)
        
    print("Database 'pets.db' created and populated successfully.")

except sqlite3.Error as e:
    print(f"An error occurred: {e}")