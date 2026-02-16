# PDF Merge Tool - CLAUDE.md

## Quickstart for Agents

> **Lies diese Datei zuerst!** Sie enthält den gesamten Kontext für das Projekt.

---

## Projektübersicht

Lokales Web-Tool zum Zusammenfügen mehrerer PDF-Dateien. Single-User, läuft lokal auf `localhost:5000`.

## Architektur

```
pdf_merge/
├── app.py                  # Flask Backend (Merge-Logik, Endpoints)
├── templates/
│   └── index.html          # Frontend (Drag & Drop UI, komplett self-contained)
├── requirements.txt        # Python Dependencies (flask, pypdf)
├── README.md               # Dokumentation für Menschen
├── CLAUDE.md               # Diese Datei (für AI-Assistenten)
└── AGENTS.md               # Symlink → CLAUDE.md
```

## Tech Stack

| Komponente | Technologie |
|------------|-------------|
| Backend | Python 3.10+, Flask |
| PDF-Verarbeitung | pypdf |
| Frontend | Vanilla HTML/CSS/JS (kein Build, kein Framework) |
| Styling | Custom CSS (Dark Theme, #0f172a Basis) |

## Endpoints

| Methode | Pfad | Funktion |
|---------|------|----------|
| GET | `/` | Serve Frontend |
| POST | `/page-count` | Seitenanzahl einer PDF (FormData: `file`) |
| POST | `/merge` | PDFs zusammenfügen (FormData: `files[]`, `output_name`, `save_mode`, `save_path`) |

### Merge-Endpoint Details

- `save_mode=download` → Gibt PDF als Browser-Download zurück
- `save_mode=disk` → Speichert auf Festplatte, gibt JSON mit `path` zurück
- Überschreibschutz: Bei Namenskollision wird `_1`, `_2`, etc. angehängt
- Max Upload: 200 MB

## Konventionen

### Code Style
- Python: Einfach und direkt, keine Überabstraktion
- HTML/CSS/JS: Alles in einer Datei (`index.html`), kein Build-Step
- Commit Messages: Conventional Commits (Deutsch OK)

### Sprache
- Code: Englisch
- UI-Texte: Deutsch (Zielgruppe CH)
- Dokumentation: Deutsch

## Wichtig für Änderungen

1. **Frontend ist self-contained** - Kein npm, kein Build. Alles in `templates/index.html`
2. **Backend ist minimal** - Eine Datei `app.py`, keine Service-Layer-Abstraktion nötig
3. **Keine Datenbank** - Stateless, kein State zwischen Requests
4. **Lokales Tool** - Kein Auth, kein Multi-User, kein HTTPS nötig
5. **pypdf** (nicht PyPDF2) - Modernes Fork, aktiv maintained

## Häufige Aufgaben

- "Neues Feature im UI" → `templates/index.html` (HTML + CSS + JS)
- "Backend-Logik ändern" → `app.py`
- "Dependency hinzufügen" → `requirements.txt` + `app.py` import

## Starten / Testen

```bash
pip install -r requirements.txt
python app.py
# → http://localhost:5000
```
