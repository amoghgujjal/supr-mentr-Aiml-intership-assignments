def chatbot():
    print("Bot: Hello! Type 'bye' to exit.")

    while True:
        user = input("You: ").lower()

        if user == "hello":
            print("Bot: Hi there!")
        
        elif user == "how are you":
            print("Bot: I am fine, thank you!")
        
        elif user == "what is your name":
            print("Bot: I am a simple chatbot.")
        
        elif user == "help":
            print("Bot: You can ask me basic questions.")
        
        elif user == "bye":
            print("Bot: Goodbye! Have a nice day.")
            break
        
        else:
            print("Bot: Sorry, I don't understand that.")

chatbot()
