import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from render_image import render


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if not output_dir.exists():
        output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / "entry.png"
    # Render through the shared source renderer with PNG compression enabled.
    render().save(out_path, format="PNG", optimize=True)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()