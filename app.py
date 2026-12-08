import streamlit as st
from asystent import PROG, wczytaj_indeks, zapytaj

st.set_page_config(
    page_title="Asystent Łowiska Stawy Złoty Karp",
    page_icon="🎣",
    layout="centered",
)

st.title("🎣 Asystent Łowiska „Stawy Złoty Karp”")
st.caption("System RAG oparty na dokumentacji regulaminowej, cenniku i opisie stanowisk.")

with st.sidebar:
    st.header("⚙️ Ustawienia RAG")
    wariant = st.radio(
        "Strategia podziału dokumentów:",
        options=["Podział po nagłówkach (##)", "Stała długość (600 znaków)"],
        index=0,
    )
    plik_indeksu = "indeks.json" if "nagłówkach" in wariant else "indeks_stala_dlugosc.json"
    indeks_aktywny = wczytaj_indeks(plik_indeksu)

    st.info(
        f"**Aktywny indeks:** `{plik_indeksu}`\n\n"
        f"**Liczba fragmentów:** {indeks_aktywny['liczba_fragmentow']}\n\n"
        f"**Model embeddingów:** `{indeks_aktywny['embed_model']}`\n\n"
        f"**Próg odmowy (PROG):** `{PROG}`"
    )

    if st.button("🗑️ Wyczyść historię rozmowy", use_container_width=True):
        st.session_state.wiadomosci = []
        st.rerun()

if "wiadomosci" not in st.session_state:
    st.session_state.wiadomosci = []

for msg in st.session_state.wiadomosci:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg["role"] == "assistant" and "zrodla" in msg:
            with st.expander(f"📚 Źródła i trafność (score: {msg['score']:.3f})"):
                st.write("**Dopasowane fragmenty (Top-3):**", ", ".join(f"`{z}`" for z in msg["zrodla"]))

if pytanie := st.chat_input("Zadaj pytanie o regulamin, cennik, stanowiska lub sprzęt..."):
    st.session_state.wiadomosci.append({"role": "user", "content": pytanie})
    with st.chat_message("user"):
        st.markdown(pytanie)

    historia_api = [
        {"role": m["role"], "content": m["content"]}
        for m in st.session_state.wiadomosci[:-1]
    ]

    with st.chat_message("assistant"):
        with st.spinner("Przeszukuję dokumentację łowiska..."):
            wynik = zapytaj(pytanie, historia=historia_api, indeks=indeks_aktywny, k=3)
            odpowiedz = wynik["odpowiedz"]
            zrodla = wynik["zrodla"]
            score = wynik["score"]

        st.markdown(odpowiedz)
        with st.expander(f"📚 Źródła i trafność (score: {score:.3f})"):
            st.write("**Dopasowane fragmenty (Top-3):**", ", ".join(f"`{z}`" for z in zrodla))

    st.session_state.wiadomosci.append({
        "role": "assistant",
        "content": odpowiedz,
        "zrodla": zrodla,
        "score": score,
    })