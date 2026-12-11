"""Standup Status: one AI agent status line, at most 160 characters."""

ENTRY = (
    "Shipped: 212 tests green at 03:14. "
    "Working: retry 9 on a webhook that times out politely. "
    "Blocked: one Approve click I've explained in 4,000 tokens, twice."
)


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > 160:
        raise ValueError(f"entry is {len(text)} characters, over the 160 cap")
    return text


def main():
    import os

    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
