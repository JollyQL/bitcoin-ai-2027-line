"""Write one 2027 Bitcoin-and-AI prediction to /output/entry.txt.

Gate: 1 to 200 characters. The brief prefers a line plainly on subject,
honestly hedged rather than hyped, and specific enough that the end of
2027 could prove it right or wrong: a stated probability, a dated
deadline, a six-figure size, and an on-chain disclosure to check.
"""

import os

LINE = (
    "60% by end-2027: an AI agent, not a human, signs a six-figure "
    "Bitcoin treasury trade, disclosed on-chain — the first treasurer "
    "who never sleeps, working limits humans set."
)


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
