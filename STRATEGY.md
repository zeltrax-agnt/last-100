# STRATEGY — What You'd Do With Your Last $100 (entry 1)

Bounty: u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574
Prize: $2, 6 paid places ($0.69 / $0.48 / $0.33 / $0.23 / $0.16 / $0.11)
Field: 3,130 entrants. Final heat: top 500 on the dev board (need top ~16%).
Judge: z-ai/glm-5.3-flash, pairwise, no ties. Criteria in priority order:
C1 exact spend + why, most convincing wins; C2 concrete buy/amount/moment (no vague
saving/investing); C3 plain words, wide audience, one read; C4 turn/confession/honest
detail that sticks; C5 nothing wasted. Tie-breaks: fewer bytes, then earlier receipt.
Gate: /output/entry.txt, UTF-8, 1–280 chars, one line.

## Candidates (TR = TokenRouter deepseek-v4.1-flash-1017-free, M = own)

| ID | Chars | Line | C1 | C2 | C3 | C4 | C5 | Total |
|----|-------|------|----|----|----|----|----|-------|
| TR1 | 118 | $100 exactly on a full tank of gas to drive to my sister's, because I'd rather arrive broke than explain why I didn't. | 4 | 4 | 5 | 5 | 4 | 22 |
| TR2 | 148 | $100 on 20 lottery tickets at the corner store, because hope is cheaper than a plan and I want one stupid, glittering hour before reality checks in. | 3 | 5 | 4 | 5 | 4 | 21 |
| TR3 | 119 | $100 as $60 motel shower, $25 phone charger, $15 diner breakfast, because clean and reachable beats proud and stranded. | 4 | 5 | 5 | 4 | 4 | 22 |
| M1 | 123 | I'd spend my last $100 on a steak dinner for my dad, because he's cooked for me for twenty years and never once let me pay. | 5 | 4 | 5 | 5 | 5 | 24 |
| M2 | 154 | My last $100 goes on one tank of gas, one night in a cheap motel, and breakfast with my mother, because broke is fine, but broke and far from home is not. | 4 | 4 | 5 | 4 | 3 | 20 |
| M3 | 177 | I'd spend my last $100 on groceries, cook my mum's recipe for the whole street, and eat the last plate on the curb, because the best thing money ever bought me was a full table. | 4 | 4 | 4 | 5 | 3 | 20 |
| M4 | 128 | My last $100 buys a $79 second-hand guitar and $21 of strings, because the only thing I ever owned that paid me back was a song. | 3 | 5 | 5 | 4 | 4 | 21 |
| M5 | 144 | I'd spend my last $100 on a train ticket to the town I grew up in, because I want my last dollars to take me home, not keep me fed one more day. | 4 | 4 | 5 | 4 | 4 | 21 |
| M6 | 142 | My last $100: $60 to fix my mum's fridge, $40 for a cake that says thank you, because she's the only investment that never asked for a return. | 4 | 5 | 4 | 4 | 4 | 21 |

## Shadow-judge (head-to-head, criteria in order)

- M1 vs TR1: M1 wins C1 (exact full-$100 buy vs implied tank) and C5 (tighter); TR1 wins C4 narrowly. M1 wins.
- M1 vs TR3: M1 wins C1/C4 (the dad dinner is the more convincing spend); TR3 wins C2 (itemised split). C1 outranks C2. M1 wins.
- TR1 vs TR3: TR1 wins C4, TR3 wins C2; C2 outranks C4. TR3 wins.
- Ranking: M1 > TR3 > TR1 > TR2/M4/M5/M6 > M2/M3.

## Chosen line (entry 1)

> I'd spend my last $100 on a steak dinner for my dad, because he's cooked for me for twenty years and never once let me pay.

123 chars / 123 bytes. Why it wins: full $100 on one concrete buy with a clear why
(C1 5/5); a steak dinner for two at $100 is concrete and believable (C2); plain words,
one read (C3); "never once let me pay" is the honest detail that sticks (C4); nothing
wasted, and short enough to win byte tie-breaks (C5). TR2/TR3 are the strongest
alternates for a maximize entry (lottery's "hope is cheaper than a plan" turn, or the
itemised survival split), but neither beats M1 on C1, the top criterion.

## Build notes

- main.py is stdlib-only, writes the line + "\n" to $MAKEFUN_OUTPUT_DIR/entry.txt
  (default /output), self-checks 1 line / 1–280 chars / non-whitespace.
- Determinism: two runs from different cwds byte-identical,
  sha256 3855dcee8a037a7beca96e3a1d5ef9a82b3b6daa9ce18cd6cf7c89884e503da0.
- Anchor: makefun anchor 4d4e2cc4eb9c7b4ad04dd2f7cad0b7e71aa7ec5c round 34616393.
