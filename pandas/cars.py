import sqlite3

conn = sqlite3.connect("cars.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS cars (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    brand TEXT NOT NULL,
    model TEXT NOT NULL,
    owner TEXT NOT NULL,
    year INTEGER NOT NULL,
    price INTEGER NOT NULL
)
""")

cars = [
    ("BMW", "E46", "Zokni Zoltán", 2003, 1500000),
    ("Opel", "Astra", "Krumpli Kázmér", 2010, 1800000),
    ("Suzuki", "Swift", "Pacal Pál", 2015, 2200000),
    ("Fiat", "Multipla", "Virsli Vilmos", 2001, 650000),
    ("Trabant", "601", "Büdös Bence", 1988, 450000),
    ("Audi", "A4", "Puding Piroska", 2012, 3200000),
    ("Volkswagen", "Golf", "Kolbász Károly", 2008, 1700000),
    ("Mercedes", "C200", "Répa Rezső", 2018, 5500000),
    ("Toyota", "Corolla", "Uborka Ubul", 2020, 6200000),
    ("Lada", "2107", "Palacsinta Panka", 1991, 800000)
]

cursor.executemany("""
INSERT INTO cars (brand, model, owner, year, price)
VALUES (?, ?, ?, ?, ?)
""", cars)

conn.commit()
conn.close()

print("Az adatbázis sikeresen létrejött!")