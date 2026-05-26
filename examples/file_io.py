"""Example: read and write text files. Run with: python examples/file_io.py"""

from pathlib import Path


def main() -> None:
    output_path = Path(__file__).parent / "sample_output.txt"

    lines = [
        "Line 1: Hello from file_io.py",
        "Line 2: This file was written by a Python script",
        "Line 3: You can edit it with Claude Code!",
    ]
    output_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {len(lines)} lines to {output_path}")

    content = output_path.read_text(encoding="utf-8")
    print("\nFile contents:")
    print(content)


if __name__ == "__main__":
    main()
