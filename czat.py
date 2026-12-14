import os
import streamlit as st
from asystent import zapytaj, wczytaj_indeks

for key in ("OPENAI_API_KEY", "OPENAI_BASE_URL", "CHAT_MODEL", "EMBED_MODEL"):
    if key in st.secrets and not os.getenv(key):
        os.environ[key] = st.secrets[key]

st.set_page_config(page_title="Stawy Złoty Karp — Asystent RAG", page_icon="🎣")
st.title("🎣 Asystent — Stawy Złoty Karp")

try:
    indeks = wczytaj_indeks("indeks.json")
except Exception as e:
    st.error(f"Błąd wczytywania indeksu (`indeks.json`): {type(e).__name__}: {e}")
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "historia_api" not in st.session_state:
    st.session_state.historia_api = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg["role"] == "assistant" and "meta" in msg:
            zrodla_str = ", ".join(msg["meta"]["zrodla"]) if msg["meta"]["zrodla"] else "brak"
            st.caption(f"Źródła: {zrodla_str} | Score: {msg['meta']['score']:.3f}")

if prompt := st.chat_input("Zadaj pytanie do dokumentacji łowiska..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            wynik = zapytaj(
                pytanie=prompt,
                historia=st.session_state.historia_api,
                indeks=indeks,
                k=3,
            )

            st.markdown(wynik["odpowiedz"])
            zrodla_str = ", ".join(wynik["zrodla"]) if wynik["zrodla"] else "brak"
            st.caption(f"Źródła: {zrodla_str} | Score: {wynik['score']:.3f}")

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": wynik["odpowiedz"],
                    "meta": {
                        "zrodla": wynik["zrodla"],
                        "score": wynik["score"],
                    },
                }
            )

            st.session_state.historia_api.append({"role": "user", "content": prompt})
            st.session_state.historia_api.append({"role": "assistant", "content": wynik["odpowiedz"]})
            st.session_state.historia_api = st.session_state.historia_api[-4:]

        except Exception as e:
            st.error(f"Błąd API ({type(e).__name__}): {e}")