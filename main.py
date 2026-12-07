from tutor import ask_tutor

def main():

    print("================================")
    print("       PYTHON TUTOR AI")
    print("================================")
    print("Ask me anything about Python!")
    print("Type 'exit' to quit.")

    while True:
        question = input("\nYou: ")

        if question.lower() == "exit":
            print("Goodbye!")
            break

        response = ask_tutor(question)

        print("\nTutor:")
        print(response)

main()