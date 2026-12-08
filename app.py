import streamlit as st
from asystent import PROG, wczytaj_indeks, zapytaj

st.set_page_config(
    page_title="Stawy Złoty Karp — Asystent Wędkarza",
    page_icon="🎣",
    layout="centered",
)

# Styl około-wędkarski (głęboki szuwar, woda, ciepłe złoto)
st.markdown(
    """
    <style>
    /* Tło główne - spokojny odcień głębokiej wody / leśnego stawu */
    .stApp {
        background: linear-gradient(180deg, #0d1f18 0%, #132a21 45%, #0e1d18 100%);
        color: #e8efe9;
    }

    /* Panel boczny (sidebar) */
    section[data-testid="stSidebar"] {
        background-color: #091510;
        border-right: 1px solid #26493a;
    }

    /* Nagłówki w kolorze złotego karpia */
    h1, h2, h3 {
        color: #eab308 !important;
        font-family: 'Georgia', serif;
    }

    /* Karta powitalna / baner łowiska */
    .carp-banner {
        background: linear-gradient(135deg, #173529 0%, #1e4636 100%);
        border: 1px solid #eab30866;
        border-left: 5px solid #eab308;
        border-radius: 12px;
        padding: 18px 22px;
        margin-bottom: 18px;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.35);
    }
    .carp-banner h2 {
        margin: 0 0 6px 0;
        font-size: 1.55rem;
    }
    .carp-banner p {
        margin: 0;
        color: #cfe0d6;
        font-size: 0.95rem;
    }

    /* Dymki wiadomości */
    div[data-testid="stChatMessage"] {
        background-color: #163026;
        border: 1px solid #2b5443;
        border-radius: 12px;
        padding: 12px 16px;
        margin-bottom: 10px;
    }

    /* Przyciski szybkich pytań */
    div.stButton > button {
        background-color: #19382c;
        color: #f3e8c8;
        border: 1px solid #eab30888;
        border-radius: 8px;
        transition: all 0.2s ease;
    }
    div.stButton > button:hover {
        background-color: #eab308;
        color: #0d1f18;
        border-color: #eab308;
        font-weight: 600;
    }

    /* Pole wpisywania na dole */
    div[data-testid="stChatInput"] textarea {
        background-color: #132920 !important;
        color: #f0f5f1 !important;
        border: 1px solid #eab30888 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Baner główny łowiska
st.markdown(
    """
    <div class="carp-banner">
        <h2>🎣 Łowisko „Stawy Złoty Karp” — Asystent Wędkarza</h2>
        <p>Zapytaj o regulamin łowiska, cennik licencji, zasady połowu No Kill, dozwolone zestawy lub rezerwację stanowisk.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Panel boczny
with st.sidebar:
    st.markdown("### 🐟 Stanowisko Kontrolne")
    wariant = st.radio(
        "Strategia podziału dokumentacji:",
        options=["Podział po nagłówkach (##)", "Stała długość (600 znaków)"],
        index=0,
    )
    plik_indeksu = "indeks.json" if "nagłówkach" in wariant else "indeks_stala_dlugosc.json"
    indeks_aktywny = wczytaj_indeks(plik_indeksu)

    st.markdown("---")
    st.markdown(
        f"""
        **📂 Baza wiedzy łowiska:**
        * **Indeks:** `{plik_indeksu}`
        * **Fragmenty:** `{indeks_aktywny['liczba_fragmentow']}`
        * **Embeddingi:** `{indeks_aktywny['embed_model']}`
        * **Próg pewności:** `{PROG}`
        """
    )
    st.markdown("---")
    st.caption("💧 *Złota zasada: Złów, zrób zdjęcie z szacunkiem i wypuść z powrotem do wody.*")

    if st.button("🧹 Wyczyść dziennik rozmowy", use_container_width=True):
        st.session_state.wiadomosci = []
        st.rerun()

if "wiadomosci" not in st.session_state:
    st.session_state.wiadomosci = []

# Szybkie pytania na start (widoczne gdy czat jest pusty)
wybrane_pytanie = None
if not st.session_state.wiadomosci:
    st.markdown("**💡 Przykładowe pytania na start (kliknij, aby zapytać):**")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("💰 Ile kosztuje doba wędkowania?", use_container_width=True):
            wybrane_pytanie = "Ile kosztuje doba wędkowania i wynajem stanowiska?"
        if st.button("🪝 Jakie haczyki i maty są wymagane?", use_container_width=True):
            wybrane_pytanie = "Jakie haczyki i wyposażenie ochronne dla ryb są obowiązkowe?"
    with col2:
        if st.button("🔥 Czy można rozpalić ognisko lub grilla?", use_container_width=True):
            wybrane_pytanie = "Czy na łowisku można rozpalić ognisko lub używać grilla?"
        if st.button("🚤 Czy dozwolone są łódki zanętowe?", use_container_width=True):
            wybrane_pytanie = "Czy na łowisku dozwolone jest używanie łódek zanętowych i pontonów?"

# Wyświetlanie historii rozmowy
for msg in st.session_state.wiadomosci:
    awatar = "🎣" if msg["role"] == "user" else "🐟"
    with st.chat_message(msg["role"], avatar=awatar):
        st.markdown(msg["content"])
        if msg["role"] == "assistant" and "zrodla" in msg:
            with st.expander(f"📜 Dokumenty źródłowe (trafność: {msg['score']:.3f})"):
                st.write("**Dopasowane sekcje (Top-3):**", ", ".join(f"`{z}`" for z in msg["zrodla"]))

# Obsługa pytania (z pola tekstowego lub z przycisku)
pytanie = st.chat_input("Zadaj pytanie o regulamin, cennik, ryby lub stanowiska...") or wybrane_pytanie

if pytanie:
    st.session_state.wiadomosci.append({"role": "user", "content": pytanie})
    with st.chat_message("user", avatar="🎣"):
        st.markdown(pytanie)

    historia_api = [
        {"role": m["role"], "content": m["content"]}
        for m in st.session_state.wiadomosci[:-1]
    ]

    with st.chat_message("assistant", avatar="🐟"):
        with st.spinner("Przeglądam regulamin i mapę łowiska..."):
            wynik = zapytaj(pytanie, historia=historia_api, indeks=indeks_aktywny, k=3)
            odpowiedz = wynik["odpowiedz"]
            zrodla = wynik["zrodla"]
            score = wynik["score"]

        st.markdown(odpowiedz)
        with st.expander(f"📜 Dokumenty źródłowe (trafność: {score:.3f})"):
            st.write("**Dopasowane sekcje (Top-3):**", ", ".join(f"`{z}`" for z in zrodla))

    st.session_state.wiadomosci.append({
        "role": "assistant",
        "content": odpowiedz,
        "zrodla": zrodla,
        "score": score,
    })
    if wybrane_pytanie:
        st.rerun()