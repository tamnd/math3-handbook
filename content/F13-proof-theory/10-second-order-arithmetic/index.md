---
title: Subsystems of second-order arithmetic
---

On a screen there is a number between 0 and 1. It starts at 0. From time to time it jumps up, and it never falls. A program computes it, and you may read the program and watch the screen for as long as you like. Can you say near which number the display will end?

It has such a number, says a theorem of analysis: a rising sequence with an upper bound has a limit. But perhaps a large jump comes only after a million years. In @fig:soar-opening the display stands still for some time, and then it jumps again.

::: figure fig:soar-opening {fig=f13-soar-opening width=0.9}
The sums of the example in @sec:soar-opening, stage by stage. The display jumps at the stages 2, 3, 5 and 7, each time by the share of one program that halts. The dashed line is the limit $\frac{45}{64}$. At stage 4 nothing shows that two more jumps will come.
:::

We shall build a display for which no program finds the limit. So the theorem gives us a number that we cannot compute. This is not a fault of the theorem. It tells us that the proof uses a set of numbers that no program decides, and we can ask which one.

The theories of the last two chapters spoke only about numbers. Now they speak about numbers and about sets of numbers, and a real number is such a set. The weakest theory asks only for the sets that a program can compute from given sets. Stronger theories ask for more sets, and prove more theorems. Then a new kind of question can be asked. Take a theorem of analysis. Which sets *must* a theory have, so that it can prove the theorem? For many theorems the answer is exact: over the weakest theory, the theorem and the axiom about sets follow from each other. The search for such answers is called reverse mathematics, because it goes from the theorem back to the axiom.

@sec:soar-opening builds the sequence without a computable limit. @sec:soar-language gives the language and the base theory $\mathsf{RCA}_0$, and @sec:soar-omega-models describes its models with the true numbers. @sec:soar-aca is about the axiom that the theorem on limits needs. @sec:soar-wkl has a weaker axiom, on trees of zeros and ones, and @sec:soar-low-basis proves that it is weaker. @sec:soar-conservation asks what the new sets tell us about numbers. @sec:soar-five looks at all five systems, and in @sec:soar-computing a program computes the first stages.

## Goals

After this chapter you can:

- show that a computable rising sequence of fractions may have a limit that is not computable;
- say which sets a theory of numbers and sets has to contain, and check whether a family of sets is a model;
- prove that a theorem is equivalent to an axiom on sets, in both directions;
- find a path through a tree of zeros and ones that does not compute the halting problem;
- show that a theory with sets proves no new sentences about numbers;
- name the five systems, a theorem that is equivalent to each, and what is proved here and what is only stated.

## Prerequisites

From F5 you need the halting problem (@thm:halt-halting), programs with an oracle and the jump (@def:ahier-turing-reducible, @def:ahier-jump, @thm:ahier-jump). From F2 you need the completeness theorem, models of arithmetic with strange numbers, and the lemma of König (@thm:psc-konig). From Chapter 8 you need $\mathsf{I}\Sigma_1$ and what it proves (@sec:frag-isigma-one).

@sec:soar-conservation uses also the ordinal of $\mathsf{PA}$ from Chapter 4, and @sec:soar-five uses @thm:frag-parsons. If you do not know Chapter 4, you can leave out @cor:soar-aca-ordinal.
