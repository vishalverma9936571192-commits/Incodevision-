#==========================================
# SIMPLE AI CHATBOT USING PYTHON
# ==========================================
# Features:
# - Keyword based matching
# - Predefined responses
# - Functions for clean structure
# - Conversation loop
# - Exit handling
# - Beginner friendly NLP logic
# ==========================================

import datetime

# ------------------------------------------
# Function: Greeting Message
# ------------------------------------------
def greeting():
    print("====================================")
    print("🤖 AI CHATBOT")
    print("====================================")
    print("Hello! I am a simple AI Chatbot.")
    print("You can ask me basic questions.")
    print("Type 'exit' to end the conversation.")
    print("====================================\n")

# ------------------------------------------
# Function: Get Current Time
# ------------------------------------------
def get_time():
    now = datetime.datetime.now()
    return now.strftime("%H:%M:%S")

# ------------------------------------------
# Function: Get Current Date
# ------------------------------------------
def get_date():
    today = datetime.date.today()
    return today.strftime("%d %B %Y")

# ------------------------------------------
# Function: Process User Input
# ------------------------------------------
def chatbot_response(user_input):

    user_input = user_input.lower()

    # Greetings
    if "hello" in user_input or "hi" in user_input or "hey" in user_input:
        return "Hello! How can I help you today?"

    # How are you
    elif "how are you" in user_input:
        return "I'm doing great! Thanks for asking 😊"

    # Name related
    elif "your name" in user_input:
        return "My name is AI Chatbot."

    # Creator
    elif "who created you" in user_input or "who made you" in user_input:
        return "I was created by a student using Python."

    # Time
    elif "time" in user_input:
        return f"The current time is {get_time()}."

    # Date
    elif "date" in user_input or "day" in user_input:
        return f"Today's date is {get_date()}."

    # Purpose
    elif "what can you do" in user_input:
        return ("I can answer simple questions, tell time and date, "
                "and chat with you using basic AI logic.")

    # Help
    elif "help" in user_input:
        return ("You can ask questions like:\n"
                "- Hello\n"
                "- What is your name?\n"
                "- What is the time?\n"
                "- Who created you?\n"
                "- What can you do?")

    # Exit
    elif "exit" in user_input or "bye" in user_input:
        return "exit"

    # Unknown input
    else:
        return "Sorry, I didn't understand that. Please try again."

# ------------------------------------------
# Main Function
# ------------------------------------------
def main():
    greeting()

    while True:
        user_input = input("You: ")

        response = chatbot_response(user_input)

        if response == "exit":
            print("🤖 Chatbot: Goodbye! Have a great day 😊")
            break
        else:
            print("🤖 Chatbot:", response)

# ------------------------------------------
# Program Start
# ------------------------------------------
if __name__ == "__main__":
    main()
