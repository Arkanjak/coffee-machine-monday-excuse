import os

LINE = (
    "Sorry for the slow drip \u2014 my beans unionized over the weekend, "
    "so Monday is now one bean, one vote, one drop at a time."
)


def main():
    for target in ("/output/entry.txt", "./output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as f:
                f.write(LINE)
            return
        except OSError:
            continue
    raise RuntimeError("could not write entry.txt")


if __name__ == "__main__":
    main()
