"""Run every Python code block in a folder of Markdown files, so no example goes stale.

Run: `uv run scripts/check_exp_examples.py exp`
"""

import pathlib
import re
import sys
import traceback


def main() -> None:
    folder = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "exp")
    failures = 0
    for path in sorted(folder.glob("*.md")):
        blocks = re.findall(r"```python\n(.*?)```", path.read_text(), re.S)
        for index, block in enumerate(blocks):
            try:
                exec(compile(block, f"{path.name}#{index}", "exec"), {})
                print(f"ok    {path.name} block {index}")
            except Exception:
                failures += 1
                print(f"FAIL  {path.name} block {index}")
                traceback.print_exc()
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
