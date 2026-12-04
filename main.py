import os
import shutil
from pathlib import Path


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / "entry.png"
    source_path = Path(__file__).resolve().with_name("entry.png")
    shutil.copyfile(source_path, out_path)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()