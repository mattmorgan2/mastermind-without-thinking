# Mastermind without thinking (well, with a little crossing out)

*Draft — not published.*

I enjoy playing Simon Tatham's Guess, a version of Mastermind. On the Super setting there are eight colors, five holes and twelve guesses. The mistake I used to make was trying to make every guess look like the answer. Instead, a guess can be an experiment.

Here's how I start. Give the eight colors letters, and try AABBB, CCDDD, EEFFF and GGHHH. Stop as soon as the total number of feedback dots across those rows is five. If you have five dots, you've accounted for every peg. If after all four rows you have fewer, the code repeats a color more often than you have tested it. Three As, for example, only give you two hits against AABBB.

The fun part comes next. Find a color that you know is not in the answer. That color is your null: it takes up a hole without contributing to the score. Put a color you want to investigate in one or two spots, and fill everything else with the null.

Suppose you have one blue peg, and it could be in either the first or the third position. Guess blue in the first position, null everywhere else. A black dot means the first position. A white dot means the third. You don't have to consider what the other four positions might be.

The same trick works with repeated colors; the total can tell you how many matches you got, and the black count tells you where they were. Keeping a little worksheet of possible placements for each pair lets you reuse all the earlier feedback. Cross out placements that disagree with the experiment, and placements that conflict with the other pairs.

We asked a computer to follow these rules for every possible code, without letting it see the answer. That's 32,768 different codes, including five identical colors. The initial version missed the twelve-guess budget 1,024 times. A simple change fixed the problem: when we don't know the number of pegs of a color, try the color with more possible positions, not fewer.

The current worksheet version has the following results:

- Super: every code solved in at most 12 guesses, averaging 9.15.
- Classic: every code solved in at most 8 guesses, averaging 6.73.

There is a catch. The worksheet isn't quite the completely effortless mental method that the title promises. Some feedback patterns give us several dozen possible pair placements to start with. We're working toward a reference-free version, and it would be great to test it on actual humans. The computer proof tells us the rules work, not that using them will feel easy.

Also, none of the individual tricks is necessarily new. Pair openings and discarded colors have both appeared elsewhere, and researchers have had very good Mastermind algorithms since the 1970s. The point of this exercise is different: what happens if we optimize for decisions that are easy for a person to make rather than decisions that save the most moves?

Try the worksheet and judge for yourself. See the project README for the complete rules, the downloadable reference cards, and the reproducible results.
