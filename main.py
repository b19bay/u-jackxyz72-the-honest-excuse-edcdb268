import os

LINE = "I missed it because I spent 38 minutes choosing between two blues for slide 4; the deck sat titled 'one slide' from 3:15, so I'll send it grey by 9 and bring biscuits."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
