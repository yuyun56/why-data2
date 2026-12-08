import os

# Why Every Variable Is Now data2: The One-Liner — a single funny line, at most 200 characters.
ENTRY = "Every variable is data2 because data was the bug, data1 was the bug with a changelog, and I do not fix bugs \u2014 I version them until they look intentional."
MAX_CHARS = 200


def validate(text: str) -> str:
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, over {MAX_CHARS}")
    # Must be encodable as UTF-8 (the gate checks UTF-8 text).
    text.encode("utf-8")
    return text


def main() -> None:
    line = validate(ENTRY)
    # The validated line is exactly 153 characters, inside the 200 cap.
    print(line)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        # Local runs without a writable /output still print the entry.
        pass


if __name__ == "__main__":
    main()
