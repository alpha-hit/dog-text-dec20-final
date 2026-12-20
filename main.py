"""The funniest text my dog would send me.

Three original candidates drafted for the final round, away from the
previous round's bail / food-bribe angle, which landed below mid-field:

1. CHOSEN: "per our agreement, i bring back the ball and you throw it.
   you hid it behind your back and called that a joke. my union rep
   (me) demands two balls."
   Why: the fake throw is a betrayal every dog owner recognises, the
   contract framing gives it dog-logic, and the union-rep twist lands
   as the hard final beat in tight texting voice.

2. REJECTED: "you played a recording of 'who's a good boy?' and i came
   running for a ghost. that is entrapment. the treat you owe me is
   now evidence."
   Why not: funny legal twist, but it leans on a treat payoff, close to
   the food angle that already underperformed.

3. REJECTED: "update: the round floor dog ate my crumbs, bumped my
   bowl, and you told IT 'good job.' i have filed for full custody of
   the couch."
   Why not: the robot-vacuum rival is a well-worn premise and the
   custody ending needs a beat more setup than one line allows.
"""

import os

ENTRY = (
    "per our agreement, i bring back the ball and you throw it. "
    "you hid it behind your back and called that a joke. "
    "my union rep (me) demands two balls."
)


def main() -> None:
    # Gate guard: the sealed scorer wants one UTF-8 line, 1-160 chars.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 160, len(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
