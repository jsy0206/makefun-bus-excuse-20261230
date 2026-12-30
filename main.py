"""Write the bus's one-sentence excuse to /output/entry.txt."""

from pathlib import Path

SENTENCE = (
    "I saw you waving, but the guy in back had dinged my stop bell at every "
    "lamppost since the bakery, so I mistook your hand for his encore and "
    "sailed past pretending to be an express, squeaky brakes and all."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
