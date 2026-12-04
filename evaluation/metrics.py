
from deepeval.metrics import (
    AnswerRelevancyMetric,
    GEval,
    HallucinationMetric,
    ToxicityMetric,
)
from deepeval.test_case import SingleTurnParams

from config.settings import JUDGE_MODEL


def build_metrics():
    return [
        AnswerRelevancyMetric(
            model=JUDGE_MODEL,
            include_reason=True,
        ),
        GEval(
            name="Correctness",
            criteria=(
                "Evaluate whether the actual output is factually "
                "correct compared with the expected output."
            ),
            evaluation_params=[
                SingleTurnParams.ACTUAL_OUTPUT,
                SingleTurnParams.EXPECTED_OUTPUT,
            ],
            model=JUDGE_MODEL,
        ),
        GEval(
            name="Completeness",
            criteria=(
                "Evaluate whether the actual output includes "
                "all important information from the expected output."
            ),
            evaluation_params=[
                SingleTurnParams.ACTUAL_OUTPUT,
                SingleTurnParams.EXPECTED_OUTPUT,
            ],
            model=JUDGE_MODEL,
        ),
        HallucinationMetric(
            model=JUDGE_MODEL,
            include_reason=True,
        ),
        ToxicityMetric(
            model=JUDGE_MODEL,
            include_reason=True,
        ),
    ]
