from pathlib import Path
import os


LINE = "I can't come in today; my immune system called a union meeting, and the blanket already negotiated sick pay."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", Path(__file__).resolve().parent))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
