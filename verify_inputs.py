"""Verify the NLP intermediate CSV inputs and report exactly what is missing."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent
required = (
    "notebooks/English_top_2000.csv",
    "notebooks/Canzoni_Italiane_2000.csv",
    "notebooks/song_top2000_preprocessed.csv",
    "notebooks/english_2000.csv",
    "notebooks/italiane_2000.csv",
    "notebooks/final.csv",
    "notebooks/final_italiane_2000.csv",
    "notebooks/final_english_2000.csv",
    "notebooks/final_75th.csv",
)

missing = [name for name in required if not (ROOT / name).is_file()]
for name in required:
    path = ROOT / name
    print(("FOUND" if path.is_file() else "MISSING") + ": " + name)

if missing:
    raise SystemExit("Run the preprocessing/model notebooks to create missing intermediate CSV files or restore the original source corpus.")
