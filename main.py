import os

ENTRY = (
    "Sorry I'm late: a goose named Linda held the 8:15 bus hostage "
    "for 34 minutes; negotiations cost us one ham sandwich."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
