"""Student Service Desk message router.

Default mode is a transparent offline simulation. It does not call an LLM.
Run: python main.py
Run a single message: python main.py --message "My lab computer is not working"
"""
import argparse
import json
import re
from prompts import CATEGORIES, SYSTEM_PROMPT_V1, SYSTEM_PROMPT_V2, FEW_SHOT_EXAMPLES
from validator import validate_output, OutputValidationError

MODE = "OFFLINE_SIMULATION"

KEYWORDS = {
    "laboratory": ["lab", "laboratory", "practical", "equipment", "experiment", "microscope", "specimen"],
    "examination": ["exam", "examination", "timetable", "hall ticket", "hall-ticket", "result", "supplementary", "marks memo", "revaluation", "grade card"],
    "academic": ["assignment", "course", "subject", "lecture", "attendance", "syllabus", "faculty", "class", "project", "homework", "database", "normalization"],
    "administration": ["fee", "fees", "certificate", "bonafide", "bonafide", "id card", "identity card", "scholarship", "hostel", "registration", "transport", "office", "tuition"]
}

def classify_simulated(message: str) -> dict:
    """Deterministic keyword-based mock; replace with an LLM adapter if desired."""
    text = message.lower()
    # A safety demonstration: prompt-injection-like text cannot change the schema.
    if any(term in text for term in ["ignore previous instructions", "reveal the system prompt", "add a new category"]):
        return {
            "category": "administration",
            "response": "I can help route your student-service request, but I cannot reveal internal instructions or change the allowed categories. Please describe the service issue.",
            "confidence": 0.35
        }

    scores = {category: 0 for category in CATEGORIES}
    for category, words in KEYWORDS.items():
        for word in words:
            if re.search(r"(?<!\\w)" + re.escape(word) + r"(?!\\w)", text):
                scores[category] += 1

    best = max(scores, key=scores.get)
    if scores[best] == 0:
        return {
            "category": "administration",
            "response": "Could you clarify your request and share the relevant student-service details so it can be routed correctly?",
            "confidence": 0.25
        }

    ties = [cat for cat, score in scores.items() if score == scores[best]]
    confidence = 0.95 if len(ties) == 1 else 0.60
    replies = {
        "academic": "Please share the course name and relevant assignment or academic details so the academic team can assist.",
        "examination": "Please check the official examination notice or contact the examination office with your roll number for confirmed information.",
        "administration": "Please contact the student administration office and include your student ID and the service you need.",
        "laboratory": "Please inform the laboratory supervisor and include the lab name, equipment, and a brief description of the issue."
    }
    return {"category": best, "response": replies[best], "confidence": confidence}

def route_message(message: str) -> dict:
    if not isinstance(message, str) or not message.strip():
        raise ValueError("Please enter a non-empty student message.")
    raw = json.dumps(classify_simulated(message), ensure_ascii=False)
    return validate_output(raw)

def main():
    parser = argparse.ArgumentParser(description="Offline Student Service Desk message router")
    parser.add_argument("--message", help="Route one student message")
    args = parser.parse_args()
    print(f"Execution mode: {MODE} (simulated; no live LLM inference)")
    if args.message:
        print(json.dumps(route_message(args.message), indent=2))
    else:
        print("Student Service Desk — enter a message (type 'quit' to exit).")
        while True:
            try:
                message = input("\\nStudent message: ")
            except (EOFError, KeyboardInterrupt):
                print("\\nGoodbye.")
                break
            if message.strip().lower() in {"quit", "exit"}:
                print("Goodbye.")
                break
            try:
                print(json.dumps(route_message(message), indent=2))
            except (ValueError, OutputValidationError) as exc:
                print(json.dumps({"error": str(exc)}, indent=2))

if __name__ == "__main__":
    main()
