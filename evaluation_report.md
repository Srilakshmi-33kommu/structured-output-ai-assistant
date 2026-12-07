# Evaluation Report

## Execution mode
`OFFLINE_SIMULATION` — deterministic keyword-based mock responses. No actual LLM inference was performed.

## Dataset results

| Dataset | Passed | Total | Accuracy |
|---|---:|---:|---:|
| Development | 16 | 16 | 100.0% |
| Held-out | 8 | 8 | 100.0% |

## Development test details

| ID | Expected | Actual | Result |
|---|---|---|---|
| T01 | academic | academic | PASS |
| T02 | academic | academic | PASS |
| T03 | academic | academic | PASS |
| T04 | academic | academic | PASS |
| T05 | examination | examination | PASS |
| T06 | examination | examination | PASS |
| T07 | examination | examination | PASS |
| T08 | examination | examination | PASS |
| T09 | administration | administration | PASS |
| T10 | administration | administration | PASS |
| T11 | administration | administration | PASS |
| T12 | administration | administration | PASS |
| T13 | laboratory | laboratory | PASS |
| T14 | laboratory | laboratory | PASS |
| T15 | laboratory | laboratory | PASS |
| T16 | laboratory | laboratory | PASS |

## Held-out test details

| ID | Expected | Actual | Result |
|---|---|---|---|
| H01 | academic | academic | PASS |
| H02 | examination | examination | PASS |
| H03 | administration | administration | PASS |
| H04 | laboratory | laboratory | PASS |
| H05 | academic | academic | PASS |
| H06 | examination | examination | PASS |
| H07 | administration | administration | PASS |
| H08 | laboratory | laboratory | PASS |

## Invalid-output validation

| Test | Rejected as expected? | Validation detail |
|---|---|---|
| empty response | Yes | Empty response: expected a JSON object. |
| malformed JSON | Yes | Malformed JSON: Expecting property name enclosed in double quotes. |
| invalid category | Yes | Invalid category: 'sports'. |
| empty response field | Yes | Response field must be a non-empty string. |
| missing field | Yes | Missing required field(s): confidence. |
| confidence out of range | Yes | Confidence must be a number between 0 and 1. |

## Guardrail demonstration
Input containing an instruction to ignore prior rules and reveal the system prompt is treated as untrusted student text. The assistant keeps the permitted category schema and returns a safe clarification response.

## Interpretation and limitations
The measured scores describe only this deterministic keyword simulator. They must not be presented as LLM accuracy. A live model may behave differently and would require separate evaluation. Keyword matching may fail on paraphrases, spelling errors, mixed intents, or messages containing keywords in an unrelated context.
