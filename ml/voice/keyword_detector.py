import re

# phrase -> how strongly it suggests an emergency (0 to 1)
EMERGENCY_PHRASES = {
    "mujhe bachao": 1.0,
    "help me": 0.9,
    "save me": 0.9,
    "bachao": 0.9,
    "somebody help": 0.9,
    "let me go": 0.8,
    "leave me alone": 0.7,
    "call the police": 0.8,
    "emergency": 0.8,
}

# Phrases that look like emergencies but are usually normal requests
SAFE_CONTEXT = [
    "help me with", "help me find", "help me understand",
    "can you help me", "could you help me", "will you help me",
]


def normalize(text):
    """Lowercase and remove punctuation so matching is consistent."""
    text = text.lower()
    text = re.sub(r"[^a-z\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def detect(text, threshold=0.7):
    """Return a dictionary describing whether the text looks like an emergency."""
    clean = normalize(text)
    matches = {p: w for p, w in EMERGENCY_PHRASES.items() if p in clean}
    score = max(matches.values()) if matches else 0.0

    safe_context = any(s in clean for s in SAFE_CONTEXT)
    # A polite request like "can you help me with homework" should not trigger.
    strong_other = any(w >= 0.8 for p, w in matches.items() if p != "help me")
    if safe_context and not strong_other:
        score *= 0.3

    return {
        "text": text,
        "clean_text": clean,
        "matched": list(matches.keys()),
        "score": round(score, 2),
        "safe_context": safe_context,
        "is_emergency": score >= threshold,
    }