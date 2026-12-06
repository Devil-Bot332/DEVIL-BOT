# DEVIL BOT
# WhatsApp Group Moderation Bot

BOT_NAME = "DEVIL BOT"

BLOCKED_WORDS = ["spam", "scam"]

def check_message(message):
    text = message.lower()

    if any(word in text for word in BLOCKED_WORDS):
        return "WARNING"

    return "SAFE"

print(BOT_NAME, "is ready!")
