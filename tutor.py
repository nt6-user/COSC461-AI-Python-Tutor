import ollama
import prompts


def ask_tutor(question, prompt):
    response = ollama.chat(
        model="qwen3:4b",
        messages=[
            {
                "role": "system",
                "content": prompts.SYSTEM_PROMPT + "\n" + prompt
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )

    return response["message"]["content"]


def explain_concept(question):
    return ask_tutor(question, prompts.CONCEPT_PROMPT)


def generate_example(question):
    return ask_tutor(question, prompts.EXAMPLE_PROMPT)


def debug_code(question):
    return ask_tutor(question, prompts.DEBUG_PROMPT)


def create_exercise(question):
    return ask_tutor(question, prompts.EXERCISE_PROMPT)


def provide_feedback(question):
    return ask_tutor(question, prompts.FEEDBACK_PROMPT)