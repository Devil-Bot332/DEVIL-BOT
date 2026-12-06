# DEVIL BOT
# WhatsApp Group Moderation Bot

BOT_NAME = "DEVIL BOT"

BLOCKED_WORDS = ["spam", "scam"]

def check_message(message):
    text = message.lower()

    if any(word in text for word in BLOCKED_WORDS):
        return "WARNING"

    return "SAFE"

print(BOT_NAME, "is ready!")# DEVIL BOT - Extra Security Features

BLOCKED_LINKS = ["spam.com", "scam.com"]

def check_link(message):
    text = message.lower()
    for link in BLOCKED_LINKS:
        if link in text:
            return "LINK BLOCKED"
    return "SAFE"

def check_spam(message):
    if len(message) > 500:
        return "SPAM WARNING"
    return "SAFE"

def admin_tools():
    return "Admin tools ready!"

def group_security():
    return "DEVIL BOT Security Ready!"
