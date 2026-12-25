import os

TEXT = "3pm, your empty mug: I've been dry so long I'm remembering being clay. Coffee, please, before the kiln flashbacks."


def validate(text):
    if not isinstance(text, str):
        raise ValueError("text must be a string")
    if len(text) < 1 or len(text) > 160:
        raise ValueError("text must be 1 to 160 characters")
    if text.strip() == "":
        raise ValueError("text must not be whitespace only")
    if text != text.strip():
        raise ValueError("text must not have leading or trailing space")
    for ch in text:
        code = ord(ch)
        if code < 32 or code == 127:
            raise ValueError("text must be a single line without control characters")
    if "  " in text:
        raise ValueError("text must not contain double spaces")
    if chr(9) in text:
        raise ValueError("text must not contain tabs")
    if not text.endswith("."):
        raise ValueError("text must end with a period")
    lowered = text.lower()
    for anchor in ("3pm", "coffee", "mug", "clay", "kiln"):
        if anchor not in lowered:
            raise ValueError("missing anchor: " + anchor)
    return text


def main():
    text = validate(TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + chr(10))


if __name__ == "__main__":
    main()
