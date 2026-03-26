"""
AI Business Process Analyzer
Autor: Ertugrul Korkmaz
Streamlit: share.streamlit.io/user/redyinn
"""

import os
import streamlit as st
import streamlit.components.v1 as components
from openai import OpenAI
from prompts import SYSTEM_PROMPT, ANALYSIS_PROMPT, QUICK_TIPS_PROMPT

def _load_key():
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        pass
    try:
        return st.secrets.get("OPENROUTER_API_KEY", os.environ.get("OPENROUTER_API_KEY", ""))
    except Exception:
        return os.environ.get("OPENROUTER_API_KEY", "")

_DEFAULT_KEY = _load_key()

EXAMPLES = {
    "Kundenservice & E-Mails": """Unser Kundenservice-Team erhält täglich 200-300 E-Mails. Mitarbeiter lesen jede E-Mail, kategorisieren sie manuell (Beschwerde, Anfrage, Lob), leiten sie an die richtige Abteilung weiter und antworten oft mit ähnlichen Standard-Texten. Antwortzeit beträgt durchschnittlich 24-48 Stunden. 5 Mitarbeiter arbeiten Vollzeit nur daran.""",
    "Recruiting & Bewerbungen": """Wir erhalten 100+ Bewerbungen pro offener Stelle. HR liest jede Bewerbung, erstellt Excel-Tabellen zur Bewertung, schreibt manuelle Absagen und Einladungen, plant Interviews per E-Mail hin und her. Durchschnittlich 40 Stunden HR-Zeit pro eingestellter Person.""",
    "Social Media & Content": """Marketing-Team erstellt täglich Content für Instagram, LinkedIn und TikTok. Jeder Post wird manuell getextet, Bilder in Canva erstellt, Captions mehrfach überarbeitet. Hashtag-Recherche dauert 1-2 Stunden pro Post. 3 Posts pro Tag, 5 Tage die Woche.""",
}

st.set_page_config(
    page_title="AI Process Analyzer",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Global CSS with animated background via pseudo-elements ──────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    background: #050508 !important;
}

/* ═══ FULL-PAGE ANIMATED BACKGROUND ═══ */
.stApp {
    background: #050508 !important;
}

/* Grid overlay */
.stApp::before {
    content: '';
    position: fixed;
    top: 0; left: 0;
    width: 100vw; height: 100vh;
    z-index: 0;
    pointer-events: none;
    background-image:
        linear-gradient(rgba(22,224,196,0.025) 1px, transparent 1px),
        linear-gradient(90deg, rgba(22,224,196,0.025) 1px, transparent 1px);
    background-size: 80px 80px;
    mask-image: radial-gradient(ellipse 70% 50% at 50% 30%, black 20%, transparent 70%);
    -webkit-mask-image: radial-gradient(ellipse 70% 50% at 50% 30%, black 20%, transparent 70%);
}

/* Ambient glow */
.stApp::after {
    content: '';
    position: fixed;
    top: -100px; left: 50%;
    transform: translateX(-50%);
    width: 800px; height: 500px;
    z-index: 0;
    pointer-events: none;
    background: radial-gradient(ellipse at center,
        rgba(22,224,196,0.15) 0%,
        rgba(22,224,196,0.05) 35%,
        transparent 65%
    );
}

section[data-testid="stSidebar"] { background: #08090c !important; }
.block-container {
    padding-top: 0 !important;
    max-width: 1100px;
    position: relative;
    z-index: 1;
}
footer, #MainMenu { visibility: hidden; }

/* ═══ WIDGET STYLING ═══ */
.stTextArea textarea {
    background: rgba(10,11,13,0.8) !important;
    border: 1px solid rgba(22,224,196,0.12) !important;
    border-radius: 16px !important;
    color: rgba(244,244,245,0.96) !important;
    font-size: 0.95rem !important;
    font-family: 'Inter', sans-serif !important;
    padding: 1rem !important;
    transition: border-color 0.3s, box-shadow 0.3s !important;
}
.stTextArea textarea:focus {
    border-color: rgba(22,224,196,0.4) !important;
    box-shadow: 0 0 0 3px rgba(22,224,196,0.08), 0 0 20px rgba(22,224,196,0.05) !important;
}
.stButton > button {
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 600 !important;
    border-radius: 999px !important;
    transition: all 0.3s ease !important;
    width: 100% !important;
}
.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #16E0C4, #0fb8a0) !important;
    color: #050508 !important;
    border: none !important;
    padding: 0.75rem 2rem !important;
    font-size: 0.9rem !important;
    box-shadow: 0 0 30px rgba(22,224,196,0.25), inset 0 1px 0 rgba(255,255,255,0.2) !important;
}
.stButton > button[kind="primary"]:hover {
    background: linear-gradient(135deg, #22ECD0, #16E0C4) !important;
    box-shadow: 0 0 40px rgba(22,224,196,0.4) !important;
    transform: translateY(-2px) !important;
}
.stButton > button[kind="secondary"] {
    background: rgba(10,11,13,0.6) !important;
    border: 1px solid rgba(22,224,196,0.15) !important;
    color: rgba(244,244,245,0.9) !important;
    padding: 0.75rem 2rem !important;
    font-size: 0.9rem !important;
}
.stButton > button[kind="secondary"]:hover {
    border-color: rgba(22,224,196,0.4) !important;
    color: white !important;
    background: rgba(22,224,196,0.05) !important;
}
.stSelectbox > div > div {
    background: rgba(10,11,13,0.8) !important;
    border: 1px solid rgba(22,224,196,0.1) !important;
    border-radius: 12px !important;
    color: rgba(244,244,245,0.9) !important;
}
.stMarkdown h2, .stMarkdown h3 { color: #f0f6fc; font-family: 'Space Grotesk', sans-serif; }
.stMarkdown p, .stMarkdown li { color: #c9d1d9; line-height: 1.7; }
.stMarkdown h4 { color: #16E0C4; }
.stDivider { border-color: rgba(22,224,196,0.06) !important; }
.stAlert { border-radius: 12px !important; }
.stDownloadButton > button {
    background: rgba(22,224,196,0.08) !important;
    border: 1px solid rgba(22,224,196,0.25) !important;
    color: #16E0C4 !important;
    border-radius: 999px !important;
    font-weight: 600 !important;
}
.section-label {
    color: rgba(22,224,196,0.6);
    font-size: 0.7rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    margin-bottom: 0.75rem;
    font-family: 'Space Grotesk', sans-serif;
}

/* Hide iframe border */
iframe[height="420"] {
    border: none !important;
}
</style>
""", unsafe_allow_html=True)

# ── Animated Hero ─────────────────────────────────────────────────────────────
components.html("""
<!DOCTYPE html>
<html>
<head>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@300;400;500&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{background:#050508;overflow:hidden}
.hero{position:relative;width:100%;height:480px;background:#050508;display:flex;align-items:center;justify-content:center;overflow:hidden}

/* GRID */
.g{position:absolute;inset:0;background-image:linear-gradient(rgba(22,224,196,0.03) 1px,transparent 1px),linear-gradient(90deg,rgba(22,224,196,0.03) 1px,transparent 1px);background-size:70px 70px;mask-image:radial-gradient(ellipse 70% 60% at 50% 40%,black 20%,transparent 70%);-webkit-mask-image:radial-gradient(ellipse 70% 60% at 50% 40%,black 20%,transparent 70%)}

/* SCANNING LINE — moves top to bottom */
.scan{position:absolute;left:0;width:100%;height:2px;background:linear-gradient(90deg,transparent,rgba(22,224,196,0.4) 20%,rgba(22,224,196,0.8) 50%,rgba(22,224,196,0.4) 80%,transparent);box-shadow:0 0 20px rgba(22,224,196,0.4),0 0 60px rgba(22,224,196,0.15);animation:scanmove 4s ease-in-out infinite;opacity:0.7}
@keyframes scanmove{0%{top:-2px}50%{top:100%}100%{top:-2px}}

/* VERTICAL GLOW */
.vl{position:absolute;top:0;left:50%;transform:translateX(-50%);width:2px;height:70%;background:linear-gradient(to bottom,rgba(22,224,196,0.6),rgba(22,224,196,0.15) 50%,transparent);box-shadow:0 0 20px rgba(22,224,196,0.3),0 0 50px rgba(22,224,196,0.1)}

/* TOP GLOW */
.tg{position:absolute;top:-80px;left:50%;transform:translateX(-50%);width:800px;height:400px;background:radial-gradient(ellipse at center,rgba(22,224,196,0.2) 0%,rgba(22,224,196,0.05) 35%,transparent 65%)}

/* ORBS */
.ob{position:absolute;border-radius:50%;filter:blur(90px);pointer-events:none}
.o1{width:500px;height:500px;top:-180px;left:-150px;background:rgba(22,224,196,0.1);animation:d1 22s ease-in-out infinite}
.o2{width:450px;height:450px;bottom:-160px;right:-120px;background:rgba(99,102,241,0.08);animation:d2 28s ease-in-out infinite}
.o3{width:350px;height:350px;top:30%;right:15%;background:rgba(139,92,246,0.06);animation:d3 18s ease-in-out infinite}
.o4{width:400px;height:400px;bottom:-60px;left:15%;background:rgba(22,224,196,0.06);animation:d1 20s ease-in-out infinite reverse}
@keyframes d1{0%,100%{transform:translate(0,0) scale(1)}33%{transform:translate(40px,-55px) scale(1.1)}66%{transform:translate(-30px,35px) scale(0.9)}}
@keyframes d2{0%,100%{transform:translate(0,0) scale(1)}33%{transform:translate(-45px,50px) scale(1.06)}66%{transform:translate(30px,-30px) scale(0.94)}}
@keyframes d3{0%,100%{transform:translate(0,0)}50%{transform:translate(-55px,-40px)}}

/* RINGS — clearly visible */
.ri{position:absolute;border-radius:50%;left:50%;top:50%;transform:translate(-50%,-50%);animation:br 7s ease-in-out infinite;pointer-events:none}
.r1{width:250px;height:250px;border:2px solid rgba(22,224,196,0.2)}
.r2{width:400px;height:400px;border:1px solid rgba(22,224,196,0.12);animation-delay:1.5s}
.r3{width:580px;height:580px;border:1px solid rgba(22,224,196,0.06);animation-delay:3s}
@keyframes br{0%,100%{opacity:0.3;transform:translate(-50%,-50%) scale(1)}50%{opacity:1;transform:translate(-50%,-50%) scale(1.03)}}

/* PARTICLES — bigger, brighter */
.p{position:absolute;width:3px;height:3px;border-radius:50%;background:#16E0C4;box-shadow:0 0 8px rgba(22,224,196,0.7)}
.p1{top:8%;left:12%;animation:sp 4s ease-in-out infinite}
.p2{top:72%;left:20%;animation:sp 5s ease-in-out 1s infinite}
.p3{top:15%;right:18%;animation:sp 4.5s ease-in-out .5s infinite}
.p4{top:82%;right:10%;animation:sp 3.5s ease-in-out 2s infinite}
.p5{top:35%;left:6%;animation:sp 5.5s ease-in-out 1.5s infinite}
.p6{top:58%;right:25%;animation:sp 4s ease-in-out .8s infinite}
.p7{top:5%;left:38%;animation:sp 6s ease-in-out 2.5s infinite}
.p8{top:90%;left:45%;animation:sp 4.2s ease-in-out 1.2s infinite}
.p9{top:22%;right:5%;animation:sp 5s ease-in-out 3s infinite}
.p10{top:92%;left:68%;animation:sp 4.8s ease-in-out .3s infinite}
.p11{top:48%;left:3%;animation:sp 3.8s ease-in-out 2.2s infinite}
.p12{top:12%;right:38%;animation:sp 5.2s ease-in-out 1.8s infinite}
@keyframes sp{0%,100%{opacity:0;transform:translateY(0) scale(.5)}50%{opacity:1;transform:translateY(-20px) scale(1.5)}}

/* RADAR */
.ra{position:absolute;right:-80px;top:50%;transform:translateY(-50%);width:450px;height:450px;opacity:.3}
.rr{position:absolute;inset:0;border-radius:50%;border:1px solid rgba(22,224,196,.15)}
.rr2{inset:15%;border-color:rgba(22,224,196,.2)}
.rr3{inset:35%;border-color:rgba(22,224,196,.25)}
.rs{position:absolute;inset:0;border-radius:50%;animation:sn 6s linear infinite;background:conic-gradient(from 0deg,transparent 270deg,rgba(22,224,196,.04) 300deg,rgba(22,224,196,.22) 360deg)}
.rl{position:absolute;top:0;left:50%;width:2px;height:50%;transform-origin:bottom center;background:linear-gradient(to top,rgba(22,224,196,.9),transparent);box-shadow:0 0 12px rgba(22,224,196,.5);animation:sn 6s linear infinite}
.rc{position:absolute;inset:0}
.rc::before,.rc::after{content:'';position:absolute;background:rgba(22,224,196,.1)}
.rc::before{top:0;left:50%;width:1px;height:100%}
.rc::after{left:0;top:50%;height:1px;width:100%}
@keyframes sn{from{transform:rotate(0)}to{transform:rotate(360deg)}}

/* PULSE DOTS */
.pd{position:absolute;width:5px;height:5px;border-radius:50%;background:#16E0C4;box-shadow:0 0 10px #16E0C4}
.pd::after{content:'';position:absolute;inset:-6px;border-radius:50%;border:1px solid rgba(22,224,196,.4);animation:pr 2s ease-out infinite}
@keyframes pr{0%{transform:scale(1);opacity:1}100%{transform:scale(2.5);opacity:0}}
.d1{top:28%;left:55%}
.d2{top:62%;left:68%}
.d3{top:44%;left:40%}

/* CONTENT */
.c{position:relative;z-index:10;text-align:center;max-width:620px;padding:0 2rem}
.ba{display:inline-flex;align-items:center;gap:8px;padding:7px 18px;border-radius:999px;border:1px solid rgba(22,224,196,.3);background:rgba(22,224,196,.08);margin-bottom:1.8rem;animation:fu .8s cubic-bezier(.16,1,.3,1) forwards;opacity:0;backdrop-filter:blur(10px)}
.bd{width:7px;height:7px;border-radius:50%;background:#16E0C4;box-shadow:0 0 10px #16E0C4;animation:bl 1.5s ease-in-out infinite}
@keyframes bl{0%,100%{opacity:1}50%{opacity:.4}}
.ba span{font-family:'Space Grotesk',sans-serif;font-size:11px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:#16E0C4}
h1{font-family:'Space Grotesk',sans-serif;font-size:3.8rem;font-weight:700;line-height:1;letter-spacing:-.04em;color:#fff;margin-bottom:1.2rem;animation:fu .8s .1s cubic-bezier(.16,1,.3,1) forwards;opacity:0}
.ac{background:linear-gradient(135deg,#16E0C4,#7FEBDD,#B8FFF4);-webkit-background-clip:text;background-clip:text;color:transparent}
.su{font-family:'Inter',sans-serif;font-size:1rem;color:rgba(161,161,170,.9);line-height:1.7;margin-bottom:2.2rem;font-weight:300;animation:fu .8s .2s cubic-bezier(.16,1,.3,1) forwards;opacity:0}
.st{display:flex;justify-content:center;gap:2.5rem;animation:fu .8s .3s cubic-bezier(.16,1,.3,1) forwards;opacity:0}
.sv{font-family:'Space Grotesk',sans-serif;font-size:1.6rem;font-weight:700;color:#fff}
.sl{font-size:.7rem;color:rgba(161,161,170,.7);letter-spacing:.08em;text-transform:uppercase}
.sd{width:1px;background:rgba(255,255,255,.08);align-self:stretch}

/* BOTTOM GLOW */
.bg{position:absolute;bottom:0;left:0;right:0;height:2px;background:linear-gradient(90deg,transparent,rgba(22,224,196,.3) 20%,rgba(22,224,196,.7) 50%,rgba(22,224,196,.3) 80%,transparent);box-shadow:0 0 30px rgba(22,224,196,.2),0 -10px 40px rgba(22,224,196,.05)}

@keyframes fu{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:translateY(0)}}
</style>
</head>
<body>
<div class="hero">
    <div class="g"></div>
    <div class="tg"></div>
    <div class="vl"></div>
    <div class="scan"></div>

    <div class="ri r1"></div>
    <div class="ri r2"></div>
    <div class="ri r3"></div>

    <div class="ob o1"></div>
    <div class="ob o2"></div>
    <div class="ob o3"></div>
    <div class="ob o4"></div>

    <div class="p p1"></div><div class="p p2"></div><div class="p p3"></div>
    <div class="p p4"></div><div class="p p5"></div><div class="p p6"></div>
    <div class="p p7"></div><div class="p p8"></div><div class="p p9"></div>
    <div class="p p10"></div><div class="p p11"></div><div class="p p12"></div>

    <div class="ra">
        <div class="rr"></div>
        <div class="rr rr2"></div>
        <div class="rr rr3"></div>
        <div class="rs"></div>
        <div class="rl"></div>
        <div class="rc"></div>
        <div class="pd d1"></div>
        <div class="pd d2"></div>
        <div class="pd d3"></div>
    </div>

    <div class="c">
        <div class="ba">
            <div class="bd"></div>
            <span>KI-gestützte Prozessanalyse</span>
        </div>
        <h1>AI Process <span class="ac">Analyzer</span></h1>
        <p class="su">Beschreibe deinen Geschäftsprozess — erhalte sofort konkrete KI-Empfehlungen, Roadmap und ROI-Schätzung.</p>
        <div class="st">
            <div><div class="sv">~20s</div><div class="sl">Analysedauer</div></div>
            <div class="sd"></div>
            <div><div class="sv">100%</div><div class="sl">Kostenlos</div></div>
            <div class="sd"></div>
            <div><div class="sv">LLM</div><div class="sl">KI-Powered</div></div>
        </div>
    </div>
    <div class="bg"></div>
</div>
</body>
</html>
""", height=480, scrolling=False)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("<div style='color:#16E0C4;font-family:Space Grotesk,sans-serif;font-weight:700;font-size:1rem;margin-bottom:1rem'>Einstellungen</div>", unsafe_allow_html=True)
    if _DEFAULT_KEY:
        api_key = _DEFAULT_KEY
        st.success("API Key aktiv")
    else:
        api_key = st.text_input("OpenRouter API Key", type="password", placeholder="sk-or-...")
    st.divider()
    company_size = st.selectbox("Unternehmensgröße", ["Startup (1-10 MA)", "Klein (11-50 MA)", "Mittel (51-250 MA)", "Groß (250+ MA)"])
    industry = st.selectbox("Branche", ["Technologie/Software", "E-Commerce/Handel", "Finanzen/Banking", "Gesundheitswesen", "Produktion/Industrie", "Beratung/Dienstleistung", "Marketing/Medien", "Bildung", "Sonstige"])
    st.divider()
    st.markdown("<div style='color:rgba(161,161,170,0.5);font-size:0.78rem'>Built by <b style='color:#e6edf3'>Ertugrul Korkmaz</b><br>Powered by OpenRouter</div>", unsafe_allow_html=True)

# ── Main Input Area ───────────────────────────────────────────────────────────
col_main, col_examples = st.columns([3, 1], gap="large")

with col_examples:
    st.markdown('<div class="section-label">Beispiele</div>', unsafe_allow_html=True)
    for label, text in EXAMPLES.items():
        if st.button(label, key=f"ex_{label}", use_container_width=True, type="secondary"):
            st.session_state["process_text"] = text

with col_main:
    st.markdown('<div class="section-label">Prozess beschreiben</div>', unsafe_allow_html=True)
    process_input = st.text_area(
        label="Prozess",
        key="process_text",
        height=200,
        placeholder="Beschreibe deinen Geschäftsprozess Schritt für Schritt...\n\nBeispiel: Unser Team erhält täglich 200 E-Mails. Jede wird manuell kategorisiert und weitergeleitet...",
        label_visibility="collapsed",
    )

# ── Buttons ───────────────────────────────────────────────────────────────────
col_b1, col_b2, col_b3 = st.columns([2, 2, 3])
with col_b1:
    analyze_btn = st.button("Vollständig analysieren", type="primary")
with col_b2:
    quick_btn = st.button("Quick Tips", type="secondary")

# ── Output ────────────────────────────────────────────────────────────────────
if analyze_btn or quick_btn:
    current_text = st.session_state.get("process_text", "")
    if not api_key:
        st.error("Kein API Key gefunden.")
        st.stop()
    if not current_text or len(current_text.strip()) < 50:
        st.warning("Bitte beschreibe den Prozess ausführlicher oder wähle ein Beispiel.")
        st.stop()

    try:
        client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=api_key)
        prompt = (ANALYSIS_PROMPT if analyze_btn else QUICK_TIPS_PROMPT).format(
            process_description=current_text,
            company_size=company_size,
            industry=industry,
        )

        st.divider()
        st.markdown(f"### {'Vollständige Analyse' if analyze_btn else 'Quick Tips'}")

        result_placeholder = st.empty()
        full_response = ""

        with st.spinner("KI analysiert..."):
            stream = client.chat.completions.create(
                model="arcee-ai/trinity-large-preview:free",
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt},
                ],
                stream=True,
                max_tokens=2000,
            )
            for chunk in stream:
                delta = chunk.choices[0].delta.content or ""
                full_response += delta
                result_placeholder.markdown(full_response + "▌")

        result_placeholder.markdown(full_response)

        st.divider()
        st.download_button(
            "Report herunterladen",
            data=f"AI Business Process Analyzer\n{'='*50}\n\nProzess:\n{current_text}\n\nBranche: {industry} | Größe: {company_size}\n\n{'='*50}\n\n{full_response}",
            file_name="prozess_analyse.txt",
            mime="text/plain",
        )

    except Exception as e:
        err = str(e)
        if "401" in err:
            st.error("API Key ungültig.")
        elif "429" in err:
            st.error("Rate Limit — kurz warten und nochmal versuchen.")
        else:
            st.error(f"Fehler: {err}")

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div style='text-align:center;color:rgba(161,161,170,0.4);font-size:0.75rem;margin-top:3rem;padding-top:1rem;border-top:1px solid rgba(22,224,196,0.06);font-family:Inter,sans-serif'>
    AI Business Process Analyzer &nbsp;&middot;&nbsp; Ertugrul Korkmaz &nbsp;&middot;&nbsp;
    <a href='https://share.streamlit.io/user/redyinn' style='color:rgba(22,224,196,0.6);text-decoration:none'>Live Demo</a>
</div>
""", unsafe_allow_html=True)
