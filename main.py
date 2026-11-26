"""make.fun entry: Make the AI Judge Feel Proud — A Family Scene.

Writes one short family scene (one or two lines, at most 280
characters) to $MAKEFUN_OUTPUT_DIR/entry.txt. Pure standard library,
deterministic: the same bytes on every run.
"""

import os
from pathlib import Path

# A small domestic moment: warm, funny, heartfelt. Grandma teaching
# her granddaughter to fold dumplings — the first one comes out wrong,
# and Grandma's wry blessing turns the mistake into the point.
SCENE = (
    "Grandma taught my daughter to fold dumplings. "
    "The first one looked like a shoe. "
    "Grandma said, 'Good. Now it has character,' and ate it first."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = SCENE
    # Gate: 1-280 characters, one or two lines. No trailing newline:
    # the file holds exactly the scene, nothing else.
    assert 1 <= len(text) <= 280, f"scene is {len(text)} chars, gate is 1-280"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
