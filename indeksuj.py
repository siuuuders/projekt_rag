import json
import os
import re
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

# Wczytanie konfiguracji z pliku .env
load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL"),
)
EMBED_MODEL = os.getenv("EMBED_MODEL", "@cf/baai/bge-m3")
KATALOG_DANYCH = Path("dane/przetworzone")


def podziel_po_naglowkach(tekst: str, nazwa_pliku: str) -> list[dict]:
    # Podział dokumentu po nagłówkach sekcji drugiego poziomu
    sekcje = re.split(r"(?=^## )", tekst, flags=re.MULTILINE)
    fragmenty = []
    licznik = 1

    for sekcja in sekcje:
        sekcja = sekcja.strip()
        if not sekcja:
            continue

        linie = [linia.strip() for linia in sekcja.splitlines() if linia.strip()]
        if len(linie) < 2:
            continue

        naglowek = linie[0].lstrip("#").strip()[:80]
        fragmenty.append({
            "id": f"{nazwa_pliku}#{licznik}",
            "plik": nazwa_pliku,
            "sekcja": naglowek,
            "tekst": sekcja,
        })
        licznik += 1

    return fragmenty


def podziel_stala_dlugosc(tekst: str, nazwa_pliku: str, rozmiar: int = 600, zakladka: int = 100) -> list[dict]:
    # Podział na fragmenty o stałej liczbie znaków z zakładką
    fragmenty = []
    start = 0
    licznik = 1
    krok = max(1, rozmiar - zakladka)

    while start < len(tekst):
        koniec = start + rozmiar
        kawalek = tekst[start:koniec].strip()
        if kawalek:
            fragmenty.append({
                "id": f"{nazwa_pliku}#{licznik}",
                "plik": nazwa_pliku,
                "sekcja": f"fragment {licznik} (znaki {start}-{min(koniec, len(tekst))})",
                "tekst": kawalek,
            })
            licznik += 1
        start += krok

    return fragmenty


def pobierz_embeddingi(teksty: list[str]) -> list[list[float]]:
    # Pobieranie embeddingów paczkami po 16 tekstów
    wektory = []
    paczka = 16
    for i in range(0, len(teksty), paczka):
        odp = client.embeddings.create(
            model=EMBED_MODEL,
            input=teksty[i : i + paczka],
        )
        wektory.extend([item.embedding for item in odp.data])
    return wektory


def buduj_indeks(strategia: str = "naglowki", plik_wyjsciowy: str = "indeks.json") -> None:
    pliki = sorted(KATALOG_DANYCH.glob("*.md"))
    if not pliki:
        raise FileNotFoundError(f"Brak plików .md w katalogu {KATALOG_DANYCH}")

    wszystkie_fragmenty = []
    for plik in pliki:
        tresc = plik.read_text(encoding="utf-8-sig")
        if strategia == "naglowki":
            fragmenty = podziel_po_naglowkach(tresc, plik.name)
        elif strategia == "stala_dlugosc":
            fragmenty = podziel_stala_dlugosc(tresc, plik.name)
        else:
            raise ValueError(f"Nieznana strategia podziału: {strategia}")
        wszystkie_fragmenty.extend(fragmenty)

    wektory = pobierz_embeddingi([f["tekst"] for f in wszystkie_fragmenty])
    for frag, wek in zip(wszystkie_fragmenty, wektory):
        frag["embedding"] = wek

    dane_indeksu = {
        "strategia": strategia,
        "embed_model": EMBED_MODEL,
        "liczba_fragmentow": len(wszystkie_fragmenty),
        "fragmenty": wszystkie_fragmenty,
    }

    sciezka_wyjscia = Path(plik_wyjsciowy)
    sciezka_wyjscia.parent.mkdir(parents=True, exist_ok=True)
    with sciezka_wyjscia.open("w", encoding="utf-8") as f:
        json.dump(dane_indeksu, f, ensure_ascii=False)


if __name__ == "__main__":
    buduj_indeks(strategia="naglowki", plik_wyjsciowy="indeks.json")
    buduj_indeks(strategia="stala_dlugosc", plik_wyjsciowy="indeks_stala_dlugosc.json")