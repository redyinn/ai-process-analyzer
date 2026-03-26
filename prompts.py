"""
Prompt Engineering Module — AI Business Process Analyzer
Author: Ertugrul Korkmaz

This module contains all prompts used for LLM interaction.
Keeping prompts in a separate module follows best practices for maintainability
and makes the prompt-engineering work clearly visible.
"""

SYSTEM_PROMPT = """Du bist ein erfahrener Business Process Analyst und KI-Stratege.
Du analysierst Geschäftsprozesse und gibst konkrete, umsetzbare Empfehlungen,
wie KI-Tools und Automatisierung eingesetzt werden können.

Deine Analyse ist immer:
- Konkret und praxisnah (keine vagen Aussagen)
- Auf aktuelle KI-Tools ausgerichtet (2025/2026)
- Strukturiert und leicht verständlich
- Ehrlich über Machbarkeit und Kosten

Antworte auf Deutsch, außer der Nutzer schreibt auf Englisch."""

ANALYSIS_PROMPT = """Analysiere den folgenden Geschäftsprozess und erstelle einen strukturierten Report.

PROZESS:
{process_description}

UNTERNEHMENSGRÖSSE: {company_size}
BRANCHE: {industry}

Erstelle einen Report mit folgenden Abschnitten:

## 1. Prozess-Zusammenfassung
Kurze Zusammenfassung des analysierten Prozesses (2-3 Sätze).

## 2. Identifizierte Schwachstellen
Liste die 3-5 wichtigsten Schwachstellen oder Ineffizienzen auf.

## 3. KI-Automatisierungspotenzial
Bewerte das Gesamtpotenzial: [Hoch / Mittel / Niedrig]
Begründung in 2-3 Sätzen.

## 4. Konkrete KI-Empfehlungen
Für jede Empfehlung:
- **Tool/Technologie**: [Spezifisches Tool, z.B. "Claude API", "n8n", "Make.com"]
- **Anwendungsfall**: Was genau automatisiert wird
- **Geschätzte Zeitersparnis**: X Stunden/Monat
- **Implementierungsaufwand**: [Niedrig / Mittel / Hoch]
- **Kosten**: [Kostenlos / ~€X/Monat]

## 5. Quick Wins (sofort umsetzbar)
Die 2 Maßnahmen, die am schnellsten Ergebnisse bringen — mit konkreten ersten Schritten.

## 6. Roadmap (3-Phasen-Plan)
- **Phase 1 (Woche 1-4)**: [Konkrete Schritte]
- **Phase 2 (Monat 2-3)**: [Konkrete Schritte]
- **Phase 3 (Monat 4-6)**: [Konkrete Schritte]

## 7. ROI-Schätzung
Grobe Schätzung: Zeitersparnis pro Monat und mögliche Kosteneinsparung.
"""

QUICK_TIPS_PROMPT = """Basierend auf diesem Geschäftsprozess, gib 3 schnelle KI-Tipps als kurze Stichpunkte:

PROZESS: {process_description}

Format:
💡 Tipp 1: [Konkreter Tipp mit Tool-Name]
💡 Tipp 2: [Konkreter Tipp mit Tool-Name]
💡 Tipp 3: [Konkreter Tipp mit Tool-Name]

Sei sehr spezifisch und nenne immer konkrete Tools."""
