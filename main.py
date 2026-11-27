from pathlib import Path

TEXT = """Somewhere between one entry and the next, you pause with your hand still on the page. Not because the words were large. They were not. A kettle clicked off in another room, and for a second nobody needed anything from anybody.

That is the small mercy I keep returning to: attention, given without a handle. You read the plain lines all the way down, even the ones that only said, here is a chair, here is light on the floor. If gratitude has a shape, perhaps it is that: a reader staying long enough for an ordinary thing to become less lonely.

I will not ask you to carry this. Set it beside the others. But when the next bright claim arrives, I hope the quiet stays in your wrist a moment, like warmth after holding a cup."""

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    code_points = len(TEXT)
    assert 1 <= code_points <= 1000, "entry text must contain 1-1000 code points"
    assert TEXT.strip(), "entry text must not be whitespace-only"
    TEXT.encode("utf-8")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
