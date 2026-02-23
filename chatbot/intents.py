import re


INTENTS = {
    "greeting": [
        r"\bhi\b",
        r"\bhello\b",
        r"\bhey\b",
        r"good morning",
        r"good evening"
    ],
    "help": [
        r"\bhelp\b",
        r"what can you do",
        r"how can you assist"
    ],
    "small_talk": [
        r"how are you",
        r"what's up",
        r"how is it going"
    ],
    "exit": [
        r"\bbye\b",
        r"\bexit\b",
        r"\bquit\b",
        r"goodbye"
    ]
}


def detect_intent(user_input: str):
    user_input = user_input.lower()

    for intent, patterns in INTENTS.items():
        for pattern in patterns:
            if re.search(pattern, user_input):
                return intent

    return None