# SPDX-License-Identifier: MIT
"""Deterministic entry: DIY fragrance inspired by Santal 33."""
import os

ENTRY = """Kitchen Santal (inspired by Santal 33) — 10.00 g
TOP: cardamom EO 0.35 g; bergamot FCF 0.25 g; violet leaf abs. 10% 0.10 g.
HEART: Hedione 1.20 g; methyl ionone gamma 0.80 g; iris accord 0.40 g; papyrus accord 0.30 g.
BASE: Iso E Super 2.20 g; Sandalore 1.80 g; cedarwood Virginia 0.70 g; Javanol 0.60 g; Cashmeran 0.43 g; Ebanol 0.40 g; Ambroxan 0.35 g; leather accord 0.10 g; isobutyl quinoline 1% 0.02 g.
Balance: spicy-green opening, powdery iris/papyrus heart, creamy sandalwoods over cedar/Ambroxan/musky Cashmeran, leathery trace — dry, soft, skin-like.
Dilution: 20% parfum: 2.00 g concentrate + 8.00 g perfumer's ethanol.
Mix: weigh (0.01 g scale) in amber glass, base→heart→top; swirl till Ambroxan dissolves, add ethanol, cap, shake.
Macerate: dark/cool 4 weeks, shake twice weekly; chill 24 h, filter if hazy, rest 1 week.
Safety: patch-test inside elbow, wait 24 h; stop if irritated. Avoid eyes, broken skin, flames, children; never ingest. Check SDS/IFRA before scaling.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
