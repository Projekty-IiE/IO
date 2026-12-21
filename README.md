# IO – Inteligencja Obliczeniowa

Projekt: TSP (cz. 1) i PFSP (cz. 2) – heurystyki i metaheurystyki.

## Struktura

```
data/        instancje od prowadzącego (Dane_TSP_29/48/76/127.xlsx)
excel/       modele Solvera i zestawienie wyników (Najlepsze wyniki.xlsx)
tsp_utils.py wspólne funkcje: load_data, tour_length, ruchy swap/insert/invert
Lab1.ipynb   Lab 1 – najbliższy sąsiad
Lab2.ipynb   Lab 2 – sąsiedztwa, wspinaczka, IHC (potem SA, TS)
```

Trasa w kodzie to permutacja miast 0..n-1 bez powtórzonego startu;
`tour_length` sam dolicza powrót. W Excelu miasta numerujemy od 1.

## Uruchomienie

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```
