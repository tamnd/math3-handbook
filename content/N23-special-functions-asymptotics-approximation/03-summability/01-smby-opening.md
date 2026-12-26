---
title: What is 1 - 1 + 1 - 1 + ...?
---

## Three ways to one half

Write $a_n = (-1)^n$ for $n \ge 0$ and $s_n = a_0 + a_1 + \dots + a_n$. In the whole chapter a series starts with the term $a_0$, and $s_n$ is the sum of its first $n + 1$ terms. If a series starts at $n = 1$, we put $a_0 = 0$.

Suppose that a rule gives the series $1 - 1 + 1 - 1 + \cdots$ the sum $S$. If we may split off the first term and take out a factor $-1$, then
$$ S = 1 - (1 - 1 + 1 - \cdots) = 1 - S , \qquad \text{so } S = \frac12 . $$
This calculation does not prove that a sum exists. It says that a rule with these two properties has no other choice.

The [[cesaro-mean|Cesàro means]] $\sigma_n = \frac{s_0 + \dots + s_n}{n + 1}$ do give this number. Among $s_0, \dots, s_n$ there are $\lfloor \frac n2 \rfloor + 1$ ones, so
$$ \sigma_n = \frac{n + 2}{2(n + 1)} \text{ for even } n , \qquad \sigma_n = \frac12 \text{ for odd } n . $$
The [[abel-mean|Abel means]] give it too, because $\sum_{n \ge 0} (-1)^n x^n = \frac{1}{1 + x} \to \frac12$ as $x \to 1-$. @fig:smby-grandi shows both.

::: example ex:smby-alternating (The series 1 - 2 + 3 - 4 + ...)
Here $a_n = (-1)^n (n + 1)$, and the partial sums are $1, -1, 2, -2, 3, -3, \dots$ Two of them that are neighbors add up to 0 if the first index is even. So
$$ \sigma_n = \frac{n/2 + 1}{n + 1} \text{ for even } n , \qquad \sigma_n = 0 \text{ for odd } n . $$
The means have the two limit points $\frac12$ and $0$, and they do not converge. Abel's means are $\sum_{n \ge 0} (-1)^n (n + 1) x^n = \frac{1}{(1 + x)^2}$, by differentiation of the geometric series, and their limit is $\frac14$.

A calculation with rules gives $\frac14$ as well. Let $S$ be the sum. Without its first term the series is $-2 + 3 - 4 + \cdots$, with the sum $S - 1$. We add the two series term by term:
$$ (1 - 2) + (-2 + 3) + (3 - 4) + \cdots = -1 + 1 - 1 + \cdots . $$
So $S + (S - 1) = -\frac12$, and $S = \frac14$.
:::

## What a rule must satisfy

The two calculations used three demands on a rule.

- *Regular.* A convergent series keeps its sum.
- *Linear.* If $\sum a_n$ has the sum $s$ and $\sum b_n$ has the sum $t$, then $\sum (\alpha a_n + \beta b_n)$ has the sum $\alpha s + \beta t$, for all $\alpha, \beta \in \mathbb{C}$.
- *Stable.* The series $a_0 + a_1 + a_2 + \cdots$ has the sum $s$ exactly if $a_1 + a_2 + \cdots$ has the sum $s - a_0$.

These demands fix the sum of many series. But they do not allow every change that looks harmless.

::: pitfall pit:smby-zeros (Zeros in a divergent series count)
Put zeros into $1 - 1 + 1 - 1 + \cdots$, and write
$$ 1 + 0 - 1 + 1 + 0 - 1 + 1 + 0 - 1 + \cdots . $$
For a convergent series this changes nothing. Here it changes the sum. The partial sums are now $1, 1, 0, 1, 1, 0, \dots$, and their means tend to $\frac23$. The demands above give the same number. Let $S$ be the sum. The series without its first term has the sum $S - 1$, and the series without its first two terms has the sum $S - 1$ too. The three series add up term by term to $0 + 0 + 0 + \cdots$, so $S + (S - 1) + (S - 1) = 0$.

So "the sum of $1 - 1 + 1 - 1 + \cdots$" depends on the places of the terms, and not only on the terms that are not 0. A power series says which places we mean, and $1 - x^2 + x^3 - x^5 + \cdots$ is not $1 - x + x^2 - \cdots$.
:::

Three questions lead through the chapter. Which rules are regular? @sec:smby-matrix answers this for all rules that use a matrix. Which rule sums more series than another one? @sec:smby-cesaro-order to @sec:smby-kernel compare the classical rules. Can two regular rules give two different sums to one series? We answer this in @sec:smby-norlund, and the answer has two parts.

Why should we care about such sums at all? A convergent method can produce a divergent series on the way, for example when we put $x = 1$ into a power series, or exchange two limits. Fourier series of continuous functions need not converge, but their means do (@thm:fejr-fejer). In such cases the sum by a regular method is the number that the calculation needs. The converse question, when a summable series converges, is the subject of Chapter 4.

::: check chk:smby-opening
1. Find the sum of $1 - 2 + 4 - 8 + \cdots$ from the demands "linear" and "stable".
2. Show that no regular, linear and stable rule gives a sum to $1 + 1 + 1 + \cdots$.
3. Compute the limit of the Cesàro means of $1 - 1 + 0 + 1 - 1 + 0 + \cdots$, and compare it with $\frac12$ and with $\frac23$.
:::
