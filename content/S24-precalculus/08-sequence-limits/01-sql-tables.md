---
title: "Sequences as tables and as dots"
---

A sequence $a_1, a_2, a_3, \dots$ gives a number $a_n$ for every whole number $n \ge 1$, as in S20. Sometimes we start at $n = 0$ instead, as with the presses of the calculator. A sequence can be given by a formula, such as $a_n = \frac{n + 1}{n}$, or by a recursive rule, such as $x_0 = 1$ and $x_{n+1} = \cos x_n$. Before we define where a sequence goes, we look at many sequences and describe what they do.

## Sequences as dots

A table of a sequence lists $a_1, a_2, a_3, \dots$ A picture shows more at once. For each $n$ we draw the dot $(n, a_n)$, with $n$ across and $a_n$ up. The dots do not lie on a curve that we draw between them, because a sequence has no values between its whole numbers.

@fig:sql-kinds shows four kinds of behaviour. In (a) and (b) the dots close in on the dashed line at height 1, from one side in (a) and from both sides in (b). In (c) the dots never settle: they keep jumping between two heights. In (d) they rise slowly, but they do not stop below any height: $\sqrt{n} > 100$ as soon as $n > 10\,000$. We shall say that the sequences (a) and (b) have the limit 1, that (c) has no limit, and that (d) tends to infinity.

::: figure fig:sql-kinds {fig=s24-sql-kinds width=0.95}
Four sequences for $n = 1, \dots, 20$. (a) The terms $\frac{n+1}{n} = 1 + \frac1n$ fall towards 1. (b) The terms $1 + \frac{(-1)^n}{n}$ jump to both sides of 1 and close in on it. (c) The terms $(-1)^n$ jump between $-1$ and 1 for ever. (d) The terms $\sqrt{n}$ rise past every bound.
:::

::: example ex:sql-describe (Reading a sequence)
Describe the sequences $a_n = \left(\frac12\right)^n$, $b_n = \frac{(-1)^n}{n}$ and $c_n = \frac{n^2}{n + 1}$.

The terms $a_n$ are $\frac12, \frac14, \frac18, \dots$ They are positive, each is half of the one before, and they close in on 0. The terms $b_n$ are $-1, \frac12, -\frac13, \frac14, \dots$ They change sign at every step and close in on 0 from both sides. The terms $c_n$ are $\frac12, \frac43, \frac94, \frac{16}{5}, \dots$ Since $\frac{n^2}{n + 1} = n - 1 + \frac{1}{n + 1}$, they lie a little above $n - 1$, so they rise past every bound.
:::

## Recursive rules and cobwebs

The calculator game uses a rule of the form
$$ x_{n+1} = g(x_n), $$
with a function $g$ and a first term $x_0$. In S20 we met such rules for sequences of numbers. Here $g$ is one of our functions, and a picture shows where the terms go.

::: definition def:sql-cobweb (The cobweb of a recursive rule)
Draw the graph of $y = g(x)$ and the line $y = x$. Start at the point $(x_0, 0)$. Go up or down to the graph, which reaches the point $(x_0, x_1)$. Go across to the line $y = x$, which reaches $(x_1, x_1)$. Repeat: up or down to the graph, across to the line. The path is the *cobweb* of the rule, and its corners on the line are the points $(x_n, x_n)$.
:::

The step across to the line turns the output $x_{n+1}$ into the next input. If the terms close in on a number $L$, the path closes in on the point $(L, L)$. That point is on the graph and on the line, so $g(L) = L$.

In @fig:sql-cobweb (a), the graph of $\cos x$ falls where it crosses the line, and the path winds around the crossing in a square spiral. This is why the terms of the calculator jump above and below $0.739$. In (b) the graph rises at the crossing, and the path approaches it from one side, like a staircase.

::: figure fig:sql-cobweb {fig=s24-sql-cobweb width=0.95}
(a) The cobweb of $x_{n+1} = \cos x_n$ from $x_0 = 1$ winds inwards around the crossing at $0.739$. (b) The cobweb of Heron's rule $x_{n+1} = \frac12\left(x_n + \frac{2}{x_n}\right)$ from $x_0 = 3$ steps down a staircase to the crossing at $\sqrt2$.
:::

## Heron's method for square roots

Heron of Alexandria, in the first century, computed square roots by a rule that is still used in calculators. To find $\sqrt2$, take a guess $x > 0$. If $x$ is too large, then $\frac{2}{x}$ is too small, since their product is 2. Their average is a better guess.

::: example ex:sql-heron (Heron's rule for the square root of 2)
Let $x_0 = 1$ and $x_{n+1} = \frac12\left(x_n + \frac{2}{x_n}\right)$. Then
$$ x_1 = 1.5, \quad x_2 = 1.416\,666\,7, \quad x_3 = 1.414\,215\,7, \quad x_4 = 1.414\,213\,562\,4. $$
Since $\sqrt2 = 1.414\,213\,562\,37\ldots$, the guess $x_4$ is correct to 11 decimal places after four steps.
:::

How does the error shrink so fast? For every $x > 0$,
$$ \frac12\left(x + \frac{2}{x}\right) - \sqrt2 = \frac{x^2 - 2\sqrt2\,x + 2}{2x} = \frac{\left(x - \sqrt2\right)^2}{2x}. $$
So
$$ x_{n+1} - \sqrt2 = \frac{\left(x_n - \sqrt2\right)^2}{2x_n}. $$
The right side is never negative, so from $x_1$ on every guess is at least $\sqrt2$, and then $2x_n > 2$. The new error is less than half the square of the old one. An error of $0.002$ becomes less than $0.000\,002$, and an error of $10^{-6}$ becomes less than $10^{-12}$. The number of correct digits about doubles at each step.

::: pitfall pit:sql-table (The first terms can mislead)
A table of the first terms suggests where a sequence goes, but it proves nothing. The terms $a_n = \frac{1000^n}{n!}$ are $1000$, $500\,000$, about $1.7 \cdot 10^8$, and they keep growing up to $n = 999$, where they have more than 430 digits. The next term, $a_{1000}$, is equal to $a_{999}$. Yet from $n = 1001$ on each term is less than the one before, and we shall see in @sec:sql-growth that they close in on 0. Only an argument for every $n$ settles the question.
:::

::: check chk:sql-tables
1. Write the first five terms of $a_n = \frac{2n - 1}{n}$ and describe the dots.
2. Write the first five terms of $x_0 = 0$, $x_{n+1} = \sqrt{2 + x_n}$. Which number do the terms seem to approach?
3. Use Heron's rule $x_{n+1} = \frac12\left(x_n + \frac{3}{x_n}\right)$ from $x_0 = 2$ to compute $x_1$ and $x_2$. Which number do they approximate?
4. In a cobweb, which point does the path approach when the terms close in on $L$, and why is $g(L) = L$?
:::
