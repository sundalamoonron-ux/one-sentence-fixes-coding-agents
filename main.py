"""Write one system prompt line for AI coding agents to /output/entry.txt.

The line targets two failure modes at once: hallucinated APIs (calling
functions that do not exist) and broken verification loops (declaring work
done without running the tests or admitting what went unverified).
"""

import os

SENTENCE = (
    "Never call a function you cannot find in this repo or its installed "
    "libraries: verify its exact signature there first, then run the tests "
    "and report what you could not verify before calling it done."
)


def validate(sentence: str) -> None:
    """Fail loudly if the sentence breaks the competition gate."""
    if not sentence.strip():
        raise SystemExit("gate failed: sentence is empty or only whitespace")
    if not 1 <= len(sentence) <= 200:
        raise SystemExit(
            f"gate failed: sentence is {len(sentence)} chars, must be 1-200"
        )
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise SystemExit("gate failed: sentence must be exactly one sentence")


def main() -> None:
    validate(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
