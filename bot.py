


# ==================================
# DEVIL BOT - WhatsApp Group Security
# ==================================

BOT_NAME = "DEVIL BOT"

# Blocked words
BLOCKED_WORDS = ["spam", "scam", "fake"]

# Blocked links
BLOCKED_LINKS = ["spam.com", "scam.com"]

# Check messages
def check_message(message):
    text = message.lower()

    if any(word in text for word in BLOCKED_WORDS):
        return "WARNING"

    return "SAFE"


# Check links
def check_link(message):
    text = message.lower()

    for link in BLOCKED_LINKS:
        if link in text:
            return "LINK BLOCKED"

    return "SAFE"


# Check spam
def check_spam(message):
    if len(message) > 500:
        return "SPAM WARNING"

    return "SAFE"


# Warning system (demo)
def warning_system():
    return "WARNING SYSTEM READY!"


# Message delete (demo only)
def message_delete():
    return "MESSAGE DELETE FEATURE PLANNED"


# Admin tools
def admin_tools():
    return "ADMIN TOOLS READY!"


# Group security
def group_security():
    return "GROUP SECURITY READY!"


# Start bot demo
print(BOT_NAME, "is ready!")
print(warning_system())
print(admin_tools())
print(group_security())
