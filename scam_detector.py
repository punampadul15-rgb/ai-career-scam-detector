def detect_scam(message):
    message = message.lower()

    scam_keywords = [
        "pay", "money", "fee", "registration fee",
        "urgent", "guaranteed", "no interview",
        "work from home", "earn money", "click",
        "limited seats", "whatsapp", "fast money"
    ]

    score = 0
    found_words = []

    for word in scam_keywords:
        if word in message:
            score += 1
            found_words.append(word)

    if score >= 2:
        result = "🚨 Scam"
    else:
        result = "✅ Safe"

    return result, score, found_words