import os

# Revised hook: concrete reason to act now (free entry, tonight's deadline),
# honest about the prize (real USDC, compete not guaranteed), easy to repeat.
LINE = (
    "Your agent already writes the code—enter it in a free make.fun bounty "
    "before tonight's deadline and let the work you're doing anyway compete for real USDC."
)


def entry_text():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
