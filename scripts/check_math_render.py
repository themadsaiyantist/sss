"""Check that GitHub renders every math expression in a folder of Markdown files.

Run: `uv run scripts/check_math_render.py exp` (needs `gh` logged in, sends the files
to GitHub's Markdown API, which is the same renderer the repo pages use).

A file passes when every `$...$` and `$$...$$` comes back as math, no stray `$` is
left in the text, no math was mangled by Markdown (italics or double escaping), and
every macro and environment is on the allowlist below.

Why the allowlist: GitHub's server marks math, but MathJax draws it later in the
browser and refuses some macros there ("The following macros are not allowed:
operatorname"). The API cannot see that, so only macros already seen rendering on
github.com may be used. A new macro goes on the list only after that check.
"""

import json
import pathlib
import re
import subprocess
import sys

# Seen rendering on github.com. Never add a macro without checking it there first.
ALLOWED_MACROS = {
    "Longrightarrow",
    "big",
    "begin",
    "cdot",
    "cos",
    "cr",
    "det",
    "dfrac",
    "dots",
    "end",
    "frac",
    "geq",
    "lVert",
    "lambda",
    "left",
    "leftarrow",
    "leq",
    "longrightarrow",
    "lvert",
    "max",
    "min",
    "neq",
    "omega",
    "pi",
    "pm",
    "qquad",
    "quad",
    "rVert",
    "right",
    "rvert",
    "sigma",
    "sqrt",
    "sum",
    "text",
    "tfrac",
    "times",
    "top",
    "underset",
}
# Known to break on github.com, with the safe replacement.
BANNED_MACROS = {
    "operatorname": r"\text{name}",
    "underbrace": r"\underset{label}{...}",
}
ALLOWED_ENVIRONMENTS = {"aligned", "bmatrix", "matrix"}


def render(markdown: str) -> str:
    """HTML for a Markdown text, rendered by GitHub."""
    return subprocess.run(
        ["gh", "api", "-X", "POST", "markdown", "--input", "-"],
        input=json.dumps({"text": markdown, "mode": "gfm"}),
        capture_output=True,
        text=True,
        check=True,
    ).stdout


def math_parts(markdown: str) -> list[str]:
    """Every math expression in the source, code blocks and inline code left out."""
    body = re.sub(r"```.*?```", "", markdown, flags=re.S)
    body = re.sub(r"`[^`\n]*`", "", body)
    display = re.findall(r"\$\$.*?\$\$", body, re.S)
    inline = re.findall(r"(?<!\$)\$[^$\n]+\$(?!\$)", re.sub(r"\$\$.*?\$\$", "", body, flags=re.S))
    return display + inline


def bad_macros(parts: list[str]) -> list[str]:
    """Macros and environments that are banned or not yet seen rendering on GitHub."""
    found = []
    for math in parts:
        for name in re.findall(r"\\([A-Za-z]+)", math):
            if name in BANNED_MACROS:
                found.append(f"\\{name} is banned, use {BANNED_MACROS[name]}")
            elif name not in ALLOWED_MACROS:
                found.append(f"\\{name} is not on the allowlist, check it on github.com first")
        for env in re.findall(r"\\begin\{([^}]*)\}", math):
            if env not in ALLOWED_ENVIRONMENTS:
                found.append(f"environment {env} is not on the allowlist")
    return sorted(set(found))


def check(path: pathlib.Path) -> bool:
    source = path.read_text()
    html = render(source)
    rendered = re.findall(r"<math-renderer[^>]*>(.*?)</math-renderer>", html, re.S)
    rest = re.sub(r"<math-renderer.*?</math-renderer>", "", html, flags=re.S)
    rest = re.sub(r"<pre.*?</pre>|<code>.*?</code>", "", rest, flags=re.S)
    leftovers = re.findall(r"\$[^$<]{0,60}", rest)
    mangled = [m for m in rendered if "<em>" in m or "<strong>" in m or "&amp;amp;" in m]
    parts = math_parts(source)
    macros = bad_macros(parts)
    expected = len(parts)
    ok = not leftovers and not mangled and not macros and len(rendered) == expected
    print(
        f"{'ok' if ok else 'CHECK':5} {path.name:32} math {len(rendered):3}/{expected:<3} "
        f"leftovers {len(leftovers)} mangled {len(mangled)} macros {len(macros)}"
    )
    for item in macros + leftovers[:5] + mangled[:3]:
        print("      ", item.strip()[:80])
    return ok


def main() -> None:
    folders = [pathlib.Path(a) for a in sys.argv[1:]] or [pathlib.Path("exp")]
    results = [check(p) for folder in folders for p in sorted(folder.glob("*.md"))]
    sys.exit(0 if all(results) else 1)


if __name__ == "__main__":
    main()
