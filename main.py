"""The 3 PM refill text, sent by a mug with nothing left to give."""

import os

# One beat: the coffee ring has moved in, and the mug is threatening
# to echo the afternoon meeting unless somebody refills it.
TEXT = (
    "3:01 PM, it's your mug. I've been empty so long the coffee ring "
    "is paying rent. Refill me, please, before I echo your 4 PM "
    "meeting back at you."
)

CHAR_LIMIT = 159


def check_text(text):
    """Keep the message inside the gate's character cap."""
    if not text.strip():
        raise ValueError("text is empty")
    if len(text) > CHAR_LIMIT:
        raise ValueError(f"text is {len(text)} chars, over {CHAR_LIMIT}")
    return text


def send(text):
    """Deliver the message to the scorer's inbox, and echo it too."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)


def main():
    send(check_text(TEXT))


if __name__ == "__main__":
    main()
