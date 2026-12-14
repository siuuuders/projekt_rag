import streamlit as st
from asystent import PROG, wczytaj_indeks, zapytaj

# Konfiguracja strony Streamlit
st.set_page_config(
    page_title="Stawy Złoty Karp • Łowisko Specjalne",
    page_icon="🎣",
    layout="wide",
    initial_sidebar_state="collapsed",
)


@st.cache_resource
def pobierz_indeks_cached(sciezka: str) -> dict:
    # Buforowanie wczytanego indeksu w pamięci aplikacji
    return wczytaj_indeks(sciezka)


def html_block(raw_html: str) -> None:
    # Usunięcie wcięć, aby uniknąć traktowania HTML jako bloku kodu
    cleaned = "\n".join(line.lstrip() for line in raw_html.splitlines() if line.strip())
    st.markdown(cleaned, unsafe_allow_html=True)


html_block(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    .stApp {
        background-color: #f6f7f4 !important;
        color: #1e2923 !important;
    }

    header[data-testid="stHeader"] {
        background-color: rgba(246, 247, 244, 0.85) !important;
        backdrop-filter: blur(8px);
    }
    section[data-testid="stSidebar"] {
        background-color: #ffffff !important;
        border-right: 1px solid #e4e8e1;
        color: #1e2923 !important;
    }
    section[data-testid="stSidebar"] * {
        color: #1e2923;
    }

    .block-container {
        max-width: 1120px;
        padding-top: 1.8rem;
        padding-bottom: 3rem;
    }

    .grid-4 {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 16px;
        margin-bottom: 22px;
    }
    .grid-2 {
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 20px;
        align-items: stretch;
    }
    .grid-3 {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 20px;
        align-items: stretch;
    }
    @media (max-width: 820px) {
        .grid-4, .grid-2, .grid-3 {
            grid-template-columns: 1fr;
        }
    }

    .hero-card {
        background: linear-gradient(115deg, #133124 0%, #1d4d38 55%, #2d6a4f 100%);
        border-radius: 22px;
        padding: 42px 46px;
        color: #ffffff;
        margin-bottom: 20px;
        box-shadow: 0 14px 32px rgba(18, 44, 33, 0.18);
        position: relative;
        overflow: hidden;
    }
    .hero-bg-svg {
        position: absolute;
        right: 0;
        bottom: 0;
        width: 440px;
        height: 100%;
        opacity: 0.22;
        pointer-events: none;
    }
    .hero-header-row {
        display: flex;
        align-items: center;
        gap: 16px;
        margin-bottom: 12px;
    }
    .hero-pill {
        display: inline-block;
        background: rgba(234, 179, 8, 0.2);
        border: 1px solid rgba(234, 179, 8, 0.55);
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
        font-size: 2.4rem;
        font-weight: 700;
        color: #ffffff !important;
        margin: 0;
        line-height: 1.15;
    }
    .hero-subtitle {
        font-size: 1.03rem;
        color: #e4f0e9;
        margin: 8px 0 0 0;
        max-width: 650px;
        line-height: 1.6;
    }

    .metric-card {
        background: #ffffff;
        border: 1px solid #e6eae3;
        border-radius: 16px;
        padding: 18px 16px;
        text-align: center;
        box-shadow: 0 2px 10px rgba(16, 24, 20, 0.03);
        display: flex;
        flex-direction: column;
        justify-content: center;
    }
    .metric-val {
        font-size: 1.5rem;
        font-weight: 700;
        color: #1b4332;
        margin-bottom: 3px;
    }
    .metric-lbl {
        font-size: 0.82rem;
        color: #64746b;
        font-weight: 500;
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #ebeee8;
        padding: 6px;
        border-radius: 14px;
        border-bottom: none;
        margin-bottom: 10px;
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

    .photo-card {
        background: #ffffff;
        border: 1px solid #e6eae3;
        border-radius: 18px;
        overflow: hidden;
        display: flex;
        flex-direction: column;
        height: 100%;
        box-shadow: 0 4px 16px rgba(16, 24, 20, 0.04);
    }
    .card-art {
        width: 100%;
        height: 185px;
        display: block;
        flex-shrink: 0;
    }
    .photo-card-body {
        padding: 24px 26px;
        flex: 1;
        display: flex;
        flex-direction: column;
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
        margin-top: 0;
        margin-bottom: 12px;
    }
    .photo-card-body ul {
        padding-left: 18px;
        margin-top: 0;
        margin-bottom: 0;
        color: #37443d;
        font-size: 0.92rem;
        line-height: 1.65;
    }

    .clean-card {
        background: #ffffff;
        border: 1px solid #e6eae3;
        border-radius: 18px;
        padding: 26px 26px;
        display: flex;
        flex-direction: column;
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
        font-size: 0.93rem;
        line-height: 1.6;
        margin-top: 0;
        margin-bottom: 12px;
    }
    .clean-card ul {
        padding-left: 18px;
        margin-top: 0;
        margin-bottom: 0;
        color: #37443d;
        font-size: 0.92rem;
        line-height: 1.65;
    }
    .price-tag {
        display: inline-block;
        align-self: flex-start;
        background: #eef6f1;
        color: #1b4332;
        font-weight: 700;
        font-size: 0.8rem;
        padding: 4px 11px;
        border-radius: 8px;
        margin-bottom: 14px;
    }

    .chat-welcome-box {
        background-color: #eef6f1;
        border: 1px solid #cbe0d4;
        border-left: 4px solid #2d6a4f;
        color: #183629;
        border-radius: 14px;
        padding: 16px 20px;
        font-size: 0.95rem;
        line-height: 1.55;
        margin-bottom: 16px;
    }
    div[data-testid="stChatMessage"] {
        background-color: #ffffff !important;
        border: 1px solid #dce2d8 !important;
        border-radius: 16px;
        padding: 14px 18px;
        margin-bottom: 10px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.03);
    }
    div[data-testid="stChatMessage"] p,
    div[data-testid="stChatMessage"] li,
    div[data-testid="stChatMessage"] span,
    div[data-testid="stChatMessage"] div {
        color: #1e2923 !important;
    }
    div[data-testid="stChatInput"] > div {
        background-color: #ffffff !important;
        border: 1.5px solid #2d6a4f !important;
        border-radius: 14px !important;
    }
    div[data-testid="stChatInput"] textarea {
        background-color: #ffffff !important;
        color: #1e2923 !important;
        -webkit-text-fill-color: #1e2923 !important;
    }
    div[data-testid="stChatInput"] textarea::placeholder {
        color: #6b7a72 !important;
        -webkit-text-fill-color: #6b7a72 !important;
        opacity: 1 !important;
    }
    div[data-testid="stChatInput"] button {
        color: #1b4332 !important;
    }
    div[data-testid="stCaptionContainer"] p {
        color: #55635c !important;
    }

    div.stButton > button {
        background-color: #ffffff !important;
        color: #1b4332 !important;
        border: 1px solid #cfd6cc !important;
        border-radius: 10px;
        font-weight: 600;
        padding: 6px 14px;
    }
    div.stButton > button:hover {
        background-color: #1b4332 !important;
        color: #ffffff !important;
        border-color: #1b4332 !important;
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
    """
)

# Panel obsługi zabezpieczony hasłem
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

try:
    indeks_aktywny = pobierz_indeks_cached(plik_indeksu)
except FileNotFoundError:
    st.error(f"Brak pliku indeksu `{plik_indeksu}`. Uruchom najpierw `indeksj.py`.")
    st.stop()

if tryb_admin:
    with st.sidebar:
        st.divider()
        st.caption(
            f"**Indeks:** `{plik_indeksu}`  \n"
            f"**Fragmenty:** `{indeks_aktywny['liczba_fragmentow']}`  \n"
            f"**Model:** `{indeks_aktywny['embed_model']}`  \n"
            f"**Próg odmowy:** `{PROG}`"
        )

# Nagłówek i skrót informacji o łowisku
html_block(
    """
    <div class="hero-card">
        <svg class="hero-bg-svg" viewBox="0 0 400 220" fill="none" xmlns="http://www.w3.org/2000/svg">
            <circle cx="310" cy="65" r="36" fill="#FDE047" fill-opacity="0.45"/>
            <path d="M0 150 Q100 130 200 150 T400 145 L400 220 L0 220 Z" fill="#95D5B2"/>
            <path d="M0 175 Q110 160 220 175 T400 170 L400 220 L0 220 Z" fill="#D8F3DC"/>
            <path d="M35 160 L30 95 M42 160 L44 85 M50 160 L56 100" stroke="#D8F3DC" stroke-width="3" stroke-linecap="round"/>
            <path d="M345 155 L340 80 M354 155 L356 70 M363 155 L370 90" stroke="#D8F3DC" stroke-width="3" stroke-linecap="round"/>
        </svg>
        <div class="hero-pill">Łowisko Specjalne • Złów i Wypuść (No Kill)</div>
        <div class="hero-header-row">
            <svg width="50" height="50" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg">
                <circle cx="32" cy="32" r="30" fill="#EAB308" fill-opacity="0.22" stroke="#FDE047" stroke-width="2.5"/>
                <path d="M16 33C22 23 36 22 45 29C48 26 52 24 54 24C52 29 52 35 54 40C52 40 48 38 45 35C36 42 22 41 16 33Z" fill="#FACC15" stroke="#FEF08A" stroke-width="2" stroke-linejoin="round"/>
                <circle cx="23" cy="31" r="2" fill="#143326"/>
                <path d="M14 44C20 42 26 46 32 44C38 42 44 46 50 44" stroke="#93C5FD" stroke-width="2.2" stroke-linecap="round"/>
            </svg>
            <div class="hero-title">Stawy Złoty Karp</div>
        </div>
        <p class="hero-subtitle">
            Spokojna woda otoczona lasem, wydzielone stanowiska karpiowe oraz dorodne okazy karpia i amura.
            Zaplanuj swoją zasiadkę lub zapytaj naszego wirtualnego opiekuna o szczegóły z dokumentacji.
        </p>
    </div>

    <div class="grid-4">
        <div class="metric-card"><div class="metric-val">No Kill</div><div class="metric-lbl">100% ochrony ryb</div></div>
        <div class="metric-card"><div class="metric-val">24h / Dzień</div><div class="metric-lbl">Elastyczne zasiadki</div></div>
        <div class="metric-card"><div class="metric-val">RAG</div><div class="metric-lbl">Odpowiedzi ze źródeł</div></div>
        <div class="metric-card"><div class="metric-val">VIP &amp; Stawy</div><div class="metric-lbl">Zróżnicowane strefy</div></div>
    </div>
    """
)

tab1, tab2, tab3, tab4 = st.tabs([
    "🌿 O łowisku",
    "💳 Cennik i pakiety",
    "📋 Zasady i sprzęt",
    "💬 Asystent Łowiska",
])

with tab1:
    html_block(
        """
        <div class="grid-2">
            <div class="photo-card">
                <svg class="card-art" viewBox="0 0 600 200" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">
                    <defs>
                        <linearGradient id="waterGrad" x1="0" y1="0" x2="1" y2="1">
                            <stop offset="0%" stop-color="#1b4332"/>
                            <stop offset="55%" stop-color="#2d6a4f"/>
                            <stop offset="100%" stop-color="#40916c"/>
                        </linearGradient>
                    </defs>
                    <rect width="600" height="200" fill="url(#waterGrad)"/>
                    <path d="M0 145 Q150 125 300 145 T600 140 L600 200 L0 200 Z" fill="#143326" opacity="0.55"/>
                    <path d="M0 168 Q150 152 300 168 T600 164 L600 200 L0 200 Z" fill="#0f261c" opacity="0.75"/>
                    <g transform="translate(185, 58)">
                        <path d="M20 45 C55 8, 125 6, 170 32 C188 18, 210 10, 222 10 C212 32, 212 58, 222 80 C210 80, 188 72, 170 58 C125 84, 55 82, 20 45 Z" fill="#eab308" stroke="#fef08a" stroke-width="3" stroke-linejoin="round"/>
                        <path d="M85 20 C105 4, 130 6, 145 22" fill="#ca8a04" stroke="#fef08a" stroke-width="2"/>
                        <path d="M95 70 C110 84, 130 82, 142 68" fill="#ca8a04" stroke="#fef08a" stroke-width="2"/>
                        <circle cx="52" cy="39" r="5" fill="#143326"/>
                        <circle cx="50" cy="37" r="1.8" fill="#ffffff"/>
                        <path d="M72 28 Q82 45 72 62" stroke="#ca8a04" stroke-width="3" fill="none" stroke-linecap="round"/>
                    </g>
                    <circle cx="165" cy="82" r="4" fill="#d8f3dc" opacity="0.5"/>
                    <circle cx="152" cy="64" r="6" fill="#d8f3dc" opacity="0.4"/>
                    <circle cx="172" cy="46" r="3" fill="#d8f3dc" opacity="0.6"/>
                </svg>
                <div class="photo-card-body">
                    <h3>🐟 Rybostan i charakterystyka zbiornika</h3>
                    <p>
                        Zbiorniki o zróżnicowanej charakterystyce — szczegóły dotyczące rybostanu, rekordów
                        i stanowisk sprawdzisz bezpośrednio w bazie wiedzy asystenta.
                    </p>
                    <ul>
                        <li>Karpie pełnołuskie i lustrzenie oraz inne gatunki zgodnie z dokumentacją</li>
                        <li>Podział na strefy łowiska opisany w regulaminie i opisie stanowisk</li>
                        <li>Spokojne otoczenie sprzyjające zasiadkom wędkarskim</li>
                    </ul>
                </div>
            </div>

            <div class="photo-card">
                <svg class="card-art" viewBox="0 0 600 200" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">
                    <defs>
                        <linearGradient id="skyGrad" x1="0" y1="0" x2="0" y2="1">
                            <stop offset="0%" stop-color="#d8f3dc"/>
                            <stop offset="100%" stop-color="#95d5b2"/>
                        </linearGradient>
                    </defs>
                    <rect width="600" height="125" fill="url(#skyGrad)"/>
                    <circle cx="460" cy="48" r="22" fill="#fde047" opacity="0.85"/>
                    <path d="M0 125 L35 75 L70 125 L105 68 L145 125 L180 82 L215 125 Z" fill="#2d6a4f"/>
                    <path d="M390 125 L425 72 L465 125 L505 65 L545 125 L580 80 L600 125 Z" fill="#2d6a4f"/>
                    <rect y="125" width="600" height="75" fill="#1b4332"/>
                    <path d="M40 155 L260 155 M340 172 L540 172" stroke="#74c69d" stroke-width="2.5" stroke-linecap="round" opacity="0.6"/>
                    <path d="M180 125 C205 78, 265 78, 290 125 Z" fill="#143326" stroke="#eab308" stroke-width="2"/>
                    <path d="M222 125 L235 94 L248 125 Z" fill="#40916c"/>
                    <rect x="275" y="122" width="135" height="10" rx="2" fill="#b45309"/>
                    <rect x="295" y="132" width="7" height="22" fill="#78350f"/>
                    <rect x="385" y="132" width="7" height="22" fill="#78350f"/>
                    <line x1="395" y1="122" x2="475" y2="82" stroke="#fef08a" stroke-width="2.5" stroke-linecap="round"/>
                </svg>
                <div class="photo-card-body">
                    <h3>⛺ Stanowiska i zaplecze</h3>
                    <p>
                        Stanowiska różnią się wyposażeniem, dostępem do udogodnień oraz specyfiką dna
                        — dokładne informacje podaje asystent na podstawie plików źródłowych.
                    </p>
                    <ul>
                        <li>Wyznaczone stanowiska oraz strefa VIP według dokumentacji łowiska</li>
                        <li>Możliwość wypożyczenia sprzętu ochronnego zgodnie z cennikiem</li>
                        <li>Zasady podjazdu i rezerwacji opisane w regulaminie</li>
                    </ul>
                </div>
            </div>
        </div>
        """
    )

with tab2:
    html_block(
        """
        <div class="grid-3">
            <div class="clean-card">
                <span class="price-tag">Wariant dzienny</span>
                <h3>☀️ Zasiadka dzienna</h3>
                <p>Krótki pobyt nad wodą zgodnie z zasadami i cennikiem obowiązującym na łowisku.</p>
                <ul>
                    <li>Szczegółowe stawki i limity w cenniku</li>
                    <li>Zasady dotyczące osób towarzyszących w dokumentacji</li>
                    <li>Dokładne kwoty sprawdzisz u Asystenta</li>
                </ul>
            </div>

            <div class="clean-card">
                <span class="price-tag">24 godziny</span>
                <h3>🌙 Zasiadka dobowa</h3>
                <p>Pobyt dobowy na wybranym stanowisku z zachowaniem zasad regulaminowych.</p>
                <ul>
                    <li>Rezerwacja i zasady wpłaty zadatku w cenniku</li>
                    <li>Różnice cenowe między stanowiskami sprawdza Asystent</li>
                    <li>Zasady odwołania rezerwacji w dokumentacji</li>
                </ul>
            </div>

            <div class="clean-card">
                <span class="price-tag">Pobyty dłuższe</span>
                <h3>🏆 Pakiety i dodatki</h3>
                <p>Informacje o dłuższych zasiadkach oraz opłatach dodatkowych.</p>
                <ul>
                    <li>Wypożyczenie sprzętu ochronnego według cennika</li>
                    <li>Zasady dla osób towarzyszących i zwierząt</li>
                    <li>Pełne zestawienie podaje Asystent</li>
                </ul>
            </div>
        </div>
        """
    )

with tab3:
    html_block(
        """
        <div class="clean-card">
            <h3>📋 Zasady ogólne i sprzętowe</h3>
            <ul>
                <li><strong>Ochrona ryb:</strong> obowiązują zasady określone w regulaminie łowiska i dokumentacji rybostanu.</li>
                <li><strong>Sprzęt i metody:</strong> dopuszczone metody połowu, średnice żyłek oraz limity zanęty wynikają z regulaminu i poradnika sprzętowego.</li>
                <li><strong>Porządek i cisza:</strong> należy przestrzegać godzin ciszy, zasad ruchu pojazdów oraz bezpieczeństwa nad wodą.</li>
                <li><strong>Weryfikacja szczegółów:</strong> wszystkie konkretne wartości liczbowe i wyjątki sprawdza Asystent w bazie wiedzy.</li>
            </ul>
        </div>
        """
    )

with tab4:
    st.markdown("#### 💬 Opiekun Łowiska — zadaj pytanie")
    st.caption("Zapytaj o cennik, regulamin, metody połowu, stanowiska lub rezerwację.")

    if "wiadomosci" not in st.session_state:
        st.session_state.wiadomosci = []

    if not st.session_state.wiadomosci:
        html_block(
            """
            <div class="chat-welcome-box">
                👋 <strong>Cześć! Jestem wirtualnym opiekunem Stawów Złoty Karp.</strong><br>
                Wpisz poniżej swoje pytanie — odpowiem na podstawie dokumentacji łowiska.
            </div>
            """
        )

    for msg in st.session_state.wiadomosci:
        awatar = "🧑" if msg["role"] == "user" else "🎣"
        with st.chat_message(msg["role"], avatar=awatar):
            st.markdown(msg["content"])
            if tryb_admin and pokaz_zrodla and msg["role"] == "assistant" and "zrodla" in msg:
                with st.expander(f"🔧 Diagnostyka RAG (trafność: {msg['score']:.3f})"):
                    st.write("**Dopasowane fragmenty:**", ", ".join(f"`{z}`" for z in msg["zrodla"]))

    if pytanie := st.chat_input("Napisz pytanie o łowisko..."):
        st.session_state.wiadomosci.append({"role": "user", "content": pytanie})
        with st.chat_message("user", avatar="🧑"):
            st.markdown(pytanie)

        historia_api = [
            {"role": m["role"], "content": m["content"]}
            for m in st.session_state.wiadomosci[:-1]
        ]

        with st.chat_message("assistant", avatar="🎣"):
            with st.spinner("Sprawdzam dokumentację łowiska..."):
                try:
                    wynik = zapytaj(pytanie, historia=historia_api, indeks=indeks_aktywny, k=3)
                    odpowiedz = wynik["odpowiedz"]
                    zrodla = wynik["zrodla"]
                    score = wynik["score"]
                except Exception as e:
                    zrodla = []
                    score = 0.0
                    if "429" in str(e) or "RateLimit" in type(e).__name__:
                        odpowiedz = (
                            "⏳ **Chwilowy limit zapytań API** — spróbuj ponownie za chwilę."
                        )
                    else:
                        odpowiedz = (
                            "⚠️ **Chwilowy problem z połączeniem z serwerem AI.** "
                            "Spróbuj ponownie za chwilę."
                        )
                    if tryb_admin:
                        odpowiedz += f"\n\n*(Szczegóły diagnostyczne: `{type(e).__name__}: {e}`)*"

            st.markdown(odpowiedz)
            if tryb_admin and pokaz_zrodla and zrodla:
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

html_block(
    """
    <div class="footer-clean">
        Stawy Złoty Karp • Asystent RAG oparty o dokumentację łowiska 🎣
    </div>
    """
)