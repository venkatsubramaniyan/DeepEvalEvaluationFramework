
import json
from pathlib import Path

from config.settings import DATASET_PATH
from pipelines.run_evaluation import load_test_cases


def test_dataset_has_15_samples():
    test_cases = load_test_cases()

    assert len(test_cases) == 15


def test_dataset_required_fields():
    dataset_path = Path(DATASET_PATH)

    with dataset_path.open("r", encoding="utf-8") as file:
        samples = [
            json.loads(line)
            for line in file
            if line.strip()
        ]

    required_fields = {
        "test_id",
        "input",
        "actual_output",
        "expected_output",
        "context",
    }

    for sample in samples:
        assert required_fields.issubset(sample)
        assert all(sample[field] for field in required_fields)


def test_dataset_has_unique_ids():
    dataset_path = Path(DATASET_PATH)

    with dataset_path.open("r", encoding="utf-8") as file:
        samples = [
            json.loads(line)
            for line in file
            if line.strip()
        ]

    test_ids = [sample["test_id"] for sample in samples]

    assert len(test_ids) == len(set(test_ids))
