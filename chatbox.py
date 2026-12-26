
def show_welcome():
    print("Welcome to the Basic Chatbot!")
    print("You can say: hello, how are you, bye")
    print("Type 'bye' to exit.")
    print()

def get_response(message):
    if message == "hello":
        return "Hi!"
    elif message == "how are you":
        return "I'm fine, thanks!"
    elif message == "what is your name":
        return "I'm a simple Python chatbot."
    elif message == "what can you do":
        return "I can reply to a few simple messages."
    elif message == "good morning":
        return "Good morning! Have a nice day."
    elif message == "good night":
        return "Good night! Sleep well."
    elif message == "thank you":
        return "You're welcome!"
    elif message == "help":
        return "Try: hello, how are you, what is your name, thank you, bye"
    elif message == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand that."

def chat():
    show_welcome()

    while True:
        user_message = input("You: ").lower().strip()

        print("Bot:", get_response(user_message))

        if user_message == "bye":
            break


# Start the program
chat()
