import os

TIP = (
    "Tip: those 3 unread emails from March are no longer urgent; "
    "they are historical documents now."
)


def main() -> None:
    assert 1 <= len(TIP) <= 160, len(TIP)
    assert len(TIP.split()) <= 25, len(TIP.split())
    assert TIP.endswith(".") and TIP.count(".") == 1, TIP
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TIP)


if __name__ == "__main__":
    main()
