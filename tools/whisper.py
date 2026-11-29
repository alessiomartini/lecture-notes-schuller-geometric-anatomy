"""Transcribe uncaptioned lectures locally with faster-whisper large-v3 (CPU int8; the MX150 GPU has too
little memory). Writes materials/transcripts/raw/NNN-<id>.whisper.txt as 'seconds<TAB>text' lines,
which tools/transcripts.py turns into CXX-VYY.txt.
Run: python -I -X utf8 tools/whisper.py materials/audio/002-AAJB9l-HAZs.webm [more files]
"""
import os, sys
from pathlib import Path
from faster_whisper import WhisperModel

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT.parent / 'yt-transcripts'))  # shared core (private repo alessiomartini/yt-transcripts)
from whisper_core import transcribe

# large-v3 on this CPU runs at ~0.25x real time (~7 h per lecture); distil-large-v3 (English only) is much
# faster. Choose with WHISPER_MODEL=large-v3|distil-large-v3 (default distil-large-v3).
MODEL = os.environ.get('WHISPER_MODEL', 'distil-large-v3')
model = WhisperModel(MODEL, device='cpu', compute_type='int8', cpu_threads=8)
# Names the model tends to mishear; whisper uses the prompt as preceding context.
PROMPT = ('Lecture by Frederic Schuller on the geometric anatomy of theoretical physics: '
          'propositional logic, predicates, ZFC axioms, Hausdorff, Riemann, Lie, Cauchy, Banach.')
for a in sys.argv[1:]:
    a = Path(a)
    transcribe(model, a, ROOT / 'materials/transcripts/raw' / (a.stem + '.whisper.txt'), 'en', PROMPT)
