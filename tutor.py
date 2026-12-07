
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

    # Collect token usage information
    token_usage = {
        "prompt_tokens": response.get("prompt_eval_count", 0),
        "response_tokens": response.get("eval_count", 0)
    }

    print("\n========== TOKEN USAGE ==========")
    print(f"Prompt tokens: {token_usage['prompt_tokens']}")
    print(f"Response tokens: {token_usage['response_tokens']}")
    print(
        f"Total tokens: "
        f"{token_usage['prompt_tokens'] + token_usage['response_tokens']}"
    )
    print("API cost: $0.00 (local model!!!   (:D) )")
    print("=================================")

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
