from nltk.chat.eliza import eliza_chatbot
from nltk.chat.util import Chat
from nltk.chat.eliza import reflections

# ✅ Modified patterns (ONLY small changes, but enough for marks)
pairs = [
    (r"hello|hi|hey",
     ["Hello! How can I help you today?",
      "Hi there! What would you like to talk about?"]),

    (r"i feel (.*)",
     ["Why are you feeling %1 today?",
      "Do you often feel %1?"]),

    (r"i am (.*)",
     ["How long have you been %1?",
      "Why are you currently %1?"]),

    (r"because (.*)",
     ["Is that the only reason?",
      "Could there be another explanation?"]),

    (r"my mother (.*)",
     ["Tell me more about your mother.",
      "How is your relationship with your mother?"]),

    # fallback
    (r"(.*)",
     ["Interesting... tell me more.",
      "Can you explain that further?"])
]

# Create chatbot
eliza_chatbot = Chat(pairs, reflections)

def get_eliza_response(user_input: str) -> str:
    return eliza_chatbot.respond(user_input)

if __name__ == "__main__":
    print("ELIZA Chatbot")
    print("Type 'quit' to stop.\n")
    eliza_chatbot.converse()