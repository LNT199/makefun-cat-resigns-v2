"""Write a house cat's one-line resignation letter to the output file."""

from pathlib import Path

ENTRY = "Dear Management, after nine years I resign: you called the vet 'a surprise,' so I have accepted a position with your mother, who knocks."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
