# AI Business Process Analyzer

> **Beschreibe deinen Geschäftsprozess — erhalte sofort konkrete KI-Optimierungsempfehlungen.**

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-FF4B4B?style=for-the-badge&logo=streamlit)](https://streamlit.io)
[![LLM](https://img.shields.io/badge/LLM_Powered-OpenRouter-6366F1?style=for-the-badge)](https://openrouter.ai)

---

## Was macht dieses Tool?

Ein KI-gestuetzter Business Process Analyzer, der:

1. **Deinen Geschaeftsprozess analysiert** — Eingabe in natuerlicher Sprache
2. **Schwachstellen identifiziert** — Was laeuft ineffizient?
3. **Konkrete KI-Tools empfiehlt** — Mit Namen, Kosten und Implementierungsaufwand
4. **Eine Roadmap erstellt** — 3-Phasen-Plan zur Umsetzung
5. **ROI schaetzt** — Zeitersparnis und moegliche Kostensenkung

---

## Tech Stack

| Komponente | Technologie |
|-----------|-------------|
| Frontend | Streamlit mit Custom CSS Animations |
| AI/LLM | OpenRouter API (freies Modell) |
| Prompt Engineering | Modulares System (`prompts.py`) |
| Sprache | Python 3.11+ |

---

## Features

- **Animierter Hero-Bereich** mit Radar-Animation, Scanning-Lines und Glassmorphism-Design
- **3 Beispiel-Szenarien** zum sofortigen Testen (Kundenservice, Recruiting, Social Media)
- **Streaming-Ausgabe** — Ergebnisse erscheinen in Echtzeit
- **Modulares Prompt Engineering** — alle Prompts in separater Datei fuer einfaches Iterieren
- **Branchenspezifische Analyse** — anpassbar nach Unternehmensgroesse und Branche

---

## Lokale Installation

```bash
# Repository klonen
git clone https://github.com/redyinn/ai-process-analyzer.git
cd ai-process-analyzer

# Abhaengigkeiten installieren
pip install -r requirements.txt

# API Key setzen (OpenRouter - kostenlos)
echo "OPENROUTER_API_KEY=dein-key-hier" > .env

# App starten
streamlit run app.py
```

**API Key holen:** [openrouter.ai](https://openrouter.ai) — kostenlose Modelle verfuegbar

---

## Projektstruktur

```
ai-process-analyzer/
├── app.py           # Streamlit App + UI + Animationen
├── prompts.py       # Prompt Engineering (System- & User-Prompts)
├── requirements.txt
├── .gitignore
└── README.md
```

**Design-Entscheidung:** Alle Prompts sind in `prompts.py` ausgelagert — das macht das Prompt Engineering explizit sichtbar und ermoeglicht einfaches Testen und Iterieren ohne UI-Code anzufassen.

---

## Autor

**Ertugrul Korkmaz**
Wirtschaftsinformatik Student (4. Semester) | Wechsel zu Informatik geplant

- Prompt Engineering & LLM-Integration
- Claude Code & AI-Dev-Tools
- Building at the intersection of business and AI

[GitHub](https://github.com/redyinn)
