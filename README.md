# PDF Merge Tool

Lokales Web-Tool zum Zusammenfügen mehrerer PDFs. Drag & Drop Interface, Reihenfolge anpassen, Namensvorschlag, Speicherort wählen.

## Quickstart (Humans)

### 1. Voraussetzungen

- Python 3.10+

### 2. Installation

```bash
cd pdf_merge
pip install -r requirements.txt
```

### 3. Starten

```bash
python app.py
```

Browser öffnet sich nicht automatisch. Gehe zu **http://localhost:5000**.

### 4. Bedienung

1. **PDFs hinzufügen** - Dateien in die Drop-Zone ziehen oder klicken zum Auswählen
2. **Reihenfolge ändern** - Dateien in der Liste per Drag & Drop verschieben
3. **Dateiname anpassen** - Automatischer Vorschlag basierend auf Dateinamen, manuell editierbar
4. **Speicherort wählen** - "Downloads" (Browser-Download) oder "Eigener Pfad" (direkt auf Festplatte)
5. **Zusammenfügen** klicken

### Features

- Drag & Drop Upload
- Seitenanzahl pro PDF
- Automatischer Namensvorschlag
- Reihenfolge per Drag & Drop ändern
- Speicherort: Downloads oder eigener Pfad
- Überschreibschutz (automatischer Suffix bei Namenskollision)
- Max. 200 MB Upload

## Tech Stack

- **Backend:** Python, Flask, pypdf
- **Frontend:** Vanilla HTML/CSS/JS (kein Build-Step)
