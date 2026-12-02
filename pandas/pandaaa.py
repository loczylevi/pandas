import sqlite3
import pandas as pd

adatb = sqlite3.connect("cars.db")

#df = pd.DataFrame()

df = pd.read_sql_query(
    "SELECT * FROM cars",
    adatb
)

adatb.close()

print("\n1. feladat: Töltsd be az összes autót a cars táblából egy DataFrame-be.")
print(df)

print("\n2. feladat: Jelenítsd meg kizárólag a márkát és a modellt.")
print(df[["brand", "model"]])

print("\n3. feladat: Kérdezd le azokat az autókat, amelyek ára meghaladja a 2 000 000 Ft-ot.")
print(df[df["price"] > 2000000])

print("\n4. feladat: Rendezd az autókat évjárat szerint csökkenő sorrendbe.")
print(df.sort_values("year", ascending=False))

print("\n5. feladat: Számítsd ki az autók átlagárát.")
print(df["price"].mean())

print("\n6. feladat: Keresd meg a legolcsóbb és a legdrágább autót.")
print(f"legkisebb: {df['price'].min()}")
print(f"legbagyobb: {df['price'].max()}")

print("\n7. feladat: Számold meg, hogy márkánként hány autó szerepel az adatbázisban.")
print(df.groupby(["brand"])["model"].count())


print("\n8. feladat: Számítsd ki az autók átlagárát márkánként")
print(df.groupby(["brand"])["price"].mean())