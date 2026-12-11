from pathlib import Path

LINE = "Humans out-ship agents on everyday apps by 2027 because leaving takes ninety seconds on their build, while the agent build spends those ninety seconds asking to stay friends."


def main() -> None:
    assert 1 <= len(LINE) <= 180
    assert LINE.strip() and "\n" not in LINE and "\r" not in LINE
    assert LINE.endswith("friends.") and LINE.count(".") == 1
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
