
from tutor import (
    explain_concept,
    generate_example,
    debug_code,
    create_exercise,
    provide_feedback
)

from intent import detect_intent


def main():
    print("================================")
    print("       PYTHON TUTOR AI")
    print("================================")
    print("Ask me anything about Python!")
    print("Type 'exit' to quit.")

    while True:
        question = input("\nYou: ")

        if question.lower() == "exit":
            print("Thanks for using Python Tutor AI!")
            break

        # Detect what kind of help the student needs
        intent = detect_intent(question)

        print(f"\nDetected intent: {intent}")

        # Select the appropriate tutoring function
        if intent == "concept":
            response = explain_concept(question)

        elif intent == "example":
            response = generate_example(question)

        elif intent == "debug":
            response = debug_code(question)

        elif intent == "exercise":
            response = create_exercise(question)

        elif intent == "feedback":
            response = provide_feedback(question)

        print("\n========== TUTOR RESPONSE ==========")
        print(response)
        print("====================================")


if __name__ == "__main__":
    main()
