from pathlib import Path

# Late-to-work contingency, different cluster from the fridge
# negotiation: Grandma has been posting from your account again,
# and the cousin has already seen it, so there was no saving face.
LINE = (
    "Sorry I'm late — Grandma commented 'must be nice' from my "
    "account and I had to do damage control."
)


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise ValueError("line must be 1 to 120 characters")
    if LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("one trimmed line")
    if "Grandma" not in LINE or "damage control" not in LINE:
        raise ValueError("the damage control is the joke")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
