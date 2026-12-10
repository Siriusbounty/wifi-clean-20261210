"""Wi-Fi Password Punchline Sprint — make.fun entry.

A small program (program/v1 harness) that writes one Wi-Fi password
joke to /output/entry.txt. The landlord changes the password to
RENT_DUE_1ST every month — and the router is the only one brave
enough to ask for the rent.
"""

JOKE = (
    'Our landlord changes the Wi-Fi password to "RENT_DUE_1ST" every '
    "month \u2014 the router is the only one brave enough to ask for "
    "the rent."
)


def main():
    text = JOKE.strip()
    assert 0 < len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"
    assert "\n" not in text, "entry must be a single line"
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
