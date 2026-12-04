import os

from dotenv import load_dotenv

load_dotenv()

JUDGE_MODEL = os.getenv("JUDGE_MODEL", "gpt-4o")

DATASET_PATH = "data/evaluation_dataset.jsonl"
REPORTS_DIR = "reports"