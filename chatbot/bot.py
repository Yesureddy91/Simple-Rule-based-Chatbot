import random
from datetime import datetime
from pathlib import Path

from chatbot.intents import detect_intent
from chatbot.knowlege_base import search_knowledge_base


class RuleBasedChatbot:
    def __init__(self, name="HelperBot"):
        self.name = name
        self.log_file = Path("logs/chat_history.txt")
        self.log_file.parent.mkdir(exist_ok=True)

        self.responses = {
            "greeting": [
                "Hello! 👋",
                "Hi there!",
                "Hey! How can I help you?"
            ],
            "help": [
                "I can greet you, answer simple domain questions, and chat a bit!",
                "Try asking about Python, AI, or Machine Learning."
            ],
            "small_talk": [
                "I'm doing great! 😊",
                "All good here. What about you?"
            ],
            "unknown": [
                "I'm not sure about that.",
                "Could you rephrase your question?",
                "I don't understand. Try asking something else."
            ]
        }

    def generate_response(self, user_input: str):
        intent = detect_intent(user_input)

        if intent == "exit":
            return "Goodbye! Have a great day! 👋"

        if intent:
            return random.choice(self.responses[intent])

        kb_response = search_knowledge_base(user_input)
        if kb_response:
            return kb_response

        return random.choice(self.responses["unknown"])

    def log_conversation(self, user_input: str, bot_response: str):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = (
            f"[{timestamp}] User: {user_input}\n"
            f"[{timestamp}] Bot: {bot_response}\n\n"
        )

        with open(self.log_file, "a", encoding="utf-8") as f:
            f.write(log_entry)

    def run(self):
        print(f"{self.name}: Hello! Type 'exit' to quit.\n")

        while True:
            user_input = input("You: ").strip()

            if not user_input:
                continue

            bot_response = self.generate_response(user_input)
            print(f"{self.name}: {bot_response}")

            self.log_conversation(user_input, bot_response)

            if detect_intent(user_input) == "exit":
                break