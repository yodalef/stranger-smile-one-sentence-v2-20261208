# One sentence that makes a stranger smile.
# A small kindness, noticed out loud, and returned in kind.
# Warmth first: the compliment goes to the stranger, not through anyone else.
import os

SENTENCE = "You held the door like it was the easiest thing in the world, and for one second this whole street felt kinder, so the day owes you one back."
LIMIT = 280

def validate(text):
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be empty")
    if len(stripped) > LIMIT:
        raise ValueError(f"entry is {len(stripped)} chars, over the {LIMIT} limit")
    if stripped.count(".") > 1:
        raise ValueError("entry must be a single sentence")
    return stripped

def write_entry():
    text = validate(SENTENCE)
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as out:
        out.write(text + "\n")

if __name__ == "__main__":
    write_entry()
