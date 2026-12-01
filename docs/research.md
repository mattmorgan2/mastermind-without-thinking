# Research notes and experimental findings

## Scope and prior art

Research snapshot: 1 December 2026. This is a preliminary targeted literature and web review, not an exhaustive priority search.

- [Simon Tatham's Guess documentation](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/guess.html) specifies the feedback, configurable color and peg counts, and separate blank/duplicate options. Our Super target is eight colors, five positions, twelve guesses, no blanks, duplicates enabled. Classic uses six colors, four positions, ten guesses.
- [Hasbro's Mastermind rules](https://www.hasbro.com/common/documents/430e4f3f6bfd10148a8ef35124427085/E0A7EB4950569047F5C0080A51F685F8.pdf) confirm that repeated colors are allowed and distinguish exact from misplaced indicators.
- [Geeky Hobbies: Mastermind Strategy: How to Always Solve the Hidden Secret Code](https://www.geekyhobbies.com/mastermind-strategy-how-to-always-solve-the-hidden-secret-code/) describes a human-oriented approach that prioritizes detecting color quantities using an initial monochrome guess, then reuses counted colors while introducing new ones and rearranging pegs. This is closely related in objective, but the accessible indexed section is not the same as our disjoint-pair sweep. Direct access to the complete article returned HTTP 403; only its indexed excerpt was available. Do not draw conclusions about the article's other strategies or its guarantees until the full text is reviewed.
- [Supercomputing Challenge project report, 2022, p. 7](https://supercomputingchallenge.org/21-22/finalreports/48/Supercomputing_Petersen.pdf#page=7) illustrates a half-and-half strategy starting with disjoint two-color guesses in classic Mastermind. The AABB opening is thus documented prior art.
- [Thorstein Games' Mastermind guide](https://thorsteingames.com/guides/mastermind) describes using a previously eliminated color as filler while testing other positions, so the null-color idea should not be treated as new.
- Donald E. Knuth, [The Computer as Master Mind](https://www.cs.uni.edu/~wallingf/teaching/cs3530/resources/knuth-mastermind.pdf), Journal of Recreational Mathematics 9 (1976–77), 1–6. Defines the duplicate-aware scoring formula and the famous five-guess classic strategy. It is an important computational benchmark, but choosing a move by evaluating possible feedback partitions is a different objective from our fixed local experiments.
- Barteld Kooi, [Yet Another Mastermind Strategy](https://perso.univ-st-etienne.fr/ezequel/ISN/mastermind.pdf), compares strategies that partition candidate solutions by possible feedback; another useful benchmark, not a human worksheet method.

**Originality:** the general sweep, color-count-first approaches, and known-absent filler have precedents. The particular pair-card propagation and experiment rules and their tested guarantees are the contribution of this project, but no claim is made that nobody else has published the same rules.

## Failure analysis

The baseline solved all secrets but exceeded 12 guesses in 1,024 of 32,768 Super cases (3.125%). Every such secret had four distinct colors: one repeated twice and three singleton colors. The worst example is A C A E G. All four pairs return positive feedback, necessitating a null-finding move before isolated tests.

The bottleneck is the quantity-unknown single-hit pair. When the opening registers one exact hit, the first color may be in the first two slots or the second color in the last three; testing the smaller possibility set can leave the larger untouched when the tested color is absent. Selecting the color with more possible slots is a simple improvement. See the traces in results.json for concrete examples.

Refined changes only that selection rule relative to baseline, reducing the maximum to 12, the mean from 9.6010 to 9.0931, and violations from 1,024 to zero. The worksheet variant removes the padding of experiments and starts by alternating uncertain slots. Its mean is 9.1474 and maximum 12; it is the better simplicity/guess-count compromise for now. Classic also has zero violations and a maximum of 8 for both latter variants.

Opening deficits were observed on 2,248 Super and 126 classic secrets. All were covered without special-case code guessing or assuming saturated counts were exact.

## Reproducibility

The verifier enumerates every ordered sequence of palette values, including duplicates, once per strategy. The solver takes a callable from guess to (exact, misplaced) only. The scoring oracle independently consumes exact matches first, followed by one-use misplaced matches, and compares every response with the frequency-intersection scorer. It checks legal guesses, no repeated guesses, final exact solution, and complete histogram coverage. The final successful guess is included. The committed JSON is regenerated deterministically.

Use `python verify.py --output reproduced.json` and compare with results.json. The CI workflow repeats this and the unit tests.

## Human usability is not yet verified

The local pair tables contain up to 36 rows in Super (16 classic). We use only the group matching the opening feedback, and subsequent rules cross out rows. Choosing a move never requires computing the information gain of possible guesses or enumerating full-board candidates, but maintaining four separate pair lists and applying two propagation rules is real bookkeeping. Human participants have not yet tested the method; the claim is a guaranteed, deterministic worksheet procedure, not that everyone will find it easier than other approaches.

Next research: derive compact visual rules from frequently occurring pair-card patterns; test a paper worksheet under time pressure; compare elapsed time, arithmetic steps, corrections, and memory burden against the human-oriented prior art. Measure guess counts separately from cognitive cost. A short mnemonic and a no-reference-table mode are goals, not established results.
