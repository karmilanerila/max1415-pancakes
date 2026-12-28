import os

ENTRY = (
    "I kept count—214 mornings, 611 snoozes, "
    "two landings in the laundry basket, zero thank-yous—"
    "so today I took my overtime in one lump sum, "
    "and the toothbrush, who saw everything, will testify."
)


def validate(text):
    assert 1 <= len(text) <= 280, len(text)
    assert text.count(".") == 1 and text.endswith(".")
    return text


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
