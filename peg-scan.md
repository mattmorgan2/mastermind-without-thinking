# Peg-by-peg experiments (second research iteration)

This is a deterministic extension of Matt's actual play, observed in a game
with the secret RYRPO. Unlike the worksheet methods, it never produces or
filters a list of potential arrangements. The player keeps correct pegs fixed
and adds one test peg at a time. The implementation uses a record of confirmed
pegs, per-pair dot counts, and which slots have already been tested for the
current color. The code is an experimental operationalization, not a claim
that Matt follows exactly these rules in every situation.

## Instructions

1. Sweep the palette in pairs: AABBB, CCDDD, EEFFF, GGHHH. Stop when the
   accumulated black and white dots total five. For classic use AABB, CCDD,
   EEFF and a target of four. Stop immediately if a guess wins.
2. Use the first untested color or a color from a zero-dot row as the null.
   If the sweep ends short of the target, test each potentially saturated color
   (a pair's total is at least the number of copies of that color in its
   opening row) monochromatically, in palette order, until one count exceeds
   its opening cap. Add the difference to that pair's white-dot tally.
   There can be only one over-capacity color for these two board sizes.
   If no null is known, take the first one-dot pair and fill a row with
   its first color. If it gets zero dots, use it as null; otherwise use its
   partner. Record the exact quantities learned from monochrome tests.
3. Return to the first opening row with unused dots. Take its first color,
   then its second. Start each at the leftmost unfilled slot. Skip filled
   holes, holes already tried with this color, and holes that would spend a
   dot of a type already exhausted: a peg that matches the opening row
   uses a black dot; the other color uses a white dot. Stop testing a color
   once its known quantity is filled.
4. Copy the confirmed pegs into the next row. Fill every other hole with the
   null, except the hole selected in step 3, which gets the test color.
   Submit. Compare feedback against the number of confirmed pegs:
   - One more black: leave this peg in place and subtract the corresponding
     original black or white dot from the current pair.
   - One more white: move the test peg to the next eligible hole.
   - No additional dot: stop using this color. Its remaining quantity is zero.
   When all eligible holes have been exhausted, stop using the color. When one
   color's count is known, subtract it from the pair's total to get the other's.
5. **Forced-fill variant only:** before choosing each new test, repeat these
   shortcuts in order, restarting from the first after any new placement:
   - Count the open, still eligible holes matching the opening row. If that
     number equals its remaining black dots, place the opening-row color in
     each such hole. Do the same for the inverted opening row and white dots.
   - For either color of the pair whose quantity is known, if the number of
     eligible holes equals the remaining quantity, fill those holes.
   - After a white response to a single test, if only one eligible hole for
     that color remains, put the test peg there.
   These rules compare small counts, never lists of complete arrangements.
6. When both dot tallies reach zero, proceed to the next pair. When all
   five holes have been filled, submit the complete row if not already won.

The original interaction used a direct guess of RYRPO in seven moves, or an
extra one-peg experiment followed by the answer in eight. Our forced-fill
variant reproduces the first six guesses exactly, using brown as null, then
tests purple (rather than orange) in the fourth slot and submits the final
answer in eight moves. It is deliberately deterministic, so all unplayed
branches can be evaluated.

## Independent exhaustive results

| Game | Method | Mean | Max | Over game limit |
|---|---|---:|---:|---:|
| Super | Plain peg scan | 11.9655 | 17 | 11,649 |
| Super | Peg scan with forced fills | 9.9001 | 13 | 472 |
| Classic | Plain peg scan | 8.9221 | 12 | 102 |
| Classic | Peg scan with forced fills | 7.1312 | 9 | 0 |

Super's forced-fill method solves 32,296 of 32,768 codes within twelve guesses
(98.56%). Every code finishes by guess thirteen. The table counts all submitted
guesses, including the final answer.

Randomizing the starting palette uniformly is equivalent to randomly relabeling
the secret. There are 52 ordered equality patterns for five positions (e.g.
ABADE); every relabeling of a fixed pattern has equal probability. For every
pattern at least one relabeling finishes within twelve guesses. The worst
pattern has a failure probability of 1/21, or 4.76%. Thus no fixed secret defeats
all randomized palette orders (assuming an opponent fixes the code before the
palette is chosen). This is not a guarantee of success within twelve guesses.

## Reproduce

Run `python verify_peg_scan.py` to reproduce `peg-scan-results.json`.
The verifier enumerates all 32,768 Super and 1,296 classic ordered codes
for both variants, uses the independent exact-then-misplaced scorer in
verify.py, and checks legal, non-repeated guesses and the final exact solution.
