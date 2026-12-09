"""Check that GitHub renders every math expression in a folder of Markdown files.

Run: `uv run scripts/check_math_render.py exp` (needs `gh` logged in, sends the files
to GitHub's Markdown API, which is the same renderer the repo pages use).

A file passes when every `$...$` and `$$...$$` comes back as math, no stray `$` is
left in the text, and no math was mangled by Markdown (italics or double escaping).
"""

import json
import pathlib
import re
import subprocess
import sys


def render(markdown: str) -> str:
    """HTML for a Markdown text, rendered by GitHub."""
    return subprocess.run(
        ["gh", "api", "-X", "POST", "markdown", "--input", "-"],
        input=json.dumps({"text": markdown, "mode": "gfm"}),
        capture_output=True,
        text=True,
        check=True,
    ).stdout


def expected_math(markdown: str) -> int:
    """How many math expressions the source holds, code blocks left out."""
    body = re.sub(r"```.*?```", "", markdown, flags=re.S)
    display = re.findall(r"\$\$.*?\$\$", body, re.S)
    inline = re.findall(r"(?<!\$)\$[^$\n]+\$(?!\$)", re.sub(r"\$\$.*?\$\$", "", body, flags=re.S))
    return len(display) + len(inline)


def check(path: pathlib.Path) -> bool:
    source = path.read_text()
    html = render(source)
    rendered = re.findall(r"<math-renderer[^>]*>(.*?)</math-renderer>", html, re.S)
    rest = re.sub(r"<math-renderer.*?</math-renderer>", "", html, flags=re.S)
    rest = re.sub(r"<pre.*?</pre>|<code>.*?</code>", "", rest, flags=re.S)
    leftovers = re.findall(r"\$[^$<]{0,60}", rest)
    mangled = [m for m in rendered if "<em>" in m or "<strong>" in m or "&amp;amp;" in m]
    expected = expected_math(source)
    ok = not leftovers and not mangled and len(rendered) == expected
    print(
        f"{'ok' if ok else 'CHECK':5} {path.name:32} math {len(rendered):3}/{expected:<3} "
        f"leftovers {len(leftovers)} mangled {len(mangled)}"
    )
    for item in leftovers[:5] + mangled[:3]:
        print("      ", item.strip()[:80])
    return ok


def main() -> None:
    folder = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "exp")
    results = [check(p) for p in sorted(folder.glob("*.md"))]
    sys.exit(0 if all(results) else 1)


if __name__ == "__main__":
    main()
