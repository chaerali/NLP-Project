"""Download and verify the Hugging Face models used by the NLP notebooks."""

from pathlib import Path
from transformers import AutoModelForSequenceClassification, AutoTokenizer

MODELS = (
    "MilaNLProc/bert-base-uncased-ear-misogyny",
    "MilaNLProc/bert-base-uncased-ear-misogyny-italian",
)

cache_dir = Path(__file__).resolve().parent / "models"
cache_dir.mkdir(parents=True, exist_ok=True)

for model_name in MODELS:
    model_dir = cache_dir / model_name.split("/")[-1]
    model_dir.mkdir(parents=True, exist_ok=True)
    print(f"Downloading {model_name}...")
    tokenizer = AutoTokenizer.from_pretrained(model_name, cache_dir=str(cache_dir))
    model = AutoModelForSequenceClassification.from_pretrained(model_name, cache_dir=str(cache_dir))
    tokenizer.save_pretrained(model_dir)
    model.save_pretrained(model_dir)
    print(f"Saved: {model_dir}")
