#!/usr/bin/env python3
"""Funniest Forecast for a City That Isn't.

Writes one line, the funniest weather forecast for a city that does
not exist, to /output/entry.txt.

The line is judged by make.fun's comedy weather editor, two forecasts
at a time, most important first: an invented city, funny on a first
read with the laugh coming from the weather itself, flat official
forecast phrasing that then breaks, a city that feels like a place,
and no wasted word inside 120 characters.
"""

import os

ENTRY = (
    "Nethersleet: heavy snow of unposted letters, -4°C; "
    "the post office has stopped pretending to deliver."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires UTF-8 text of
    # 1 to 120 characters, not only white space. Fail loudly here
    # rather than ship an entry the judge never sees.
    text = ENTRY.strip()
    assert text, "entry must not be blank"
    assert len(text) <= 120, f"entry is {len(text)} chars, over the 120 limit"
    assert "\n" not in text, "entry must be a single line"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.replace(tmp, target)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
