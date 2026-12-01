# Mastermind without thinking

An experimental, human-oriented strategy for Mastermind. The aim is to make the next move routine, rather than find the smallest possible number of moves.

**Verified result:** the worksheet strategy solves all 32,768 five-position, eight-color codes in at most **12 guesses**, and all 1,296 classic four-position, six-color codes in at most **8 guesses** (duplicates allowed, no blanks).

This first version is **worksheet-assisted**, not yet a proven easy-to-memorize mental algorithm. It uses small, fixed reference tables for two colors at a time, crossing off impossible placements and making controlled experiments with an absent color. It never enumerates complete candidate codes, evaluates all possible guesses, or uses a solver's secret. No human usability trial has been conducted.

## Peg-by-peg method (no arrangement worksheet)

**Recommended method:** keep correct pegs, add one test peg, fill forced holes, and work on the opening rows with the fewest dots first. For one-dot rows, test the larger group first. The new worksheet-free solver finishes **all 32,768 Super secrets within 12 guesses** (average 9.4722), and all 1,296 classic secrets within 9 (average 6.9190). The previous 13-guess strategy remains available for comparison. See [instructions and results](peg-scan.md), [implementation](peg_scan.py), and [exhaustive refinement results](peg-refinements-results.json).

## Worksheet results

| Game | Strategy | Codes | Mean guesses | Maximum | Over game limit |
|---|---|---:|---:|---:|---:|
| Super (5 positions, 8 colors, 12 guesses) | Baseline | 32,768 | 9.6010 | 13 | 1,024 |
| Super | Refined | 32,768 | 9.0931 | 12 | 0 |
| Super | Worksheet | 32,768 | 9.1474 | 12 | 0 |
| Classic (4 positions, 6 colors, 10 guesses) | Baseline | 1,296 | 6.9282 | 9 | 0 |
| Classic | Refined | 1,296 | 6.6319 | 8 | 0 |
| Classic | Worksheet | 1,296 | 6.7307 | 8 | 0 |

The simpler worksheet costs about 0.054 extra guesses on average for Super and 0.099 for classic compared with the refined rule. All guesses, including opening tests and the final successful answer, count. Means weight each possible secret equally.

The most complex **individual pair** table has 36 possible rows for Super and 16 for classic. This is far smaller than 32,768 or 1,296 whole codes, but the manual burden is still real. Reducing that burden is the next research question.

## Try it

Python 3.10+; no third-party dependencies.

```bash
python demo.py --seed 42       # play through a random secret
python demo.py --secret AACFG
python demo.py --classic --secret ACDF
python demo.py --manual        # enter feedback from an actual game
python web_demo.py             # visual demo; open http://127.0.0.1:8000
python -m unittest tests.py
python verify.py               # reproduce results.json (all three variants, both settings)
python make_cards.py           # regenerate the printable reference
python verify_peg_scan.py      # reproduce original peg-scan results
python verify_refinements.py   # reproduce the new 12-guess guarantee
```

## Read more

- [Human-executable rules](docs/strategy.md)
- [Five-position reference cards](docs/cards-5.md) and [four-position reference cards](docs/cards-4.md)
- [Research and tradeoffs](docs/research.md)
- [Verification output](results.json) — full histogram, failure categories and worst-case traces
- [Draft blog post](docs/blog-draft.md)

The target is Simon Tatham's Guess, Super configuration, with blanks disabled. Standard black and white feedback only; colors are labeled in palette order A through H rather than assigned a particular hue.

## Status

The exhaustive verification is complete for this worksheet algorithm. The local browser demo runs with Python and no dependencies; public deployment and prospective usability studies are future work. The project has not established novelty; its opening and null techniques have published antecedents.
