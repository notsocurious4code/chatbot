print("Simple Rule-Based Chatbot")
print("Type 'exit' to end the conversation.\n")

while True:
    user_input = input("You: ").lower()

    if user_input == "exit":
        print("Bot: Goodbye! Have a great day!")
        break

    elif "hello" in user_input or "hi" in user_input:
        print("Bot: Hello! How can I help you today?")

    elif "how are you" in user_input:
        print("Bot: I'm just a program, but I'm doing great!")

    elif "your name" in user_input:
        print("Bot: I'm a simple Python chatbot.")

    elif "help" in user_input:
        print("Bot: I can respond to greetings and simple questions.")

    elif "bye" in user_input:
        print("Bot: See you later!")
        break

    else:
        print("Bot: Sorry, I don't understand that.")