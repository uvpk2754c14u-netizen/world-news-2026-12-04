import os
from pathlib import Path

from render_image import render


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Keep command-line output in sync with the shared source renderer.
    render().save(output_dir / "entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
