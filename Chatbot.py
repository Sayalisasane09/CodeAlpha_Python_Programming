def rule_based_chatbot():
    print("--- Rule-Based Chatbot ---")
    print("Hello! I am a simple assistant. Type 'bye' to exit the chat.\n")

    responses = {
        "hello": "Hi!! How can I help you today?",
        "hi": "Hello! Hope you are having a wonderful day.",
        "how are you": "I'm doing well, thank you! I am a script running smoothly.",
        "what is your name": "I am the CodeAlpha Python Intern Chatbot.",
        "bye": "Goodbye! Have a great day ahead!"
    }

    while True:
        user_input = input("You: ").lower().strip()

        found_response = False
        for key in responses:
            if key in user_input:
                print(f"Bot: {responses[key]}")
                found_response = True
                if key == "bye":
                    return
                break
        
        if not found_response:
            print("Bot: I'm sorry, I am a simple chatbot and didn't quite understand that. Try saying 'hello' or 'how are you'.")

if __name__ == "__main__":
    rule_based_chatbot()
