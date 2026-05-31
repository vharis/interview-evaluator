# Interview Transcriber & Analyzer

A local web app that transcribes interview video/audio files using [faster-whisper](https://github.com/SYSTRAN/faster-whisper) and analyzes the transcript with a locally-running LLM via [Ollama](https://ollama.com). Everything runs offline after the initial model download.

## Overview

Upload an interview recording and the app will:

1. **Transcribe** the audio using a Whisper model (runs on CPU, no GPU required)
2. **Analyze** the transcript with an Ollama LLM — producing an executive summary, Q&A table, and technical evaluation
3. **Save** both the transcript and the analysis report as Markdown files

Results are streamed live in the browser as they are generated. Previously transcribed files are cached so you can re-run analysis without re-transcribing.

The default evaluation prompt is tuned for **Guidewire PolicyCenter** technical interviews (GOSU, PCF, Data Model, Integration Framework), but a custom evaluation file can be supplied via the UI.

## Screenshots

**Upload screen** — drag-and-drop audio/video files, optionally attach a custom evaluation prompt, then pick your Whisper and Ollama models:

![Upload screen](docs/screenshots/01_upload_screen.png)

**Model configuration** — Whisper model selector (quality vs. speed trade-off) and Ollama model picker auto-populated from your local Ollama installation:

![Model configuration](docs/screenshots/02_model_config.png)

## Sample output

![1780200377192](image/README/1780200377192.png)


## Prerequisites

| Requirement                        | Version            |
| ---------------------------------- | ------------------ |
| Python                             | 3.10+              |
| [Ollama](https://ollama.com/download) | latest             |
| ffmpeg                             | any recent version |

Install ffmpeg:

```bash
# macOS
brew install ffmpeg

# Ubuntu / Debian
sudo apt install ffmpeg
```

## Installation

```bash
# 1. Clone the repository
git clone <repo-url>
cd interviews

# 2. Create and activate a virtual environment (recommended)
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 3. Install Python dependencies
pip install -r requirements.txt

# 4. Download Whisper models (requires internet, one-time setup)
python download_models.py            # downloads all 5 models (~5 GB total)
python download_models.py base small # or download specific models only
```

Available Whisper models and their sizes:

| Model        | Size    | Notes                            |
| ------------ | ------- | -------------------------------- |
| `tiny`     | ~75 MB  | Fastest, lowest accuracy         |
| `base`     | ~145 MB | Good balance for most interviews |
| `small`    | ~465 MB | Better accuracy                  |
| `medium`   | ~1.5 GB | High accuracy                    |
| `large-v3` | ~3.0 GB | Best accuracy, slowest           |

```bash
# 5. Pull at least one Ollama model
ollama pull mistral       # ~4 GB, recommended default
ollama pull llama3        # alternative
```

## Running the App

```bash
python3 app.py
```

Open [http://127.0.0.1:8080](http://127.0.0.1:8080) in your browser.

## Usage

1. Upload a video or audio file (`.mov`, `.mp4`, `.mp3`, `.wav`, etc.)
2. Select a **Whisper model** for transcription and an **Ollama model** for analysis
3. Optionally paste a custom evaluation prompt
4. Click **Process** — transcription and analysis stream live in the UI
5. Download the generated report from the `reports/` directory

If a transcript already exists for a file, the app offers to skip re-transcription and jump straight to analysis.

## Project Structure

```
interviews/
├── app.py                # Flask app and processing worker
├── download_models.py    # One-time Whisper model downloader
├── requirements.txt
├── templates/
│   └── index.html        # Single-page UI
├── input/                # Place source video/audio files here
├── transcrits/           # Auto-saved transcripts (Markdown)
├── reports/              # Auto-saved analysis reports (Markdown)
└── evaluations/          # Custom evaluation prompt files
```

## Dependencies

- **Flask** — web server
- **faster-whisper** — local speech-to-text (CPU-friendly)
- **ollama** — Python client for local LLM inference
