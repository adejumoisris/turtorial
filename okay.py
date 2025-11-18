print("ChatBot: Hi there! Type 'bye' to exit.")

while True:
    user = input("You: ").lower()
    if user == "hi":
        print("Bot: Hello!")
    elif user == "how are you":
        print("Bot: I'm fine, thank you!")
    elif user == "bye":
        print("Bot: Goodbye!")
        break
    else:
        print("Bot: I don't understand that.")
