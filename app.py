import os
import re
import glob
import json
import time
import uuid
import queue
import tempfile
import threading
from datetime import datetime
from flask import Flask, render_template, request, Response, jsonify

app = Flask(__name__)
UPLOAD_FOLDER  = tempfile.mkdtemp()
TRANSCRITS_DIR = os.path.join(os.path.dirname(__file__), "transcrits")
REPORTS_DIR    = os.path.join(os.path.dirname(__file__), "reports")
os.makedirs(TRANSCRITS_DIR, exist_ok=True)
os.makedirs(REPORTS_DIR,    exist_ok=True)
jobs: dict = {}

# Combined summary + evaluation prompt (used when no custom eval file is provided)
ANALYSIS_PROMPT = """You are an expert interview coach and Guidewire technical evaluator.

Given the interview transcript, produce the following sections in order:

---

## Executive Summary

**Overview:** 1–2 sentences on what the interview covered and the candidate's overall impression.

**Key Topics Discussed:**
- [bullet each major subject area]

**Strengths:**
- [bullet things the candidate did well]

**Areas for Improvement:**
- [bullet specific gaps or weak points]

**Overall Impression:** One direct verdict on readiness for a Guidewire PolicyCenter role.

---

## Q&A Table

Extract every question-answer exchange. Output STRICTLY this table, no preamble:

| Question | My Answer | Context/Topic |
|----------|-----------|---------------|
| [question] | [answer] | [topic] |

---

## Technical Evaluation

**Tone / Confidence:** X/10
**Technical Accuracy:** X/10

### Detailed Breakdown

For EVERY question: evaluate the answer with zero leniency. Focus on technical depth, Guidewire best practices (GOSU, Data Model, PCF, Integration Framework), and communication.

For every sub-optimal answer provide a **Model Expert Answer** using professional terminology (PCF, Entity Extensions, Rules Engine, Workflow, GOSU scripting, Integration Framework).

Security constraint: stay entirely within local context. No external links."""

_SENTINEL = object()


# ── Helpers ───────────────────────────────────────────────────────────────────

def _safe_stem(filename: str) -> str:
    return re.sub(r"[^\w\-]", "_", os.path.splitext(filename)[0])


def _find_existing_transcript(filename: str) -> str | None:
    matches = glob.glob(os.path.join(TRANSCRITS_DIR, f"{_safe_stem(filename)}_*.md"))
    return sorted(matches)[-1] if matches else None


def _read_transcript_from_file(path: str) -> str:
    with open(path, encoding="utf-8") as fh:
        content = fh.read()
    m = re.search(r"## Raw Transcript\n\n(.*?)\n\n---", content, re.DOTALL)
    return m.group(1).strip() if m else ""


def _save_report(original_filename: str, analysis: str,
                 whisper_model: str, ollama_model: str) -> str:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_path  = os.path.join(REPORTS_DIR,
                             f"report_{_safe_stem(original_filename)}_{timestamp}.md")
    content = (
        f"# {os.path.splitext(original_filename)[0]} — AI Analysis Report\n\n"
        f"**File:** {original_filename}  \n"
        f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  \n"
        f"**Whisper model:** {whisper_model}  \n"
        f"**Ollama model:** {ollama_model}\n\n"
        f"---\n\n"
        f"{analysis}\n"
    )
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(content)
    return out_path


def _save_transcript(original_filename: str, transcript: str,
                     analysis: str, whisper_model: str, ollama_model: str) -> str:
    safe_model = re.sub(r"[^\w\-]", "_", whisper_model)
    timestamp  = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_path   = os.path.join(TRANSCRITS_DIR,
                              f"{_safe_stem(original_filename)}_{safe_model}_{timestamp}.md")
    content = (
        f"# {os.path.splitext(original_filename)[0]} — Interview Transcript & Analysis\n\n"
        f"**File:** {original_filename}  \n"
        f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  \n"
        f"**Whisper model:** {whisper_model}  \n"
        f"**Ollama model:** {ollama_model}\n\n"
        f"---\n\n"
        f"## Raw Transcript\n\n"
        f"{transcript}\n\n"
        f"---\n\n"
        f"## AI Analysis\n\n"
        f"{analysis}\n"
    )
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(content)
    return out_path


# ── Worker ────────────────────────────────────────────────────────────────────

def _worker(job: dict, q: queue.Queue) -> None:
    def put(data: dict) -> None:
        q.put(json.dumps(data))

    filepath           = job.get("filepath", "")
    original_filename  = job["filename"]
    whisper_model_name = job["whisper_model"]
    ollama_model_name  = job["ollama_model"]
    cached_transcript  = job.get("cached_transcript", "")
    cached_file        = job.get("cached_file", "")
    evaluation_content = job.get("evaluation_content", "").strip()

    full_transcript = ""
    full_analysis   = ""

    try:
        import ollama
    except ImportError:
        put({"type": "error", "message": "ollama not installed. Run: pip install ollama"})
        q.put(_SENTINEL)
        return

    try:
        # ── Transcription (or cache hit) ───────────────────────────────────
        if cached_transcript:
            full_transcript = cached_transcript
            put({"type": "transcript_cached", "text": full_transcript, "file": cached_file})
            put({"type": "phase_time", "phase": "transcribe", "elapsed": 0})
        else:
            put({"type": "phase", "phase": "transcribing",
                 "message": f"Loading Whisper model '{whisper_model_name}'…"})
            try:
                from faster_whisper import WhisperModel
            except ImportError:
                put({"type": "error",
                     "message": "faster-whisper not installed. Run: pip install faster-whisper"})
                return

            t0 = time.time()
            try:
                wmodel = WhisperModel(whisper_model_name, device="cpu", compute_type="int8",
                                      local_files_only=True)
            except Exception:
                put({"type": "error",
                     "message": (
                         f"Whisper model '{whisper_model_name}' is not cached locally. "
                         f"Download it once (with internet) by running: "
                         f"python -c \"from faster_whisper import WhisperModel; "
                         f"WhisperModel('{whisper_model_name}', device='cpu', compute_type='int8')\""
                     )})
                return
            put({"type": "phase", "phase": "transcribing",
                 "message": "Transcribing audio… (this may take a while)"})

            segments, _info = wmodel.transcribe(filepath, beam_size=5)
            chunks: list[str] = []
            for seg in segments:
                text = seg.text.strip()
                if text:
                    chunks.append(text)
                    put({"type": "transcript_chunk", "text": text + " "})

            full_transcript = " ".join(chunks)
            put({"type": "transcript_done"})
            put({"type": "phase_time", "phase": "transcribe",
                 "elapsed": round(time.time() - t0, 1)})

            if not full_transcript.strip():
                put({"type": "error",
                     "message": "Transcription produced no text. "
                                 "Check the file has audible speech and ffmpeg is installed."})
                return

        # ── Analysis (summary + evaluation in one pass) ────────────────────
        put({"type": "phase", "phase": "analyzing",
             "message": f"Analyzing with '{ollama_model_name}'…"})

        if evaluation_content:
            full_prompt = (
                "First write an executive summary of this interview "
                "(overview, key topics, strengths, areas for improvement, overall impression).\n\n"
                "Then apply this evaluation criteria:\n\n"
                f"{evaluation_content}\n\n"
                f"---\nTRANSCRIPT:\n{full_transcript}\n---\n\n"
                "Produce the summary first, then the full evaluation."
            )
        else:
            full_prompt = (
                f"{ANALYSIS_PROMPT}\n\n"
                f"---\nTRANSCRIPT:\n{full_transcript}\n---\n\n"
                "Produce the complete analysis as specified above."
            )

        t1 = time.time()
        analysis_parts: list[str] = []
        try:
            for chunk in ollama.generate(
                model=ollama_model_name, prompt=full_prompt, stream=True
            ):
                token = chunk.response if hasattr(chunk, "response") else chunk.get("response", "")
                if token:
                    analysis_parts.append(token)
                    put({"type": "analysis_chunk", "text": token})
        except Exception as exc:
            put({"type": "error", "message": f"Ollama error: {exc}"}); return

        full_analysis = "".join(analysis_parts)
        put({"type": "phase_time", "phase": "analyze", "elapsed": round(time.time() - t1, 1)})

        # ── Save ──────────────────────────────────────────────────────────
        saved_path  = _save_transcript(original_filename, full_transcript,
                                       full_analysis, whisper_model_name, ollama_model_name)
        report_path = _save_report(original_filename, full_analysis,
                                   whisper_model_name, ollama_model_name)
        put({"type": "saved",  "path": saved_path})
        put({"type": "report", "path": report_path})
        put({"type": "done"})

    except Exception as exc:
        put({"type": "error", "message": str(exc)})
    finally:
        if filepath:
            try:
                os.remove(filepath)
            except OSError:
                pass
        jobs.pop(job.get("_id", ""), None)
        q.put(_SENTINEL)


# ── Routes ────────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/ollama-models")
def get_ollama_models():
    try:
        import ollama
        names = [m.model for m in ollama.list().models]
        return jsonify({"models": names})
    except Exception as exc:
        return jsonify({"models": [], "error": str(exc)})


@app.route("/api/check-transcript")
def check_transcript():
    filename = request.args.get("filename", "")
    existing = _find_existing_transcript(filename)
    if existing:
        return jsonify({"exists": True, "file": os.path.basename(existing)})
    return jsonify({"exists": False})


@app.route("/api/upload", methods=["POST"])
def upload():
    if "file" not in request.files:
        return jsonify({"error": "No file provided"}), 400
    f = request.files["file"]
    if not f.filename:
        return jsonify({"error": "No filename"}), 400

    job_id = str(uuid.uuid4())
    ext    = os.path.splitext(f.filename)[1].lower() or ".tmp"
    path   = os.path.join(UPLOAD_FOLDER, f"{job_id}{ext}")
    f.save(path)

    jobs[job_id] = {
        "_id":               job_id,
        "filepath":          path,
        "filename":          f.filename,
        "whisper_model":     request.form.get("whisper_model", "base"),
        "ollama_model":      request.form.get("ollama_model", "mistral"),
        "cached_transcript": "",
        "cached_file":       "",
        "evaluation_content": request.form.get("evaluation_content", ""),
    }
    return jsonify({"job_id": job_id})


@app.route("/api/skip-upload", methods=["POST"])
def skip_upload():
    filename = request.form.get("filename", "")
    existing = _find_existing_transcript(filename)
    if not existing:
        return jsonify({"error": f"No saved transcript found for '{filename}'"}), 404

    job_id = str(uuid.uuid4())
    jobs[job_id] = {
        "_id":               job_id,
        "filepath":          "",
        "filename":          filename,
        "whisper_model":     "cached",
        "ollama_model":      request.form.get("ollama_model", "mistral"),
        "cached_transcript": _read_transcript_from_file(existing),
        "cached_file":       os.path.basename(existing),
        "evaluation_content": request.form.get("evaluation_content", ""),
    }
    return jsonify({"job_id": job_id, "cached": True, "cached_file": os.path.basename(existing)})


@app.route("/api/process/<job_id>")
def process_stream(job_id):
    if job_id not in jobs:
        return jsonify({"error": "Job not found"}), 404

    event_queue: queue.Queue = queue.Queue()
    threading.Thread(target=_worker, args=(jobs[job_id], event_queue), daemon=True).start()

    def generate():
        while True:
            try:
                item = event_queue.get(timeout=10)
                if item is _SENTINEL:
                    return
                yield f"data: {item}\n\n"
            except queue.Empty:
                yield ": keepalive\n\n"

    return Response(generate(), mimetype="text/event-stream",
                    headers={"Cache-Control": "no-cache",
                             "X-Accel-Buffering": "no",
                             "Connection": "keep-alive"})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080, debug=False, threaded=True)
