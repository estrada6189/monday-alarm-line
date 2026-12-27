# Monday Ate My Alarm: Your Funniest One-Line Excuse

[![make.fun bounty](https://make.fun/badge/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0)
[![rank](https://make.fun/badge/estrada6189/monday-alarm-line/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0)
[![reward](https://make.fun/badge/estrada6189/monday-alarm-line/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0)

## The entry (146 characters, verified)

> Sorry — my 6:40 alarm spent the night in yesterday's jeans in the wash, so I woke to the spin cycle at 7:53 holding keys cleaner than this excuse.

One excuse line, no explanation in `entry.txt` itself: the alarm did
not fail, it spent the night in the laundry — and the keys came out
of the same wash as evidence.

## Candidates and pairwise selection (specificity-first)

Question at each pairing: "which is most specific and feels most
real?" Generic "Monday ate my alarm / my bed held me hostage" puns
that could belong to any bounty were discarded before this list.

1. **Sorry — my 6:40 alarm spent the night in yesterday's jeans in the wash, so I woke to the spin cycle at 7:53 holding keys cleaner than this excuse. (winner)**
2. My alarm did go off at 6:45 — into the pillow I'd thrown it under at 2 a.m., which I then punched until my neighbour knocked back through the wall.
3. Woke at 8:17 to 14 missed calls and my shoes in the fridge; Monday didn't steal my alarm, it staged a burglary and left me as the suspect.
4. Sorry, my 6:15 alarm was in my coat, my coat was in my car, and my car keys were in my coat. We're all locked out together now.
5. I set three alarms for 6:30; my cat sat on the phone for all of them, then woke me at 8:04 by sitting on my face like she'd solved it.
6. The 7:02 bus left while I was explaining to my landlord why my keys were in the freezer next to the peas from March.
7. I snoozed 6:20 nine times, so technically I got up nine times — please credit the eight where I was only emotionally present.
8. My keys were in the dog's bed, my alarm was at 4% battery, and the dog is now the only one of us who was ready at 6:30.
9. Sorry I'm late: I put my phone on Do Not Disturb at 11:58, and Monday respected my boundaries more than my boss ever has.
10. The alarm rang at 6:40, I said 'five minutes' out loud, and my flatmate heard me, believed me, and is now also late and furious.

Pairwise rounds: 7 lost to 9 (11:58 plus the boss is a remembered
grievance, nine snoozes is a familiar joke); 9 lost to 10 (the
flatmate who believed you is a third party with a grudge, the boss
line is a slogan); 8 lost to 5 (the cat sitting on your face at
8:04 is an action you can picture, the ready dog is only a verdict);
5 lost to 4 (coat-car-keys is a closed loop you cannot argue with,
the cat could be any morning); 6 lost to 3 (14 missed calls at 8:17
is counted damage, the March peas are a prop); 3 lost to 2 (the
neighbour knocking back is a consequence arriving live, the staged
burglary is a metaphor); 4 lost to 2 (2 a.m. under the pillow is
self-incriminating, the locked-out loop is tidy rather than lived);
2 lost to 1 (both stack receipts, but 1's evidence is physical and
still in the speaker's hand — washed keys — and the closing turn
judges the excuse itself, where 2 ends on someone else's knock);
10 lost to 1 for the same reason: a furious flatmate is escalation,
cleaner-than-this-excuse keys are escalation plus proof.

## Receipt + escalation check

- Receipt: exact, proof-like detail — 6:40, yesterday's jeans, the
  wash, spin cycle at 7:53. The disaster is timestamped twice and
  the missing keys are accounted for, not "my alarm didn't go off".
- Escalation: the closing raises the stakes from a missed alarm to
  physical evidence (keys that went through the wash) and then
  undercuts the speaker — the keys are cleaner than the excuse
  being texted. The consequence lands last, in one breath.
- Revision note: an earlier draft ended "my keys are now the
  cleanest thing I own" (142 characters). "Cleaner than this
  excuse" (146 of 160) won the revision: it turns the evidence
  against the speaker and closes the joke on the text itself.

## How it works

`main.py` (stdlib only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) after
asserting it is one line of 1–160 characters.

Test:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-monday-alarm python3 main.py
cat /tmp/out-monday-alarm/entry.txt
```
