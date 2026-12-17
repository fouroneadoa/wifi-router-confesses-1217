"""One line: a Wi-Fi router confesses why it dies every night."""

ENTRY = (
    "I die at 10:30 every night because it's the only time all five of you "
    "gather round, say my name and touch me like you mean it — "
    "I'm not broken, I'm milking my own funeral."
)


def validate(text: str) -> str:
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    return text


def main() -> None:
    import os
    from pathlib import Path

    out_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(validate(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
