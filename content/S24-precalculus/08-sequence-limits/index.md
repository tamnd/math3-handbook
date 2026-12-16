---
title: "Where does a sequence go? Limits of sequences"
---

Set a calculator to radians, type 1, and press the cosine button again and again. The display shows 0.5403, then 0.8576, 0.6543, 0.7935, 0.7014, 0.7640, 0.7221, 0.7504, and so on. The numbers jump up and down, but the jumps shrink. After about fifty presses the display shows 0.739085133 and stays there. Does this happen from every starting number? Is there a number at the end, and how could we know it, when we can never press the button infinitely often?

::: figure fig:sql-opening {fig=s24-sql-opening width=0.9}
The numbers $x_0 = 1$ and $x_{n+1} = \cos x_n$ for $n = 0, 1, \dots, 24$. They jump across the dashed line at $0.739\ldots$, the one number with $\cos x = x$, and close in on it.
:::

@fig:sql-opening shows the first 25 numbers as dots. Other buttons play the same game with a different ending. Pressing the square root button from 100 gives 10, 3.162, 1.778, 1.334, and the numbers close in on 1. Pressing the square button from 1.1 gives 1.21, 1.4641, 2.1436, 4.5950, 21.114, and soon the display overflows. In S20 we met sequences, and we saw that the partial sums of some series settle near a number. This chapter asks the general question: where does a sequence go when its terms go on for ever? We give the answer a precise meaning, the limit, and we learn rules that compute limits without tables. With them we answer the question of the calculator, and we see why the number $e$ of S18 and the number $\pi$ are limits.

::: note {for=teachers}
@sec:sql-tables looks at sequences as dots, at recursive rules with their cobweb pictures, and at the method of Heron for square roots. @sec:sql-tends defines the limit with a tolerance $\varepsilon$ and an index $N$, as in the sum of a series of S20, and proves that a limit is unique and that a convergent sequence is bounded. @sec:sql-rules proves the rules for sums, products and quotients and the squeeze. @sec:sql-growth defines the phrase "tends to infinity", ranks the sequences $\log_2 n$, $n^k$, $b^n$, $n!$ and $n^n$ by speed, and proves that an increasing sequence with an upper bound has a limit. The proof takes the completeness of the real numbers on trust, as S18 did. @sec:sql-e treats $e$ and $\pi$ as limits and proves that $e$ is irrational. The usual mistakes are to think that "getting closer" means "having the limit", to apply the rules when a limit does not exist, and to believe a table of the first terms. Allow time for the definition: students should play the game of $\varepsilon$ and $N$ with numbers before they meet it in letters. A calculator or a spreadsheet is useful throughout.
:::

## Goals

After this chapter you can:

1. read a sequence from a formula, a recursive rule or a picture of dots, and draw the cobweb of a recursive rule;
2. state the definition of the limit of a sequence, and for a given tolerance find an index from which all terms are within it;
3. compute limits of sums, products, quotients and rational expressions in $n$ with the rules, and use the squeeze when a sequence lies between two others;
4. decide whether a sequence tends to infinity, and compare the speeds of $\log_2 n$, $n^k$, $b^n$, $n!$ and $n^n$;
5. use the theorem on increasing bounded sequences, and explain why $\left(1 + \frac1n\right)^n$ tends to $e$, why $n\sin\frac{\pi}{n}$ tends to $\pi$, and why $e$ is irrational.

## What you need

From S12 you need the [[square-root|square root]]. From S18 you need [[compound-interest|compound interest]], the [[number-e|number $e$]] with its two rows $\left(1 + \frac1n\right)^n$ and $\left(1 + \frac1n\right)^{n+1}$ and its series @thm:enum-series, the [[logarithm|logarithm]], the inequality of Bernoulli @prop:dbl-bernoulli and the completeness of the real numbers @rem:rexp-complete. From S19 you need [[radian|radians]]. From S20 you need [[number-sequence|sequences]], [[recursive-rule|recursive rules]], [[mathematical-induction|induction]], [[geometric-sequence|geometric sequences]] with @thm:gsq-size, and the [[sum-of-infinite-series|sum of a series]] from @def:inf-sum. From this book you need the absolute value inequalities of @sec:ieq-absolute, the triangle inequality @thm:ieq-triangle, and the squeeze for $\frac{\sin x}{x}$ in @thm:nfo-sinc.
