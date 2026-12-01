# The worksheet method, step by step

## Vocabulary

Call the colors A through H (A through F for classic). A *black* dot is a correct color in the correct place; a *white* dot is a correct color in a different place. The *total* is black plus white. The dots do not identify specific positions.

Each pair gets a worksheet of possible partial arrangements. A reference card such as `A.B..` means A in slot 1, B in slot 3, and neither of these two colors in the other slots. Dots on the worksheet are not blanks in the game or necessarily absent colors: they are positions belonging to other pairs. Relabel A/B in the reference table to the actual pair colors.

## 1. Sweep the palette in pairs

For Super, play AABBB, CCDDD, EEFFF, GGHHH. Classic uses AABB, CCDD, EEFF. As soon as the sum of totals equals the number of positions, stop the sweep. If an opening solves the board, stop immediately.

For each played pair, take the cards matching its exact and total feedback from the [Super](cards-5.md) or [classic](cards-4.md) table. Untested colors are impossible if the cumulative total reached the board length.

**Why the sweep works:** if the secret has a copies of the first color and b of the second, an AABBB row scores min(a,2)+min(b,3) total. Each pair is disjoint from every other pair. Their cumulative total can never exceed five. If it equals five, every secret peg has been accounted for. If the final total is below five, every color has been tested and the missing hits are definitely extra repetitions beyond the capacity of one or more guesses. Do not infer that a color with a saturated count occurs exactly that many times.

In the classic game the caps are two and two, and the cumulative target is four.

Example: AAAAA earns only two dots against AABBB. The other opening pairs earn zero. Keep the cards that allow A to occur three, four or five times, then use the total board length to force five.

## 2. Cross off cards using two rules

Repeat these rules until nothing else is crossed off:

- **Quantity rule.** For every pair, the smallest and largest number of occupied slots among its remaining cards gives its count range. Every board has exactly five pegs (four in classic). Cross off any card whose pair count, even when combined with the minimum or maximum counts of the other pairs, cannot reach exactly the board length. Use the worksheet's pair-count column to do this. For example, if two remaining pairs must contribute at least two and one pegs, your pair cannot contribute more than two.
- **Column rule.** In any position, if a pair occupies that position on every surviving card, cross off every card of other pairs occupying it. Similarly, if just one pair has any card occupying the position, cross off all that pair's cards that leave the position empty.

These are independent local deductions, not a requirement to combine every possible set of cards. If all pairs have one surviving card, combine them and play the answer. Always count that last row.

## 3. Find a null color

Use the earliest color in palette order that is known absent: an untested color after the cumulative target, a color from a zero-hit pair, or a color absent on every surviving card of its pair.

If none is known absent, choose the pair with the fewest surviving cards for which at least one color has an uncertain count; break ties by palette order. Test the first color in that pair whose count varies by filling the entire board with it. The black count gives its exact quantity. Cross off any cards disagreeing. Return to step 2 and repeat as needed.

A null must exist because there are more available colors than positions. Do not use an arbitrary color as filler. The exact count tests reveal an absent color or force enough information to eventually identify one.

## 4. Run a controlled experiment

Once a null color is known, repeat:

1. Pick the unresolved pair with the fewest surviving cards (ties go to the earlier pair).
2. For each of its two colors, mark its *uncertain slots*: a color can appear there on some remaining cards but not others. Ignore any color with no uncertain slots.
3. If either eligible color has an unknown quantity, choose an unknown-quantity color. If both have unknown quantities, choose the one with **more** uncertain slots. Otherwise choose the color with **fewer** uncertain slots. Ties go to the earlier color.
4. Test alternate uncertain slots, starting at the left (first, third, fifth in the list, not necessarily in the board). Place the chosen color in those slots and the null in every other slot. If every remaining card predicts exactly the same black and total for this experiment, instead test only the first uncertain slot. A single uncertain slot must give different black counts on at least two cards.
5. For every card of that pair, predict black dots by counting the chosen color in the tested slots. Predict total dots as the lesser of the chosen color's count on the card and the number of tested slots. Cross off cards whose predicted black or total differs from the actual feedback. The null adds no dots.
6. Return to step 2.

For example, if a selected color may be in slots 1, 3, and 4, test it in slots 1 and 4. If there is only one copy and you earn one white dot, it must be in slot 3. If there are no total dots, it is absent.

## Why this terminates and is correct

For valid feedback, the true partial arrangement remains in every pair's deck throughout. Opening cards use the exact Mastermind count formula. Quantity and column deductions eliminate only impossible arrangements. The null experiment filters by exact feedback, and the fallback to one uncertain slot makes strict progress. Once one card per pair remains, the concatenation is the secret. We have verified the maximum number of moves for the two exact configurations exhaustively; we do not claim a general formula for arbitrary board sizes.

## Experimental variants

The baseline picked the color with fewer uncertain positions in step 4 regardless of quantity knowledge. It used the refined probe below. Its worst cases ran over the Super move limit.

The refined variant uses the corrected color selection, then tries the first half (rounded up) of uncertain slots. If quantity is unknown, add the earliest slots outside that uncertain list until the number of tested slots reaches the maximum possible count if feasible. If the experiment is uninformative use alternate slots, then a single slot. It has a slightly lower mean, but the recommended worksheet version drops this padding rule entirely.
