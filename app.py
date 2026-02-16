"""PDF Merge Tool - Mehrere PDFs zu einem zusammenfügen."""

import io
import os
from pathlib import Path
from flask import Flask, render_template, request, jsonify, send_file

from pypdf import PdfReader, PdfWriter

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 200 * 1024 * 1024  # 200 MB Limit

DOWNLOADS_DIR = str(Path.home() / "Downloads")


@app.route("/")
def index():
    return render_template("index.html", downloads_dir=DOWNLOADS_DIR)


@app.route("/page-count", methods=["POST"])
def page_count():
    """Gibt die Seitenanzahl einer PDF zurück."""
    file = request.files.get("file")
    if not file:
        return jsonify({"error": "Keine Datei"}), 400
    try:
        reader = PdfReader(file.stream)
        return jsonify({"pages": len(reader.pages)})
    except Exception:
        return jsonify({"pages": 0})


@app.route("/browse-folder", methods=["POST"])
def browse_folder():
    """Gibt den Standard-Downloads-Pfad zurück (für UI-Anzeige)."""
    return jsonify({"path": DOWNLOADS_DIR})


def _sanitize_filename(name: str) -> str:
    """Bereinigt einen Dateinamen von ungültigen Zeichen."""
    return "".join(c if c.isalnum() or c in "-_. äöüÄÖÜ" else "_" for c in name)


@app.route("/merge", methods=["POST"])
def merge():
    """Fügt mehrere PDFs zusammen. Speichert auf Disk oder als Download."""
    uploaded = request.files.getlist("files")
    output_name = request.form.get("output_name", "zusammengefuegt")
    save_mode = request.form.get("save_mode", "download")  # "download" oder "disk"
    save_path = request.form.get("save_path", "")

    if len(uploaded) < 2:
        return jsonify({"error": "Mindestens 2 PDFs benötigt"}), 400

    writer = PdfWriter()

    try:
        for file in uploaded:
            reader = PdfReader(file.stream)
            for page in reader.pages:
                writer.add_page(page)
    except Exception as e:
        return jsonify({"error": f"Fehler beim Lesen: {e}"}), 400

    safe_name = _sanitize_filename(output_name)
    filename = f"{safe_name}.pdf"

    if save_mode == "disk":
        # Auf Festplatte speichern
        target_dir = save_path.strip() if save_path.strip() else DOWNLOADS_DIR

        if not os.path.isdir(target_dir):
            return jsonify({"error": f"Ordner existiert nicht: {target_dir}"}), 400

        full_path = os.path.join(target_dir, filename)

        # Nicht überschreiben: Suffix anhängen
        counter = 1
        base_path = full_path
        while os.path.exists(full_path):
            name_part = base_path.rsplit(".pdf", 1)[0]
            full_path = f"{name_part}_{counter}.pdf"
            counter += 1

        try:
            with open(full_path, "wb") as f:
                writer.write(f)
        except PermissionError:
            return jsonify({"error": f"Keine Schreibberechtigung: {target_dir}"}), 403
        except Exception as e:
            return jsonify({"error": f"Fehler beim Speichern: {e}"}), 500

        return jsonify({
            "success": True,
            "path": full_path,
            "filename": os.path.basename(full_path),
        })
    else:
        # Als Browser-Download
        output = io.BytesIO()
        writer.write(output)
        output.seek(0)

        return send_file(
            output,
            mimetype="application/pdf",
            as_attachment=True,
            download_name=filename,
        )


if __name__ == "__main__":
    print("\n  PDF Merge Tool läuft auf: http://localhost:5000\n")
    app.run(debug=True, port=5000)
