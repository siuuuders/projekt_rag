import streamlit as st
from asystent import PROG, wczytaj_indeks, zapytaj

st.set_page_config(
    page_title="Stawy Złoty Karp — Łowisko Specjalne No Kill",
    page_icon="🎣",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Styl portalu wędkarskiego (ciemna zieleń szuwarów, woda, ciepłe złoto)
st.markdown(
    """
    <style>
    /* Główne tło i typografia */
    .stApp {
        background: linear-gradient(180deg, #0a1812 0%, #10241b 50%, #0b1913 100%);
        color: #e6ede8;
    }
    h1, h2, h3, h4 {
        color: #eab308 !important;
        font-family: 'Georgia', serif;
    }

    /* Ukrycie domyślnego paska Streamlit i dopieszczenie kontenera */
    header[data-testid="stHeader"] {
        background: rgba(10, 24, 18, 0.85);
    }
    section[data-testid="stSidebar"] {
        background-color: #08120e;
        border-right: 1px solid #244738;
    }

    /* Hero Banner */
    .hero-box {
        background: linear-gradient(135deg, rgba(16, 42, 31, 0.96) 0%, rgba(26, 61, 46, 0.92) 100%);
        border: 1px solid #eab30866;
        border-bottom: 4px solid #eab308;
        border-radius: 16px;
        padding: 32px 36px;
        margin-bottom: 24px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.45);
    }
    .hero-badge {
        display: inline-block;
        background-color: #eab30822;
        color: #eab308;
        border: 1px solid #eab30888;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.8rem;
        letter-spacing: 1px;
        text-transform: uppercase;
        margin-bottom: 10px;
    }
    .hero-box h1 {
        margin: 0 0 10px 0;
        font-size: 2.3rem;
    }
    .hero-box p {
        margin: 0;
        color: #cfe0d6;
        font-size: 1.05rem;
        max-width: 780px;
        line-height: 1.6;
    }

    /* Karty informacyjne na stronie */
    .info-card {
        background-color: #132b21;
        border: 1px solid #285240;
        border-radius: 12px;
        padding: 20px;
        height: 100%;
        box-shadow: 0 4px 14px rgba(0, 0, 0, 0.25);
    }
    .info-card h3 {
        margin-top: 0;
        font-size: 1.2rem;
    }
    .info-card p, .info-card li {
        color: #d4e3da;
        font-size: 0.95rem;
        line-height: 1.55;
    }

    /* Pasek statystyk łowiska */
    .stat-box {
        background-color: #0f231b;
        border: 1px solid #eab30844;
        border-radius: 10px;
        padding: 14px 16px;
        text-align: center;
    }
    .stat-num {
        font-size: 1.5rem;
        font-weight: bold;
        color: #eab308;
        font-family: 'Georgia', serif;
    }
    .stat-label {
        font-size: 0.82rem;
        color: #b7ccc0;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }

    /* Zakładki nawigacyjne */
    button[data-baseweb="tab"] {
        color: #cfe0d6 !important;
        font-weight: 600;
        font-size: 1rem;
    }
    button[data-baseweb="tab"][aria-selected="true"] {
        color: #eab308 !important;
        border-bottom-color: #eab308 !important;
    }

    /* Dymki czatu asystenta */
    div[data-testid="stChatMessage"] {
        background-color: #153025;
        border: 1px solid #2b5744;
        border-radius: 12px;
        padding: 12px 16px;
    }
    div[data-testid="stChatInput"] textarea {
        background-color: #11261d !important;
        color: #f0f5f1 !important;
        border: 1px solid #eab30888 !important;
    }

    /* Stopka */
    .footer-box {
        text-align: center;
        color: #8ba697;
        font-size: 0.85rem;
        margin-top: 40px;
        padding-top: 18px;
        border-top: 1px solid #224234;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- PANEL ADMINISTRATORA (SCHOWANY W SIDEBARZE ZA HASŁEM) ---
with st.sidebar:
    st.markdown("### 🔐 Panel Administratora")
    haslo_admin = st.text_input("Hasło techniczne", type="password", placeholder="Tylko dla obsługi...")
    poprawne_haslo = st.secrets.get("ADMIN_PASSWORD", "karp2026")
    tryb_admin = (haslo_admin == poprawne_haslo)

    if tryb_admin:
        st.success("Tryb diagnostyczny RAG aktywny")
        wariant = st.radio(
            "Strategia indeksowania:",
            options=["Podział po nagłówkach (##)", "Stała długość (600 znaków)"],
            index=0,
        )
        plik_indeksu = "indeks.json" if "nagłówkach" in wariant else "indeks_stala_dlugosc.json"
        pokaz_zrodla = st.checkbox("Pokazuj score i źródła RAG w czacie", value=True)
    else:
        plik_indeksu = "indeks.json"
        pokaz_zrodla = False

indeks_aktywny = wczytaj_indeks(plik_indeksu)

if tryb_admin:
    with st.sidebar:
        st.markdown("---")
        st.markdown(
            f"""
            **Parametry silnika RAG:**
            * Indeks: `{plik_indeksu}`
            * Fragmenty: `{indeks_aktywny['liczba_fragmentow']}`
            * Model embed: `{indeks_aktywny['embed_model']}`
            * Próg odmowy: `{PROG}`
            """
        )

# --- HERO BANNER STRONY ---
st.markdown(
    """
    <div class="hero-box">
        <div class="hero-badge">Łowisko Specjalne • Złów i Wypuść (No Kill)</div>
        <h1>🎣 Stawy Złoty Karp</h1>
        <p>
            Malowniczy kompleks wodny otoczony starym lasem i pasem szuwarów.
            Czekają na Ciebie przygotowane stanowiska karpiowe, rekordowe okazy karpia i amura
            oraz cisza z dala od miejskiego zgiełku.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Pasek kluczowych informacji o łowisku
c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown('<div class="stat-box"><div class="stat-num">14 ha</div><div class="stat-label">Lustra wody</div></div>', unsafe_allow_html=True)
with c2:
    st.markdown('<div class="stat-box"><div class="stat-num">28+ kg</div><div class="stat-label">Rekord łowiska</div></div>', unsafe_allow_html=True)
with c3:
    st.markdown('<div class="stat-box"><div class="stat-num">18</div><div class="stat-label">Stanowisk karpiowych</div></div>', unsafe_allow_html=True)
with c4:
    st.markdown('<div class="stat-box"><div class="stat-num">No Kill</div><div class="stat-label">Zasada 100%</div></div>', unsafe_allow_html=True)

st.write("")

# --- GŁÓWNA NAWIGACJA PORTALU ---
tab_o_lowisku, tab_cennik, tab_regulamin, tab_asystent = st.tabs([
    "🌿 O łowisku i stanowiskach",
    "💰 Cennik i rezerwacje",
    "📜 Regulamin w skrócie",
    "💬 Zapytaj Asystenta Łowiska",
])

with tab_o_lowisku:
    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown(
            """
            <div class="info-card">
                <h3>🐟 Rybostan i charakter wody</h3>
                <p>
                    Główny zbiornik o zróżnicowanym dnie (blaty żwirowe, wypłycenia oraz głębsze rynny do 4,5 m)
                    zamieszkują silne karpie pełnołuskie i lustrzenie, dorodne amury, liny, karasie oraz drapieżniki.
                </p>
                <ul>
                    <li>Regularne zarybienia selektem karpiowym</li>
                    <li>Czysta, natleniona woda zasilana naturalnymi ciekami</li>
                    <li>Bogata linia brzegowa z trzcinowiskami i zatokami</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with col_b:
        st.markdown(
            """
            <div class="info-card">
                <h3>⛺ Infrastruktura i stanowiska</h3>
                <p>
                    Każde z 18 wydzielonych stanowisk gwarantuje pełną swobodę rzutową i prywatność.
                    Do większości stanowisk możliwy jest dojazd autem na czas rozpakowania sprzętu.
                </p>
                <ul>
                    <li>Utwardzone pomosty i miejsca pod namioty karpiowe</li>
                    <li>Węzeł sanitarny (prysznice, toalety) oraz dostęp do prądu</li>
                    <li>Możliwość wypożyczenia mat karpiowych i podbieraków na miejscu</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

with tab_cennik:
    col_p1, col_p2, col_p3 = st.columns(3)
    with col_p1:
        st.markdown(
            """
            <div class="info-card">
                <h3>☀️ Zasiadka dzienna</h3>
                <p><strong>Od świtu do zmierzchu</strong></p>
                <ul>
                    <li>Połów na 2 wędki: wg aktualnej taryfy</li>
                    <li>Osoba towarzysząca: bezpłatnie</li>
                    <li>Idealna opcja na szybki wypad ze spławikiem lub metodą</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with col_p2:
        st.markdown(
            """
            <div class="info-card">
                <h3>🌙 Zasiadka dobowa (24h)</h3>
                <p><strong>Pełna doba z noclegiem</strong></p>
                <ul>
                    <li>Połów na 2 lub 3 wędki</li>
                    <li>Możliwość rozbicia namiotu karpiowego</li>
                    <li>Rezerwacja konkretnego numeru stanowiska</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with col_p3:
        st.markdown(
            """
            <div class="info-card">
                <h3>🏆 Pakiet weekendowy</h3>
                <p><strong>48h / 72h dla karpiarzy</strong></p>
                <ul>
                    <li>Gwarancja wybranego stanowiska</li>
                    <li>Zniżka przy rezerwacjach wielodobowych</li>
                    <li>Szczegóły stawek sprawdzisz u naszego Asystenta</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

with tab_regulamin:
    st.markdown(
        """
        <div class="info-card">
            <h3>📌 Najważniejsze zasady obowiązujące na terenie stawów</h3>
            <ul>
                <li><strong>Zasada No Kill (Złów i Wypuść):</strong> wszystkie złowione ryby po delikatnym odhaczeniu i ewentualnym zdjęciu wracają natychmiast do wody.</li>
                <li><strong>Ochrona ryb:</strong> obowiązkowa duża mata karpiowa typu kołyska/ponton, środek do dezynfekcji ran oraz podbierak o rozstawie ramion min. 100 cm.</li>
                <li><strong>Zestawy końcowe:</strong> dozwolone wyłącznie zestawy bezpieczne (umożliwiające uwolnienie się ryby w razie zerwania żyłki) oraz haczyki bezzadziorowe lub z mikrozadziorem.</li>
                <li><strong>Cisza i porządek:</strong> na łowisku obowiązuje zakaz głośnego zachowania, zaśmiecania stanowisk oraz kąpieli w zbiorniku.</li>
            </ul>
            <p><em>Masz wątpliwości dotyczące konkretnego przepisu, zanęt lub sprzętu? Przejdź do zakładki <strong>💬 Zapytaj Asystenta Łowiska</strong>.</em></p>
        </div>
        """,
        unsafe_allow_html=True,
    )

with tab_asystent:
    st.markdown("#### 💬 Wirtualny Opiekun Łowiska")
    st.caption("Zadaj pytanie o szczegółowy cennik, regulamin, dozwolone zestawy, godziny otwarcia lub dojazd — odpowiadam wyłącznie na podstawie oficjalnej dokumentacji łowiska.")

    if "wiadomosci" not in st.session_state:
        st.session_state.wiadomosci = []

    for msg in st.session_state.wiadomosci:
        awatar = "🎣" if msg["role"] == "user" else "🐟"
        with st.chat_message(msg["role"], avatar=awatar):
            st.markdown(msg["content"])
            if tryb_admin and pokaz_zrodla and msg["role"] == "assistant" and "zrodla" in msg:
                with st.expander(f"🔧 Diagnostyka RAG (trafność: {msg['score']:.3f})"):
                    st.write("**Dopasowane fragmenty:**", ", ".join(f"`{z}`" for z in msg["zrodla"]))

    if pytanie := st.chat_input("Napisz pytanie do opiekuna łowiska..."):
        st.session_state.wiadomosci.append({"role": "user", "content": pytanie})
        with st.chat_message("user", avatar="🎣"):
            st.markdown(pytanie)

        historia_api = [
            {"role": m["role"], "content": m["content"]}
            for m in st.session_state.wiadomosci[:-1]
        ]

        with st.chat_message("assistant", avatar="🐟"):
            with st.spinner("Sprawdzam w regulaminie i cenniku łowiska..."):
                wynik = zapytaj(pytanie, historia=historia_api, indeks=indeks_aktywny, k=3)
                odpowiedz = wynik["odpowiedz"]
                zrodla = wynik["zrodla"]
                score = wynik["score"]

            st.markdown(odpowiedz)
            if tryb_admin and pokaz_zrodla:
                with st.expander(f"🔧 Diagnostyka RAG (trafność: {score:.3f})"):
                    st.write("**Dopasowane fragmenty:**", ", ".join(f"`{z}`" for z in zrodla))

        st.session_state.wiadomosci.append({
            "role": "assistant",
            "content": odpowiedz,
            "zrodla": zrodla,
            "score": score,
        })

    if st.session_state.wiadomosci:
        if st.button("🧹 Wyczyść historię rozmowy"):
            st.session_state.wiadomosci = []
            st.rerun()

# Stopka strony
st.markdown(
    """
    <div class="footer-box">
        © 2026 Łowisko Specjalne „Stawy Złoty Karp” • Wszelkie prawa zastrzeżone • Połamania kija! 🎣
    </div>
    """,
    unsafe_allow_html=True,
)