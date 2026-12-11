"""Write a short letter to a friend after their first crypto mistake."""

import os
from pathlib import Path

LETTER = """Hey,

I know that sick feeling: staring at a red number, refreshing like the screen might change its mind. My first time, I bought near midnight because the group chat was shouting and I feared being left behind. Then I checked it at 1 a.m., then 2, ashamed, as if one bad tap said something about me.

It doesn't. The one thing I wish I'd done: before buying, write why, how much you can lose, and what would make you walk away. If you can't write it calmly, wait till morning. Urgency isn't a reason; it's a warning.

Don't try to win it back tonight. Close the app, eat, sleep. Tomorrow decide slowly. Slow is allowed — and you're someone who can learn this.

— me
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LETTER, encoding="utf-8")


if __name__ == "__main__":
    main()
