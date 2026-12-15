---
title: Relative frequency
---

Leo rolls a die 60 times. Each roll is one repeat of the same experiment, and he writes the result of each roll in a tally. He wants to compare his tally with the probabilities of Chapter 7.

## Trials and relative frequency

::: definition def:frq-relative (Trial and relative frequency) {lean="none: the school name for a repeat of an experiment, and the share of the repeats in which an event happens"}
Each repeat of an experiment is a **trial**. Suppose that an event A happens $f$ times in $n$ trials. Then the **relative frequency** of A is
$$\frac{f}{n} = \frac{\text{the number of trials in which A happens}}{\text{the number of all trials}}.$$
:::

The number $f$ is the frequency of A, as in Chapter 1. The relative frequency compares it with the number of trials. Like a probability, we can write it as a fraction, a decimal or a percent.

@fig:frq-die60 shows the frequencies of Leo's 60 rolls.

::: figure fig:frq-die60 {fig=s13-frq-die60 width=0.85}
Leo's 60 rolls of a die. The faces 1 to 6 came 8, 11, 9, 12, 7 and 13 times. The dashed line at 10 is a sixth of 60.
:::

::: example ex:frq-die (Leo's 60 rolls)
The face 6 came 13 times in 60 trials, so its relative frequency is $\tfrac{13}{60} \approx 0.22$. Its probability is $\tfrac{1}{6} \approx 0.17$. An even number came $11 + 12 + 13 = 36$ times, so its relative frequency is $\tfrac{36}{60} = 0.6$, while its probability is 0.5. The relative frequencies are near the probabilities, but they are not equal to them.
:::

A probability is a number that we find before the experiment, from the outcomes. A relative frequency is a number that we find after the trials, from the data. Another 60 rolls give other relative frequencies, but the probabilities stay the same.

## Relative frequencies behave like probabilities

::: proposition prop:frq-rf (Rules for relative frequencies)
Take $n$ trials of an experiment.

1. The relative frequency of every event is from 0 to 1.
2. The relative frequency of "not A" is 1 minus the relative frequency of A.
3. When every trial gives exactly one of the outcomes, the relative frequencies of all the outcomes add up to 1.
:::

::: proof
1. Let A happen in $f$ of the $n$ trials. Then $f$ is a whole number with $0 \leq f \leq n$. Divide by the positive number $n$: $0 \leq \tfrac{f}{n} \leq 1$.

2. In each trial, A happens or "not A" happens, and never both. So "not A" happens in $n - f$ trials, and its relative frequency is $\tfrac{n - f}{n} = 1 - \tfrac{f}{n}$.

3. Let the outcomes happen $f_1, f_2, \ldots, f_k$ times. Each trial is counted once, in the frequency of its outcome, so $f_1 + f_2 + \ldots + f_k = n$. Divide by $n$: the relative frequencies add up to $\tfrac{n}{n} = 1$.
:::

The proof is the same as the proofs of @sec:prb-scale and @sec:prb-not in Chapter 7, with trials in place of outcomes. So we can check a table of relative frequencies with the same rules as a table of probabilities.

::: example ex:frq-one-toss (A non-example: one toss)
Mai tosses a coin once and gets a head. The relative frequency of heads is $\tfrac{1}{1} = 1$. That does not make a head certain. One trial gives a relative frequency of 0 or 1, and it tells almost nothing about the probability. A relative frequency says more when the number of trials is large.
:::

::: example ex:frq-spinner (A spinner with four colours)
Mai spins a spinner 40 times. She gets red 15 times, blue 11 times, white 9 times and black 5 times. Find the relative frequency of each colour and of "not red".

Step 1. Find the number of trials: $15 + 11 + 9 + 5 = 40$.

Step 2. Divide each frequency by 40: red $\tfrac{15}{40} = 0.375$, blue $\tfrac{11}{40} = 0.275$, white $\tfrac{9}{40} = 0.225$ and black $\tfrac{5}{40} = 0.125$.

Step 3. Check with @prop:frq-rf: $0.375 + 0.275 + 0.225 + 0.125 = 1$.

Step 4. The relative frequency of "not red" is $1 - 0.375 = 0.625$. Check: $11 + 9 + 5 = 25$ and $\tfrac{25}{40} = 0.625$.
:::

::: pitfall pit:frq-wrong-total (Divide by the trials, not by the outcomes)
Leo got the face 6 thirteen times. He writes the relative frequency as $\tfrac{13}{6}$, because a die has 6 faces. That is larger than 1, so by @prop:frq-rf it cannot be a relative frequency. The denominator is the number of trials, 60, and not the number of outcomes.
:::

::: check chk:frq-relative
1. A coin is tossed 50 times and gives 28 heads. Find the relative frequency of heads and of tails.
2. In 80 spins, a spinner gave red 34 times. Find the relative frequency of red as a decimal and as a percent.
3. Use @fig:frq-die60. Find the relative frequency of "a number less than 3".
4. Mai writes the relative frequencies 0.4, 0.35 and 0.3 for the three colours of a spinner. Explain why she has made an error.
:::
