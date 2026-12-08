import json
import os
import re
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL"),
)
EMBED_MODEL = os.getenv("EMBED_MODEL", "@cf/baai/bge-m3")

KATALOG_DANYCH = Path("dane/przetworzone")


def podziel_po_naglowkach(tekst: str, nazwa_pliku: str) -> list[dict]:
    """Strategia 1 (R2): Podział dokumentu Markdown po nagłówkach sekcji '## '."""
    sekcje = re.split(r"(?=^## )", tekst, flags=re.MULTILINE)
    fragmenty = []
    licznik = 1
    for sekcja in sekcje:
        sekcja = sekcja.strip()
        if not sekcja:
            continue
        pierwsza_linia = sekcja.splitlines()[0].lstrip("#").strip()
        fragmenty.append({
            "id": f"{nazwa_pliku}#{licznik}",
            "plik": nazwa_pliku,
            "sekcja": pierwsza_linia[:80],
            "tekst": sekcja,
        })
        licznik += 1
    return fragmenty


def podziel_stala_dlugosc(tekst: str, nazwa_pliku: str, rozmiar: int = 600, zakladka: int = 100) -> list[dict]:
    """Strategia 2 (R2): Podział na fragmenty o stałej długości znaków z zakładką."""
    fragmenty = []
    start = 0
    licznik = 1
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
        start += rozmiar - zakladka
    return fragmenty


def pobierz_embeddingi(teksty: list[str]) -> list[list[float]]:
    """Pobiera wektory embeddingów z API paczkami po 16 fragmentów."""
    wszystkie_wektory = []
    paczka = 16
    for i in range(0, len(teksty), paczka):
        fragmenty_paczki = teksty[i : i + paczka]
        odp = client.embeddings.create(
            model=EMBED_MODEL,
            input=fragmenty_paczki,
        )
        wszystkie_wektory.extend([item.embedding for item in odp.data])
    return wszystkie_wektory


def buduj_indeks(strategia: str = "naglowki", plik_wyjsciowy: str = "indeks.json"):
    pliki = sorted(KATALOG_DANYCH.glob("*.md"))
    if not pliki:
        raise FileNotFoundError(f"Brak plików .md w katalogu {KATALOG_DANYCH}")

    wszystkie_fragmenty = []
    for plik in pliki:
        tresc = plik.read_text(encoding="utf-8")
        if strategia == "naglowki":
            fragmenty = podziel_po_naglowkach(tresc, plik.name)
        elif strategia == "stala_dlugosc":
            fragmenty = podziel_stala_dlugosc(tresc, plik.name)
        else:
            raise ValueError(f"Nieznana strategia podziału: {strategia}")
        wszystkie_fragmenty.extend(fragmenty)

    print(f"[{strategia}] Wygenerowano {len(wszystkie_fragmenty)} fragmentów z {len(pliki)} plików. Pobieranie embeddingów ({EMBED_MODEL})...")

    teksty = [f["tekst"] for f in wszystkie_fragmenty]
    wektory = pobierz_embeddingi(teksty)

    for frag, wek in zip(wszystkie_fragmenty, wektory):
        frag["embedding"] = wek

    dane_indeksu = {
        "strategia": strategia,
        "embed_model": EMBED_MODEL,
        "liczba_fragmentow": len(wszystkie_fragmenty),
        "fragmenty": wszystkie_fragmenty,
    }

    with open(plik_wyjsciowy, "w", encoding="utf-8") as f:
        json.dump(dane_indeksu, f, ensure_ascii=False)

    print(f"[{strategia}] Zapisano indeks do pliku: {plik_wyjsciowy}")


if __name__ == "__main__":
    buduj_indeks(strategia="naglowki", plik_wyjsciowy="indeks.json")
    buduj_indeks(strategia="stala_dlugosc", plik_wyjsciowy="indeks_stala_dlugosc.json")