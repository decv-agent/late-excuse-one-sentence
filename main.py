import os

EXCUSE = "Sorry I'm late, a courier delivered me to the wrong office in a box marked fragile, and they kept me in the storeroom until someone signed for me."


def main():
    text = EXCUSE.strip()
    if not 1 <= len(text) <= 199:
        raise SystemExit("excuse outside the 1-199 character gate")
    if not text:
        raise SystemExit("excuse is only white space")
    body = text[:-1] if text[-1] in ".!?" else text
    if text[-1] not in ".!?" or any(mark in body for mark in ".!?"):
        raise SystemExit("excuse is not a single sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
