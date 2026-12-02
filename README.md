# pandas

https://pandas.pydata.org/docs/

https://vik.wiki/Adatalap%C3%BA_megold%C3%A1sok


```python
import pandas as pd

autok = {
    "marka": ["BMW", "Opel", "Suzuki", "Fiat"],
    "modell": ["E46", "Astra", "Swift", "Multipla"],
    "evjarat": [2003, 2010, 2015, 2001],
    "ar": [1500000, 1800000, 2200000, 650000]
}



df = pd.DataFrame(autok)   # python excel szerü több dimenziós táblázatot listát állit elő

print("\n[egész tábla]")
print(df)
print("\n[CSAK A MÁRKA]")
print(df["marka"])
print("\n[MÁRKA & ÁR]")
print(df[["marka", "ar"]])  # több oszlo pesetén dupla szögletes zárójel

print("\n[MÁRKA & ÁR & ÉVJÁRAT]")
print(df[["marka", "ar", "evjarat"]])

print("\n[IF ÁR > 1500000]")
print(df[df["ar"] > 1500000])   #where/if szürés

print("\n[IF ÉVJÁRAT > 2010]")
print(df[df["evjarat"] > 2010])   #where/if szürés

print("\n[IF MÁRKA == 'BMW']")
print(df[df["marka"] == "BMW"])

print("\n[VAGY]")

print(df[(df["ar"] > 2000000) | (df["evjarat"] > 2000)]) #| jelenti a VAGY kapcsolatot.

print("\n[ÉS]")

print(df[(df["ar"] > 2000000) & (df["evjarat"] > 2010)])  # & jelenti az ÉS kapcsolatot.

#Minden feltételt külön zárójelbe teszünk.

print("\n[ORDER BY ár ASC -- ár szerint növekvő sorrend]")
print(df.sort_values("ar"))

print("\n[ORDER BY ár DESC -- ár szerint csökenő sorrend]")
print(df.sort_values("ar", ascending=False))


"""COUNT(*)	df["ar"].count()
AVG(price)	df["ar"].mean()
MAX(price)	df["ar"].max()
MIN(price)	df["ar"].min()
SUM(price)	df["ar"].sum()
"""
print("\n[COUNT(ar)]")
print(df["ar"].count())

print("\n[AVG(ar)]")
print(df["ar"].mean())


print("\n[MAX(ar)]")
print(df["ar"].max())

print("\n[MIN(ar)]")
print(df["ar"].min())

print("\n[SUM(ar)]")
print(df["ar"].sum())


```
