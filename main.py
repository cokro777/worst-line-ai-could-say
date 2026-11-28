from pathlib import Path

ENTRY = "Before we fall in love, please confirm you are not a robot. Select all images with traffic lights. This may take several dates."

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
