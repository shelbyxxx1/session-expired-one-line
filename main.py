import os
from pathlib import Path


LINE = (
    "Session expired. Log in again; we deleted your 900-word answer to "
    "'Describe your work ethic' for inactivity."
)


def main() -> None:
    os.umask(0o022)
    output_directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_directory.mkdir(parents=True, exist_ok=True)
    output_file = output_directory / "entry.txt"
    output_file.write_text(LINE + "\n", encoding="utf-8")
    output_file.chmod(0o644)


if __name__ == "__main__":
    main()
