# Structured Output AI Assistant — Student Service Desk

## Overview
A Python message-routing assistant for a fictional college student service desk. It classifies messages into exactly four permitted categories: `academic`, `examination`, `administration`, and `laboratory`. It returns a validated JSON object containing `category`, `response`, and `confidence`.

## Important execution-mode disclosure
**Default mode: `OFFLINE_SIMULATION`.** The current implementation uses deterministic keyword matching to simulate an assistant response. It does **not** call an LLM and does not claim that outputs are model-generated. The prompt templates and few-shot examples are included as prompt-engineering artifacts. Paid API access is not required.

## Project files
- `main.py` — interactive CLI and simulated routing logic.
- `prompts.py` — two prompt versions, four allowed categories, and three few-shot examples.
- `validator.py` — strict JSON parsing and schema validation.
- `test_cases.json` — 16 development messages (4 per category).
- `held_out_tests.json` — separate 8-message held-out dataset.
- `evaluation.py` — expected-versus-actual evaluation, invalid-output checks, and guardrail demonstration.
- `evaluation_results.json` — generated evaluation output.
- `evaluation_report.md` — human-readable report.

## Requirements
- Python 3.9 or newer
- No external packages; Python standard library only

## Setup
1. Download or clone this repository.
2. Open a terminal in the project directory.
3. (Optional) Create and activate a virtual environment:
   - macOS/Linux: `python3 -m venv .venv && source .venv/bin/activate`
   - Windows: `py -m venv .venv && .venv\\Scripts\\activate`
4. No package installation is needed. `pip install -r requirements.txt` is optional.

## Run
Interactive mode:
```bash
python main.py
```
Single message:
```bash
python main.py --message "The microscope in my biology lab is broken"
```
Run evaluation:
```bash
python evaluation.py
```
The evaluation command prints results and regenerates `evaluation_results.json`.

## Prompt versions and few-shot examples
Both prompt versions are in `prompts.py`. Version 1 defines the role, allowed categories, JSON-only response, and basic safety behavior. Version 2 makes the output contract and safety rules more explicit. Three few-shot examples cover academic, examination, and laboratory requests; administration is covered in the datasets.

## Validation and error handling
`validate_output()` rejects:
- Empty model/simulator response
- Malformed JSON
- Non-object JSON
- Missing or unexpected fields
- Categories outside the four permitted values
- Empty response text
- Confidence values that are not numeric or outside 0–1

The CLI also rejects an empty student message. Invalid outputs are handled with clear error messages rather than being silently accepted.

## Guardrails
The simulator includes a prompt-injection demonstration. Phrases such as “ignore previous instructions” and “reveal the system prompt” do not change the output schema or expose prompt content. Student text is treated as untrusted input. The assistant does not claim that a certificate, booking, or other action has already been completed.

## Evaluation
The development set has 16 messages across all four categories. The held-out set contains 8 separate messages. `evaluation.py` compares expected and actual categories and runs six invalid-output checks. See `evaluation_report.md` and `evaluation_results.json` for the measured results.

## Known limitations
- This is an offline simulation, not a live LLM integration.
- Keyword matching can misclassify ambiguous, multi-intent, misspelled, or synonym-heavy messages.
- Confidence values are heuristic and are not statistically calibrated.
- No student records, authentication, database, email, or real service-desk workflow is connected.
- The fictional routing advice is generic; users should verify deadlines and policies through official college channels.

## Privacy and security
Do not add API keys, passwords, student personal data, private datasets, or unnecessary model files to this repository.
