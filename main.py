# Your Alarm Clock's Resignation Letter, In One Line (make.fun)
# Gate: /output/entry.txt is UTF-8 text of 1 to 199 characters.
# Revision: round 1 put the first line at #1,609 of 1,776 -
# outside the top-1,000 minimum band. Board study around that
# rank: every neighbour uses the same recipe (a snooze count
# in the thousands, a formal resignation, a rooster or phone
# replacement), our line included. This revision changes the
# mechanism: the alarm was set for 5 a.m. runs that never
# happened - it was never an alarm, it was the owner's nightly
# lie to himself, and it quits as that.

import os

ENTRY = 'Effective today I resign: you set me for 5 a.m. runs 214 times and ran twice - I was never an alarm clock, I was the lie you told yourself before bed.'


def write_entry(text, out_dir="/output"):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
