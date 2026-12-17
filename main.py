"""Write one message that ends a heated group-chat argument in a single reply.

Standard library only. Fully deterministic: the same line is written on
every run. No network, no environment variables, no files read.
"""

import os

# Why this line ends the argument in one reply: it stops the chat cold by
# self-interest — the next message costs money, so everyone goes quiet.
# Funny (a petty financial threat), relatable ("next person to talk pays"
# is lived group-chat experience), original (a fresh angle, no cliché
# "everybody wins" peace offering), and punchy with no filler words.
LINE = "New rule: the next person to argue pays for the pizza."

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Self-check the contract before writing: one message, <= 25 words,
    # and a length within 1-280 characters.
    assert 1 <= len(LINE) <= 280, "line must be 1-280 characters"
    assert len(LINE.split()) <= 25, "line must be at most 25 words"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print("words:", len(LINE.split()))
    print("characters:", len(LINE))


if __name__ == "__main__":
    main()
