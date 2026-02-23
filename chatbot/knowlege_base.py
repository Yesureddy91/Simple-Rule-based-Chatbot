KNOWLEDGE_BASE = {
    "python": "Python is a high-level, interpreted programming language known for simplicity and readability.",
    "ai": "Artificial Intelligence (AI) enables machines to simulate human intelligence.",
    "machine learning": "Machine Learning is a subset of AI that learns patterns from data.",
    "chatbot": "A chatbot is a program that simulates human conversation.",
}


def search_knowledge_base(user_input: str):
    user_input = user_input.lower()

    for key, value in KNOWLEDGE_BASE.items():
        if key in user_input:
            return value

    return None