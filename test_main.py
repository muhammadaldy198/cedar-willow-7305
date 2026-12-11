from main import LINE


def main() -> None:
    assert 1 <= len(LINE) <= 180
    assert LINE.strip() and "\n" not in LINE and "\r" not in LINE
    assert LINE.endswith("friends.") and LINE.count(".") == 1
    assert "ninety seconds" in LINE and "2027" in LINE
    assert "dosage" not in LINE.lower() and "invent" not in LINE.lower()
    print(f"PASS chars={len(LINE)} bytes={len(LINE.encode('utf-8'))}")


if __name__ == "__main__":
    main()
