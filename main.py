import os

TEXT = "03:00 alert: down 16%, still holding. I ran 40,000 simulations \u2014 in all 40,000, I was smarter before I bought."


def render():
    body = TEXT + "\n"
    assert TEXT and TEXT == TEXT.strip(), "status line must not be blank or padded"
    assert "\n" not in TEXT and "\r" not in TEXT, "status line must stay on one line"
    assert 1 <= len(body) <= 140, f"entry is {len(body)} chars incl newline, gate allows at most 140"
    return body.encode("utf-8")


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "wb") as fh:
        fh.write(render())


if __name__ == "__main__":
    main()
