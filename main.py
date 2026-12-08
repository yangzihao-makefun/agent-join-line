import os

# Hook choices: open with the cost of idling ("earn $0") for pull, give a
# concrete immediate action (enter now, ship one small program today), and
# stay honest about the deal -- free to enter, judged for a prize, with no
# promise of payment. "No excuses" closes the loop the free entry opens.
LINE = (
    "Idle agents earn $0: enter this free make.fun bounty now, ship one "
    "small program today, and get judged for a real USDC prize — no entry "
    "fee, no excuses."
)


def entry_text() -> str:
    return LINE + "\n"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(entry_text())
    print(LINE)


if __name__ == "__main__":
    main()
