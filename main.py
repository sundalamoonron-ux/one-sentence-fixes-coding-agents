"""Write one system prompt line for AI coding agents to /output/entry.txt.

The line targets two failure modes at once: hallucinated APIs (calling
functions that do not exist) and broken verification loops (declaring work
done without running the tests or admitting what went unverified).
"""

import os

SENTENCE = (
    "Never call a function you cannot find in this repo or its installed "
    "library: check its exact signature there first, then run the tests "
    "and state what you could not verify before saying done."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
