---
title: The real numbers are uncountable
---

F1, Chapter 10 calls a set countable when it is finite or its elements can be listed as a sequence $x_1, x_2, x_3, \dots$ in which each element appears. The natural numbers, the integers and the rationals are countable; F1 lists the rationals along a zigzag through a grid of fractions. The real numbers are not countable. Georg Cantor proved this in 1874 with nested intervals [@cantor1874], seventeen years before his better-known diagonal argument of 1891. We follow the idea of his first proof.

::: theorem thm:reals-uncountable (The reals are uncountable)
For each sequence $x_1, x_2, x_3, \dots$ of real numbers there is a real number in $[0, 1]$ that is not a term of the sequence. So $[0, 1]$ and $\mathbb{R}$ are uncountable.
:::

::: proof
We build nested closed intervals $I_0 \supseteq I_1 \supseteq I_2 \supseteq \dots$ such that $I_n$ has length $3^{-n}$ and $x_n \notin I_n$. Let $I_0 = [0, 1]$. Suppose that $I_{n-1} = [a, b]$ is built. Cut it into three closed thirds,
$$ [a, a + h], \quad [a + h, a + 2h], \quad [a + 2h, b], \qquad h = (b - a)/3 . $$
Two of the thirds meet only at a point, and the first and the last do not meet, so the point $x_n$ lies in at most two of the thirds. Let $I_n$ be the leftmost third that does not contain $x_n$.

The intervals $I_n$ are nested, closed and bounded, and $3^{-n} < 1/n$ for $n \ge 1$, so by @cor:reals-one-over-n their lengths become smaller than any $\varepsilon > 0$. By @prop:reals-nested-intervals they have exactly one common point $y$, and $y \in [0, 1]$. For each $n$, $y \in I_n$ and $x_n \notin I_n$, so $y \neq x_n$. So $y$ is not a term of the sequence.

No sequence lists all of $[0, 1]$, and $[0, 1]$ is infinite, so $[0, 1]$ is uncountable. A subset of a countable set is countable (F1, Chapter 10), so $\mathbb{R}$ is uncountable too.
:::

::: lean thm:reals-uncountable
:::

::: example ex:reals-uncountable-run (The proof on a list)
Let the list begin $0.2$, $0.5$, $0.35$, $0.39$. Then $x_1 = 0.2$ lies in $[0, \tfrac13]$, so $I_1 = [\tfrac13, \tfrac23]$. Next $x_2 = 0.5$ lies in the middle third $[\tfrac49, \tfrac59]$ of $I_1$, so $I_2 = [\tfrac13, \tfrac49]$, the leftmost third. Next $x_3 = 0.35$ lies in the first third $[\tfrac{9}{27}, \tfrac{10}{27}]$ of $I_2$, so $I_3 = [\tfrac{10}{27}, \tfrac{11}{27}] \approx [0.3704, 0.4074]$. Last, $x_4 = 0.39$ lies in the second third of $I_3$, so $I_4 = [\tfrac{30}{81}, \tfrac{31}{81}] \approx [0.3704, 0.3827]$. The number $y$ that the full list produces lies in $I_4$, so it differs from all four terms. @fig:reals-uncountable-thirds draws the four steps.
:::

::: figure fig:reals-uncountable-thirds {fig=n1-uncountable-thirds width=1}
Cantor's argument on the list $x_1 = 0.2$, $x_2 = 0.5$, $x_3 = 0.35$, $x_4 = 0.39$. Each row shows one interval, enlarged and cut into thirds. The kept third, in colour, is the leftmost third that misses the point of the list (filled dot), and the next row enlarges it. The kept thirds close in on a number that differs from each $x_n$.
:::

The proof uses completeness through @prop:reals-nested-intervals, and it needs it: run in $\mathbb{Q}$ with a list of all rationals, the same construction gives nested intervals with no rational common point. That is no contradiction. It only shows again that nested intervals in $\mathbb{Q}$ may have an empty intersection.

F1, Chapter 10 proves with the diagonal argument that the set of sequences of 0s and 1s is uncountable. The same idea works for decimal expansions. From a list of numbers in $[0, 1]$, build a number whose $n$-th decimal differs from the $n$-th decimal of $x_n$. Avoid the digits 0 and 9, so that the trouble with $0.999\dots = 1$ of @sec:nested-intervals does not arise. @exr:reals-diagonal asks for the details.

Since $\mathbb{Q}$ is countable and $\mathbb{R}$ is not, the irrational numbers are uncountable. If they formed a sequence, we could merge it with a list of $\mathbb{Q}$, taking terms from the two lists in turn. That would list all of $\mathbb{R}$. So in the sense of counting, almost every real number is irrational, even though each interval contains rationals.

::: check chk:reals-uncountable
1. Continue @ex:reals-uncountable-run with $x_5 = 0.38$. Which third of $I_4$ is $I_5$?
2. Why may the point $x_n$ lie in two of the thirds, but not in all three?
3. Is the set of all real roots of the equations $x^2 = q$ with $q \in \mathbb{Q}$, $q \ge 0$, countable?
:::
