#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — make.fun entry program.

Writes one short Bitcoin price forecast to /output/entry.txt.

Competition: u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe
Gate (RULES.txt / competition.yaml): /output/entry.txt must be UTF-8 text
of 1 to 280 characters, not only white space. NOTE: the kit's gate is
1-280 chars, not the usual 1-200.
Target close (kit): the close of the day after entries close.
Entries close Sat 5 Dec 2026 14:20 UTC (21:20 WIB), so the forecast is
for the close of Sunday 6 December 2026.

Price basis (live, checked 3 Dec 2026 ~14:59 UTC, minutes before writing):
Finnhub / Binance BTC/USDT, 2026-12-03 14:55:03 UTC: $52,700; day open
$59,766.01, high $60,199.28, low $50,855, previous close $59,766.01,
change -$7,066.01 (-11.82%). Daily closes: 2 Dec $58,934.83,
1 Dec $59,696.32, 30 Nov $59,612.76. Crash driver (CoinDesk, 3 Dec):
NSA/Cloudflare quantum-cryptography warnings, extreme fear, ETF
outflows, Fed decision due 9 December. Nothing here is invented:
every number above comes from those live sources.

Drafting (judge brief: definite price, concrete reasoning, cause-to-price
chain, invalidation + room, tight writing):
  A ($54,500, bounce stalls at $55k) — 296 chars, over the gate.
  B ($53,800, sideways drift) — 278 chars, passes, but no room stated.
  C ($56,000, stronger mean reversion) — 289 chars, over the gate.
  D ($51,000, slide continues) — 297 chars, over the gate.
  E ($54,500, capitulation + quiet weekend) — 275 chars, passes,
    but no room stated and a weaker cause-to-price chain than A.
  Chosen: A — only candidate with both an invalidation level AND an
  explicit room for the number (judge criterion 4).
Revision 1 (v1, 271 chars): tightened A inside the gate — "NSA
  quantum-cryptography warnings" -> "NSA quantum warnings",
  "sellers are spent" -> "selling is spent".
Revision 2 (final, 278 chars): "The relief bounce stalls at $55,000
  resistance." -> "Bounce stalls at $55,000, ETF outflows cap the
  upside." — adds the flow factor that explains WHY the bounce stops
  at $55,000 instead of running further (judge criteria 2 and 3).

Stdlib only. Deterministic: the same bytes on every run.
"""

import hashlib
import os
import sys

# Final entry text (revision 2). 278 chars, 278 bytes. No trailing newline.
ENTRY = (
      "Bitcoin closes Sunday 6 December at $54,500. Thursday's 12% crash "
  "to $52,700 on NSA quantum warnings was panic, not repricing: the "
    "$50,855 low held and selling is spent. Bounce stalls at $55,000, "
    "ETF outflows cap the upside. Wrong on a daily close below $50,855; "
    "room +/-$2,000."
  )

MIN_CHARS = 1
MAX_CHARS = 280



def _check_type_and_encoding(text):
    """Entry must be a str that is encodable as UTF-8."""
    if not isinstance(text, str):
        raise ValueError("entry must be str")
    text.encode("utf-8")  # raises on non-UTF-8-encodable content


def _check_length(text):
    """Entry must fit the kit gate of MIN_CHARS..MAX_CHARS characters."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry is %d chars, outside the %d-%d gate"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )


def _check_not_blank(text):
    """Entry must contain at least one non-whitespace character."""
    if not text.strip():
        raise ValueError("entry is only white space")


def validate(text):
    """Enforce the kit gate: 1-280 chars of UTF-8 text, not only whitespace."""
    _check_type_and_encoding(text)
    _check_length(text)
    _check_not_blank(text)
    return True


def verify_written(path, expected_bytes):
    """Re-read the written file and compare its bytes to the intended entry.

    Guards against partial writes, encoding surprises, or a stale file at
    the output path silently standing in for this run's entry.
    """
    with open(path, "rb") as fh:
        actual = fh.read()
    if actual != expected_bytes:
        raise ValueError(
            "read-back mismatch for %s: wrote %d bytes, read %d bytes"
            % (path, len(expected_bytes), len(actual))
        )
    return True


def resolve_output_path():
    """Grader path first; fall back to ./output/ for local runs."""
    env_path = os.environ.get("MAKEFUN_OUTPUT")
    if env_path:
        return env_path
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output", "entry.txt")


def main():
    validate(ENTRY)
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    verify_written(path, data)
    digest = hashlib.sha256(data).hexdigest()
    print("wrote %s" % path)
    print("chars: %d" % len(ENTRY))
    print("bytes: %d" % len(data))
    print("sha256: %s" % digest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
