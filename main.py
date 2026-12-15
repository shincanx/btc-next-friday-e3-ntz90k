"""Bitcoin Next Friday entry: one exact number, one concrete reason.

Call: $48,340 on Friday Dec 18, 2026. Monday's $463M long liquidation
flush crowded the short side; Friday's weekly options expiry then forces
covering into thin pre-holiday books.
"""

import os

ENTRY = (
    "BTC $48,340 on Friday Dec 18: Monday's $463M long liquidation flush "
    "left shorts crowded, so Friday's options expiry forces covering, "
    "not chasing."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
