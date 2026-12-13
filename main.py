"""Write the one line to the boss that would never be sent."""

import os

LINE = (
    "You thumbs-upped my 11:48 p.m. 'done' in the team chat, then "
    "asked at 9:01 why nobody had started, so yes, I screenshotted "
    "both and saved it as evidence_final_REAL.png."
)

assert 1 <= len(LINE) <= 200


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
