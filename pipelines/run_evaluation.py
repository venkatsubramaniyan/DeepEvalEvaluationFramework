
import json
from pathlib import Path

from deepeval import evaluate
from deepeval.evaluate import CacheConfig, DisplayConfig
from deepeval.test_case import LLMTestCase

from config.settings import DATASET_PATH, REPORTS_DIR
from evaluation.metrics import build_metrics


def load_test_cases() -> list[LLMTestCase]:
    test_cases = []

    with Path(DATASET_PATH).open("r", encoding="utf-8") as file:
        for line in file:
            if not line.strip():
                continue

            sample = json.loads(line)

            test_cases.append(
                LLMTestCase(
                    input=sample["input"],
                    actual_output=sample["actual_output"],
                    expected_output=sample["expected_output"],
                    context=sample["context"],
                )
            )

    if not test_cases:
        raise ValueError("Evaluation dataset cannot be empty")

    return test_cases


def run_evaluation() -> None:
    test_cases = load_test_cases()
    metrics = build_metrics()

    print(f"Loaded {len(test_cases)} evaluation samples")
    print(f"Running {len(metrics)} DeepEval metrics")

    evaluate(
        test_cases=test_cases,
        metrics=metrics,
        cache_config=CacheConfig(
            use_cache=False,
            write_cache=False,
        ),
        display_config=DisplayConfig(
            results_folder=REPORTS_DIR,
            file_type="html",
            file_output_dir=REPORTS_DIR,
        ),
    )

    print(f"Evaluation results saved under {REPORTS_DIR}/")


if __name__ == "__main__":
    run_evaluation()
