import streamlit as st
from asystent import PROG, wczytaj_indeks, zapytaj

st.set_page_config(
    page_title="Stawy Złoty Karp • Łowisko Specjalne",
    page_icon="🎣",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Nowoczesny, jasny styl z prawdziwymi zdjęciami łowiska i klimatycznymi kartami
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    .stApp {
        background-color: #f6f7f4;
        color: #1e2923;
    }

    header[data-testid="stHeader"] {
        background-color: rgba(246, 247, 244, 0.85);
        backdrop-filter: blur(8px);
    }
    section[data-testid="stSidebar"] {
        background-color: #ffffff;
        border-right: 1px solid #e4e8e1;
    }

    .block-container {
        max-width: 1120px;
        padding-top: 1.8rem;
        padding-bottom: 3rem;
    }

    /* Hero Banner z prawdziwym zdjęciem stawu o świcie */
    .hero-card {
        background: linear-gradient(95deg, rgba(16, 43, 31, 0.92) 0%, rgba(27, 67, 50, 0.78) 55%, rgba(27, 67, 50, 0.35) 100%),
                    url('https://images.unsplash.com/photo-1506744038136-46273834b3fb?auto=format&fit=crop&w=1400&q=80');
        background-size: cover;
        background-position: center;
        border-radius: 22px;
        padding: 46px 48px;
        color: #ffffff;
        margin-bottom: 24px;
        box-shadow: 0 14px 34px rgba(18, 44, 33, 0.22);
    }
    .hero-header-row {
        display: flex;
        align-items: center;
        gap: 18px;
        margin-bottom: 12px;
    }
    .hero-pill {
        display: inline-block;
        background: rgba(234, 179, 8, 0.22);
        border: 1px solid rgba(234, 179, 8, 0.6);
        backdrop-filter: blur(6px);
        color: #fde047;
        padding: 5px 14px;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.5px;
        text-transform: uppercase;
        margin-bottom: 14px;
    }
    .hero-title {
        font-size: 2.5rem;
        font-weight: 700;
        color: #ffffff !important;
        margin: 0;
        line-height: 1.15;
        text-shadow: 0 2px 10px rgba(0,0,0,0.3);
    }
    .hero-subtitle {
        font-size: 1.05rem;
        color: #eef5f1;
        margin: 10px 0 0 0;
        max-width: 640px;
        line-height: 1.6;
        text-shadow: 0 1px 6px rgba(0,0,0,0.25);
    }

    /* Pasek kluczowych liczb (KPI) */
    .metric-card {
        background: #ffffff;
        border: 1px solid #e6eae3;
        border-radius: 16px;
        padding: 18px 20px;
        text-align: center;
        box-shadow: 0 2px 10px rgba(16, 24, 20, 0.03);
    }
    .metric-val {
        font-size: 1.55rem;
        font-weight: 700;
        color: #1b4332;
        margin-bottom: 2px;
    }
    .metric-lbl {
        font-size: 0.82rem;
        color: #64746b;
        font-weight: 500;
    }

    /* Zakładki nawigacji */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #ebeee8;
        padding: 6px;
        border-radius: 14px;
        border-bottom: none;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 10px;
        padding: 10px 18px;
        color: #4a5951 !important;
        font-weight: 600;
        font-size: 0.92rem;
        border: none !important;
        background-color: transparent;
    }
    .stTabs [aria-selected="true"] {
        background-color: #ffffff !important;
        color: #1b4332 !important;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
    }

    /* Karty ze zdjęciem u góry */
    .photo-card {
        background: #ffffff;
        border: 1px solid #e6eae3;
        border-radius: 18px;
        overflow: hidden;
        height: 100%;
        box-shadow: 0 4px 16px rgba(16, 24, 20, 0.05);
    }
    .photo-card img {
        width: 100%;
        height: 210px;
        object-fit: cover;
        display: block;
    }
    .photo-card-body {
        padding: 22px 24px;
    }
    .photo-card-body h3 {
        color: #1b4332 !important;
        font-size: 1.15rem;
        font-weight: 700;
        margin-top: 0;
        margin-bottom: 10px;
    }
    .photo-card-body p {
        color: #4b5952;
        font-size: 0.93rem;
        line-height: 1.6;
    }
    .photo-card-body ul {
        padding-left: 18px;
        margin-bottom: 0;
        color: #37443d;
        font-size: 0.92rem;
        line-height: 1.65;
    }

    /* Zwykłe białe karty (cennik / zasady) */
    .clean-card {
        background: #ffffff;
        border: 1px solid #e6eae3;
        border-radius: 18px;
        padding: 24px 26px;
        height: 100%;
        box-shadow: 0 4px 16px rgba(16, 24, 20, 0.04);
    }
    .clean-card h3 {
        color: #1b4332 !important;
        font-size: 1.15rem;
        font-weight: 700;
        margin-top: 0;
        margin-bottom: 10px;
    }
    .clean-card p {
        color: #4b5952;
        font-size: 0.94rem;
        line-height: 1.6;
    }
    .clean-card ul {
        padding-left: 18px;
        margin-bottom: 0;
        color: #37443d;
        font-size: 0.93rem;
        line-height: 1.65;
    }
    .price-tag {
        display: inline-block;
        background: #eef6f1;
        color: #1b4332;
        font-weight: 700;
        font-size: 0.82rem;
        padding: 4px 11px;
        border-radius: 8px;
        margin-bottom: 12px;
    }

    /* Czat asystenta */
    div[data-testid="stChatMessage"] {
        background-color: #ffffff;
        border: 1px solid #e4e8e1;
        border-radius: 16px;
        padding: 14px 18px;
        margin-bottom: 10px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.02);
        color: #1e2923;
    }
    div[data-testid="stChatInput"] textarea {
        background-color: #ffffff !important;
        color: #1e2923 !important;
        border: 1px solid #cfd6cc !important;
        border-radius: 12px !important;
    }

    div.stButton > button {
        background-color: #ffffff;
        color: #1b4332;
        border: 1px solid #cfd6cc;
        border-radius: 10px;
        font-weight: 600;
        padding: 6px 14px;
    }
    div.stButton > button:hover {
        background-color: #1b4332;
        color: #ffffff;
        border-color: #1b4332;
    }

    .footer-clean {
        text-align: center;
        color: #7b8a82;
        font-size: 0.84rem;
        margin-top: 44px;
        padding-top: 20px;
        border-top: 1px solid #e4e8e1;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- UKRYTY PANEL ADMINISTRATORA ZA HASŁEM ---
with st.sidebar:
    st.markdown("#### 🔐 Strefa Obsługi")
    haslo_admin = st.text_input("Hasło administratora", type="password", placeholder="Wpisz hasło...")
    poprawne_haslo = st.secrets.get("ADMIN_PASSWORD", "karp2026")
    tryb_admin = (haslo_admin == poprawne_haslo)

    if tryb_admin:
        st.success("Odblokowano ustawienia RAG")
        wariant = st.radio(
            "Strategia indeksowania:",
            options=["Podział po nagłówkach (##)", "Stała długość (600 znaków)"],
            index=0,
        )
        plik_indeksu = "indeks.json" if "nagłówkach" in wariant else "indeks_stala_dlugosc.json"
        pokaz_zrodla = st.checkbox("Pokaż źródła i trafność w czacie", value=True)
    else:
        plik_indeksu = "indeks.json"
        pokaz_zrodla = False

indeks_aktywny = wczytaj_indeks(plik_indeksu)

if tryb_admin:
    with st.sidebar:
        st.divider()
        st.caption(
            f"**Indeks:** `{plik_indeksu}`  \n"
            f"**Fragmenty:** `{indeks_aktywny['liczba_fragmentow']}`  \n"
            f"**Model:** `{indeks_aktywny['embed_model']}`  \n"
            f"**Próg odmowy:** `{PROG}`"
        )

# --- HERO BANNER ZE ZDJĘCIEM I AUTORSKIM HERBEM SVG ---
st.markdown(
    """
    <div class="hero-card">
        <div class="hero-pill">Łowisko Specjalne • Złów i Wypuść (No Kill)</div>
        <div class="hero-header-row">
            <svg width="54" height="54" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg">
                <circle cx="32" cy="32" r="30" fill="#EAB308" fill-opacity="0.2" stroke="#FDE047" stroke-width="2.5"/>
                <path d="M16 33C22 23 36 22 45 29C48 26 52 24 54 24C52 29 52 35 54 40C52 40 48 38 45 35C36 42 22 41 16 33Z" fill="#FACC15" stroke="#FEF08A" stroke-width="2" stroke-linejoin="round"/>
                <circle cx="23" cy="31" r="2" fill="#143326"/>
                <path d="M14 44C20 42 26 46 32 44C38 42 44 46 50 44" stroke="#93C5FD" stroke-width="2.2" stroke-linecap="round"/>
            </svg>
            <div class="hero-title">Stawy Złoty Karp</div>
        </div>
        <p class="hero-subtitle">
            Spokojna woda otoczona lasem, 18 komfortowych stanowisk karpiowych oraz rekordowe okazy karpia i amura.
            Zaplanuj swoją zasiadkę lub zapytaj naszego wirtualnego opiekuna o szczegóły.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Pasek metryk łowiska
m1, m2, m3, m4 = st.columns(4)
with m1:
    st.markdown('<div class="metric-card"><div class="metric-val">14 ha</div><div class="metric-lbl">Powierzchnia wody</div></div>', unsafe_allow_html=True)
with m2:
    st.markdown('<div class="metric-card"><div class="metric-val">28+ kg</div><div class="metric-lbl">Rekord karpia</div></div>', unsafe_allow_html=True)
with m3:
    st.markdown('<div class="metric-card"><div class="metric-val">18</div><div class="metric-lbl">Stanowisk z pomostem</div></div>', unsafe_allow_html=True)
with m4:
    st.markdown('<div class="metric-card"><div class="metric-val">No Kill</div><div class="metric-lbl">100% ochrony ryb</div></div>', unsafe_allow_html=True)

st.write("")

# --- ZAKŁADKI STRONY ---
tab1, tab2, tab3, tab4 = st.tabs([
    "🌿 O łowisku",
    "💳 Cennik i pakiety",
    "📋 Zasady i sprzęt",
    "💬 Asystent Łowiska",
])

with tab1:
    c_left, c_right = st.columns(2, gap="medium")
    with c_left:
        st.markdown(
            """
            <div class="photo-card">
                <img src="https://images.unsplash.com/photo-1544551763-46a013bb70d5?auto=format&fit=crop&w=900&q=80" alt="Karpie w czystej wodzie">
                <div class="photo-card-body">
                    <h3>🐟 Rybostan i charakterystyka zbiornika</h3>
                    <p>
                        Zbiornik o urozmaiconej linii brzegowej i dnie z licznymi blatami żwirowymi,
                        górkami podwodnymi oraz rynnami sięgającymi 4,5 metra głębokości.
                    </p>
                    <ul>
                        <li>Karpie pełnołuskie i lustrzenie (w tym liczne okazy 15–28 kg)</li>
                        <li>Silne amury białe, liny, karasie złociste oraz drapieżniki</li>
                        <li>Naturalne otoczenie z dala od ruchu ulicznego</li>
                    </ul>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c_right:
        st.markdown(
            """
            <div class="photo-card">
                <img src="https://images.unsplash.com/photo-1476514525535-07fb3b4ae5f1?auto=format&fit=crop&w=900&q=80" alt="Pomost wędkarski nad wodą">
                <div class="photo-card-body">
                    <h3>⛺ Komfortowe stanowiska i zaplecze</h3>
                    <p>
                        Stanowiska zostały rozmieszczone tak, aby zapewnić wędkarzom maksymalną prywatność
                        oraz pełną swobodę rzutową i wywózkową.
                    </p>
                    <ul>
                        <li>Szerokie, stabilne pomosty i miejsce na duże namioty karpiowe</li>
                        <li>Dostęp do sanitariatów (prysznic, WC) i punktów ładowania sprzętu</li>
                        <li>Możliwość wypożyczenia maty karpiowej i podbieraka na miejscu</li>
                    </ul>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

with tab2:
    p1, p2, p3 = st.columns(3, gap="medium")
    with p1:
        st.markdown(
            """
            <div class="clean-card">
                <span class="price-tag">Od świtu do zmierzchu</span>
                <h3>☀️ Zasiadka dzienna</h3>
                <p>Idealna na jednodniowy wypad ze spławikiem, feederem lub lekkim zestawem karpiowym.</p>
                <ul>
                    <li>Połów na 2 wędki w cenie biletu</li>
                    <li>Osoba towarzysząca bez dodatkowych opłat</li>
                    <li>Aktualne stawki sprawdzisz u Asystenta</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with p2:
        st.markdown(
            """
            <div class="clean-card">
                <span class="price-tag">Pełne 24 godziny</span>
                <h3>🌙 Zasiadka dobowa</h3>
                <p>Pełna doba nad wodą z możliwością rozbicia obozowiska i nocnego połowu.</p>
                <ul>
                    <li>Połów na 2 lub 3 wędki</li>
                    <li>Rezerwacja konkretnego numeru stanowiska</li>
                    <li>Dojazd autem na czas rozpakowania sprzętu</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with p3:
        st.markdown(
            """
            <div class="clean-card">
                <span class="price-tag">48h / 72h i dłużej</span>
                <h3>🏆 Pakiet weekendowy</h3>
                <p>Dłuższa zasiadka karpiowa z gwarancją wybranego sektora i korzystniejszą stawką dobową.</p>
                <ul>
                    <li>Priorytetowa rezerwacja topowych stanowisk</li>
                    <li>Zniżki przy pobytach kilkudniowych</li>
                    <li>Szczegóły rezerwacji podaje Asystent</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

with tab3:
    st.markdown(
        """
        <div class="clean-card">
            <h3>📋 Najważniejsze zasady obowiązujące na łowisku</h3>
            <ul>
                <li><strong>100% No Kill (Złów i Wypuść):</strong> każda złowiona ryba wraca w dobrej kondycji do wody niezwłocznie po odhaczeniu i pamiątkowym zdjęciu.</li>
                <li><strong>Obowiązkowe wyposażenie ochronne:</strong> duża mata karpiowa typu kołyska lub ponton, odkażacz do ran oraz podbierak o rozstawie ramion minimum 100 cm.</li>
                <li><strong>Bezpieczne zestawy:</strong> stosujemy wyłącznie zestawy pozwalające rybie uwolnić ciężarek w razie zerwania zestawu oraz haczyki bezzadziorowe lub z mikrozadziorem.</li>
                <li><strong>Kultura nad wodą:</strong> prosimy o zachowanie ciszy, porządku na stanowisku oraz zakaz kąpieli i palenia ognisk bezpośrednio na ziemi.</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

with tab4:
    st.markdown("#### 💬 Opiekun Łowiska — zadaj pytanie")
    st.caption("Zapytaj o dokładny cennik, godziny otwarcia, dozwolone zanęty, łódki zanętowe czy rezerwację stanowiska.")

    if "wiadomosci" not in st.session_state:
        st.session_state.wiadomosci = []

    if not st.session_state.wiadomosci:
        st.info("👋 Cześć! Jestem wirtualnym opiekunem Stawów Złoty Karp. Wpisz poniżej swoje pytanie, a sprawdzę wszystko w regulaminie i cenniku łowiska.")

    for msg in st.session_state.wiadomosci:
        awatar = "🧑" if msg["role"] == "user" else "🎣"
        with st.chat_message(msg["role"], avatar=awatar):
            st.markdown(msg["content"])
            if tryb_admin and pokaz_zrodla and msg["role"] == "assistant" and "zrodla" in msg:
                with st.expander(f"🔧 Diagnostyka RAG (trafność: {msg['score']:.3f})"):
                    st.write("**Dopasowane fragmenty:**", ", ".join(f"`{z}`" for z in msg["zrodla"]))

    if pytanie := st.chat_input("Napisz pytanie, np. ile kosztuje doba albo czy można używać łódki zanętowej..."):
        st.session_state.wiadomosci.append({"role": "user", "content": pytanie})
        with st.chat_message("user", avatar="🧑"):
            st.markdown(pytanie)

        historia_api = [
            {"role": m["role"], "content": m["content"]}
            for m in st.session_state.wiadomosci[:-1]
        ]

        with st.chat_message("assistant", avatar="🎣"):
            with st.spinner("Sprawdzam dokumentację łowiska..."):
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
        if st.button("Wyczyść rozmowę"):
            st.session_state.wiadomosci = []
            st.rerun()

st.markdown(
    """
    <div class="footer-clean">
        Stawy Złoty Karp • Łowisko Specjalne No Kill • Do zobaczenia nad wodą 🎣
    </div>
    """,
    unsafe_allow_html=True,
)