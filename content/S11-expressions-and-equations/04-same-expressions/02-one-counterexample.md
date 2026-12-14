---
title: One counterexample
---

Mia says: "$(a + b)^2$ is $a^2 + b^2$. You square each part." Is she right? Try $a = 3$ and $b = 2$. Then $(a + b)^2 = 5^2 = 25$, but $a^2 + b^2 = 9 + 4 = 13$. @fig:sam-square-sum shows the two numbers as squares of small squares.

::: figure fig:sam-square-sum {fig=s11-sam-square-sum width=0.6}
(a) The square of side $3 + 2$ holds 25 small squares. (b) The squares of side 3 and side 2 hold only 13. The two grey rectangles of (a) are missing.
:::

One pair of numbers is enough. Mia claims that the two expressions agree for every pair, and the pair $a = 3$, $b = 2$ breaks that claim.

::: definition def:sam-counterexample (Counterexample) {lean="none: a word for a way to disprove a claim, not a statement"}
A claim says that something is true for every number. A **counterexample** to the claim is one number, or one choice of numbers for the letters, for which it is false.
:::

To show that two expressions are not equivalent, you need one counterexample. To show that they are equivalent, no number of examples is enough: you need a proof. @fig:sam-counter-table tests Mia's claim with five pairs.

::: figure fig:sam-counter-table {fig=s11-sam-counter-table width=0.65}
$(a + b)^2$ and $a^2 + b^2$ for five pairs. The framed columns agree, because $a = 0$ or $b = 0$. Each shaded column is a counterexample.
:::

The table holds a warning. If Mia tests only pairs with a zero in them, she finds no counterexample. A bad choice of test numbers can hide the truth.

::: example ex:sam-counterexamples (Three counterexamples)
Each claim is false. We give one counterexample and check it.

1. Claim: $2(x + 3) = 2x + 3$. Take $x = 0$. The left side is $2 \cdot 3 = 6$. The right side is $3$.
2. Claim: $\frac{x}{2} + \frac{x}{3} = \frac{x}{5}$. Take $x = 6$. The left side is $3 + 2 = 5$. The right side is $\frac{6}{5}$.
3. Claim: $-(x - 3) = -x - 3$. Take $x = 0$. The left side is $-(-3) = 3$. The right side is $-3$.
:::

::: example ex:sam-not-counter (Not a counterexample)
Claim: $(2x)^2 = 4x^2$. Ben tries $x = 3$. The left side is $6^2 = 36$. The right side is $4 \cdot 9 = 36$. The values agree, so $x = 3$ is not a counterexample. In fact the claim is true, because $(2x)^2 = 2x \cdot 2x = 4 \cdot x \cdot x$.
:::

## How to look for a counterexample

Two expressions can agree at some numbers and differ at others. @fig:sam-test-numbers shows $2x$ and $x^2$. They agree at $0$ and at $2$, but they are not equivalent.

::: figure fig:sam-test-numbers {fig=s11-sam-test-numbers width=0.55}
$2x$ and $x^2$ agree in the framed columns, at $x = 0$ and $x = 2$. The column $x = 1$ is a counterexample.
:::

Use these steps.

1. Try $x = 0$, $x = 1$ and $x = 2$. They are easy to compute.
2. If the values agree, try $x = 3$, a negative number and a fraction.
3. When the values differ, compute both sides again with care.
4. Write the counterexample with both values.

If all your tests agree, do not stop with the word "equivalent". Look for a proof, as in @sec:proofs-with-letters.

::: pitfall pit:sam-square-sum (The square of a sum)
$(a + b)^2$ is not $a^2 + b^2$. The square of a sum also holds the two rectangles $ab$ of @fig:sam-square-sum. In @sec:proofs-with-letters we prove that $(a + b)^2 = a^2 + 2ab + b^2$.
:::

::: pitfall pit:sam-check-counter (Check a counterexample twice)
Leo tests the claim $(2x)^2 = 4x^2$ at $x = 3$. He computes $4x^2$ as $(4 \cdot 3)^2 = 144$ and says that the claim is false. His error is in the order of operations: the power comes first, so $4x^2 = 4 \cdot 9 = 36$. A false counterexample is worse than none. Compute each side again, with brackets, before you say "counterexample".
:::

::: check chk:sam-counter
1. Find a counterexample to the claim $3(x + 1) = 3x + 1$.
2. Is $x = 2$ a counterexample to the claim $x^2 = 2x$? Is $x = 5$?
3. Find a counterexample to the claim $(a - b)^2 = a^2 - b^2$.
:::
