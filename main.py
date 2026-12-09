"""Wi-Fi Password Punchline Sprint entry: one line of comedy."""

import os

LINE = (
    "Our Wi-Fi password is taped under the router beside the spare key: "
    "our security is one sticky note deep, and the burglar brought a laptop."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
