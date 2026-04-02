# simple Chatbot using python
def chatbot():
    print("🤖 Bot: hi! Iam your chatbot")
    print("Bye to exit")

    while True:
        msg = input("you:").lower()

        if msg == "hi" or msg == "hello":
            print("Hi! there how can i help you?")
        elif "how are you" in msg:
            print("I'm fine, thanks for asking")
        elif "your name" in msg:
            print("Iam a simple python chatbot")
        elif "what will you do for me" in msg:
            print("I can help you to do task using python")
        elif msg == "bye":
            print("bye, see you later")
            break
        else:
            print("I don't understand you")


#function calling
chatbot()
