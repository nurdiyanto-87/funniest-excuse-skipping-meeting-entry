"""The Funniest Excuse for Skipping a Meeting — make.fun bounty entry.

Writes one razor-sharp, single-line excuse for skipping a pointless
work meeting to /output/entry.txt. Pure Python standard library only.

Candidates drafted against the judge's brief (funny, sharp surprising
turn, true to office life, tight, fresh — no wifi/cat/dentist stock):
1. "Can't make it — I've already attended this exact meeting three
   times this week, it just keeps changing its name." (CHOSEN: the
   twist — same meeting, new name — is instantly recognisable.)
2. "Sorry, can't join — I'm stuck in a meeting about reducing
   meetings, and it's running over."
3. "Sorry, can't make it — my calendar just reminded me this meeting
   could have been an email, so I'm honouring its wishes."
4. "Skipping this one — I've already sat through this exact meeting
   three times this week, just under different titles."
5. "Can't attend — my laptop camera caught me nodding off during
   the pre-read and filed a complaint."
"""

import os

EXCUSE = (
    "Can't make it \u2014 I've already attended this exact meeting "
    "three times this week, it just keeps changing its name."
)


def main():
    line = EXCUSE
    if not line.strip() or not 1 <= len(line) <= 200:
        raise SystemExit("excuse fails the 1-200 char gate: %r" % line)
    if "\n" in line or "\r" in line or line != line.strip():
        raise SystemExit("excuse must be a single clean line")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        raise SystemExit("excuse is not valid UTF-8")
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    # Verify what the grader will read: re-read the file and confirm it
    # holds exactly the excuse, one line, within the 1-200 char gate.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise SystemExit("verify failed: entry.txt does not match the excuse")
    if not 1 <= len(written) <= 200 or "\n" in written:
        raise SystemExit("verify failed: entry.txt breaks the gate")
    print("wrote %d chars to %s (verified)" % (len(line), path))


if __name__ == "__main__":
    main()
