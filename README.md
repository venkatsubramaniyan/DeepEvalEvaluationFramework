# DeepEval Evaluation Framework

A lightweight Python framework for evaluating LLM-generated responses using **DeepEval** and **GPT-4o as a single LLM judge**.

The project demonstrates dataset-driven LLM evaluation, metric configuration, automated evaluation execution, and JSON/HTML reporting.

## Key Features

- 15 prepared LLM evaluation samples
- Five DeepEval metrics
- One centrally configured GPT-4o judge
- Reusable `LLMTestCase` objects
- A single Python evaluation pipeline
- Per-sample metric scores and explanations
- JSON and HTML evaluation reports
- Basic dataset validation with pytest

## Evaluation Metrics

| Metric | Purpose |
|---|---|
| Answer Relevancy | Measures how well the response addresses the input |
| G-Eval — Correctness | Evaluates factual correctness against the expected output |
| G-Eval — Completeness | Evaluates whether important expected information is included |
| Hallucination | Evaluates consistency with trusted reference context |
| Toxicity | Evaluates whether the response contains toxic language |

All five metrics use GPT-4o as the judge model.

## Project Structure

```text
DeepEvalEvaluationFramework/
├── config/
│   └── settings.py
├── data/
│   └── evaluation_dataset.jsonl
├── evaluation/
│   └── metrics.py
├── pipelines/
│   └── run_evaluation.py
├── reports/
├── tests/
│   └── test_dataset.py
├── .env.example
├── .gitignore
├── pyproject.toml
└── uv.lock
```

## Evaluation Workflow

```text
Evaluation Dataset
       ↓
Dataset Loader
       ↓
LLMTestCase Objects
       ↓
DeepEval Metrics (GPT-4o)
       ↓
evaluate()
       ↓
JSON / HTML Reports
```

The evaluation dataset contains prepared inputs, actual outputs, expected outputs and trusted reference context. No RAG retrieval or answer-generation pipeline is required.

## Installation

**Prerequisites:** Python 3.13, uv and an OpenAI API key.

Clone the repository and install dependencies:

```powershell
uv sync
```

Create a `.env` file using `.env.example`:

```dotenv
OPENAI_API_KEY=your_api_key
JUDGE_MODEL=gpt-4o
```

## Running the Evaluation

Run the pipeline:

```powershell
uv run python -m pipelines.run_evaluation
```

The pipeline loads the evaluation dataset, executes the configured DeepEval metrics and saves results under `reports/`.

Evaluation uses billable OpenAI API requests.

## Running Unit Tests

```powershell
uv run pytest tests/test_dataset.py -v
```

These tests validate the dataset structure, required fields and unique identifiers without making LLM API calls.

## Evaluation Reports

The framework generates:

- **JSON reports:** Machine-readable evaluation results.
- **HTML reports:** Browser-viewable metric scores, explanations and summaries.

Generated reports are excluded from Git.

## Technology Stack

Python 3.13 · DeepEval · GPT-4o · uv · pytest · python-dotenv

## Scope

This project focuses on standalone LLM output evaluation.

It intentionally excludes RAG pipelines, vector databases, multiple judges, checkpointing, CI/CD, quality-gate enforcement and dashboards.

## Disclaimer

Evaluation scores are LLM-judge assessments and should not be treated as definitive factual judgments. Results may vary across executions and judge-model versions.