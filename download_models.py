"""
One-time script to pre-download all Whisper models from HuggingFace Hub.
Run this once with internet access; after that the app works fully offline.

Usage:
    python download_models.py              # downloads all 5 models
    python download_models.py base small   # downloads specific models only
"""

import sys
import time

MODELS = ["tiny", "base", "small", "medium", "large-v3"]

# Approximate sizes for user info
SIZES = {
    "tiny":    "~75 MB",
    "base":    "~145 MB",
    "small":   "~465 MB",
    "medium":  "~1.5 GB",
    "large-v3":"~3.0 GB",
}

def download(model_name: str) -> None:
    print(f"\n{'─'*50}")
    print(f"  Model  : {model_name}")
    print(f"  Size   : {SIZES.get(model_name, '?')}")
    print(f"  Status : downloading / verifying cache…")
    t0 = time.time()
    try:
        from faster_whisper import WhisperModel
        WhisperModel(model_name, device="cpu", compute_type="int8")
        elapsed = time.time() - t0
        print(f"  Result : ✓ cached  ({elapsed:.1f}s)")
    except Exception as exc:
        print(f"  Result : ✗ FAILED — {exc}")

if __name__ == "__main__":
    targets = sys.argv[1:] if sys.argv[1:] else MODELS

    invalid = [m for m in targets if m not in MODELS]
    if invalid:
        print(f"Unknown model(s): {invalid}")
        print(f"Valid choices   : {MODELS}")
        sys.exit(1)

    print(f"\nDownloading {len(targets)} Whisper model(s): {targets}")
    print("Models are cached in ~/.cache/huggingface/hub/")
    print("Once downloaded, the app runs fully offline.\n")

    for m in targets:
        download(m)

    print(f"\n{'─'*50}")
    print("Done. All requested models are cached locally.")
