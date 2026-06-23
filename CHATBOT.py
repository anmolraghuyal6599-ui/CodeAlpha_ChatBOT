import random
def get_reply(msg):

    msg = msg.lower()

    greetings = [
        "Hi!",
        "Hello!",
        "Hey!"
    ]

    how_are_you = [
        "I'm fine, thanks!",
        "Doing great!"
    ]

    bye = [
        "Goodbye!",
        "See you later!"
    ]

    if msg in ["hello", "hi", "hey"]:
        return random.choice(greetings)

    elif msg == "how are you":
        return random.choice(how_are_you)

    elif msg == "bye":
        return random.choice(bye)

    else:
        return "I don't understand."

def chatbot():
    print("CHATBOT STARTED")

    while True:

        user = input("You: ")

        reply = get_reply(user)

        print("Bot:", reply)

        if user.lower() == "bye":
            break
chatbot()