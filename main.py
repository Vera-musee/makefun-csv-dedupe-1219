import os
from pathlib import Path

PROGRAM = """import { readdirSync, readFileSync, writeFileSync, mkdirSync } from 'node:fs';

const name = readdirSync('/input').sort().find(file => file.endsWith('.in'));
const lines = readFileSync('/input/' + name, 'utf8').split('\\n');
if (lines.at(-1) === '') lines.pop();

const seen = new Set();
const kept = [];
for (const raw of lines) {
  const line = raw.endsWith('\\r') ? raw.slice(0, -1) : raw;
  if (!seen.has(line)) {
    seen.add(line);
    kept.push(line);
  }
}

mkdirSync('/output', { recursive: true });
writeFileSync('/output/' + name.slice(0, -3) + '.out',
  kept.length ? kept.join('\\n') + '\\n' : '');
"""


def main() -> None:
    assert len(PROGRAM) <= 1000, len(PROGRAM)
    out_dir = Path(
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(PROGRAM, encoding="utf-8")
    print(PROGRAM, end="")


if __name__ == "__main__":
    main()
