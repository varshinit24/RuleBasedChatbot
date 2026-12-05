
print("Welcome to Rule-Based Chatbot!")
print("Type 'bye' to exit.")

while True:
    user = input("You: ").lower().strip()

    if user in ["hi", "hello", "hey"]:
        print("Bot: Hello! How can I help you?")

    elif "good morning" in user:
        print("Bot: Good morning! Have a wonderful day!")

    elif "good afternoon" in user:
        print("Bot: Good afternoon! How are you?")

    elif "good night" in user:
        print("Bot: Good night! Sweet dreams!")

    elif "joke" in user:
        print("Bot: Why don't scientists trust atoms? Because they make up everything!")

    elif "weather" in user:
        print("Bot: I cannot fetch live weather, but it's always sunny here!")

    elif "time" in user:
        print("Bot: Sorry, I cannot check the live time.")

    elif "how are you" in user:
        print("Bot: I am fine! Thank you for asking. How are you?")

    elif "im fine" in user or "i am fine" in user:
        print("Bot: That's great! What can I do for you?")

    elif "happy" in user:
        print("Bot: That's wonderful! Keep smiling!")

    elif "thank" in user:
        print("Bot: You're welcome!")

    elif "your name" in user:
        print("Bot: I am a Rule-Based Chatbot.")

    elif user in ["bye", "goodbye", "see you"]:
        print("Bot: Goodbye! Have a nice day!")
        break

    else:
        print("Bot: Sorry, I don't understand. Can you try again?")
