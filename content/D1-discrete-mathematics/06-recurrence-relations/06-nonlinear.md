---
title: Recurrences that are not linear
---

Many recurrences that come up in counting and in the study of algorithms are not linear with constant coefficients. There is no general method for them. This section shows three ideas that often help: change the sequence so that the rule becomes linear, change the index, and do not trust a guess from the first terms.

## A change of the sequence

::: example ex:rec-squaring (Squaring)
Let $a_0 = 2$ and $a_{n+1} = a_n^2$. The terms are $2, 4, 16, 256, 65536, \dots$, and they grow much faster than any power $r^n$. Put $b_n = \log_2 a_n$. Then $b_{n+1} = 2 b_n$ and $b_0 = 1$, so $b_n = 2^n$ and $a_n = 2^{2^n}$.
:::

::: example ex:rec-reciprocal (A reciprocal)
Let $a_0 = 1$ and $a_{n+1} = \frac{a_n}{1 + a_n}$. The terms are $1, \frac12, \frac13, \frac14, \dots$, which suggests a formula. The substitution $b_n = 1/a_n$ proves it: $b_{n+1} = \frac{1 + a_n}{a_n} = b_n + 1$, so $b_n = n + 1$ and $a_n = \frac{1}{n+1}$. The terms are never zero, since each $a_n$ is positive by induction, so $b_n$ is defined.
:::

In both examples a function of the terms obeys a linear rule. Finding such a function is a matter of experience. @exr:rec-squaring-lucas gives a third example, where the right change uses the golden ratio.

## A change of the index

Some algorithms solve a problem of size $n$ by solving two problems of size $n/2$ and combining the answers. Sorting by merging is an example: sort each half of a list, and merge the two sorted halves in at most $n$ steps. If $M(n)$ is the number of steps for a list of $n$ items, then
$$ M(n) = 2 M(n/2) + n , \qquad M(1) = 0 , $$
for $n$ a power of 2. This is not a recurrence in the sense of this chapter, since $M(n)$ depends on $M(n/2)$ and not on $M(n - 1)$.

::: example ex:rec-merge (Divide and conquer)
Put $n = 2^j$ and $m_j = M(2^j)$. Then $m_j = 2 m_{j-1} + 2^j$ and $m_0 = 0$, a linear rule in $j$. The extra term $2^j$ has $s = 2$, a root of $x - 2$ with multiplicity 1, so @prop:rec-particular says to try $c j 2^j$. The rule asks for $c j 2^j = 2c(j - 1) 2^{j-1} + 2^j$, so $c = 1$. Then $m_j = (b + j) 2^j$, and $m_0 = 0$ gives $b = 0$. So
$$ M(n) = n \log_2 n \qquad \text{for } n = 1, 2, 4, 8, \dots $$
:::

The general rule $T(n) = a T(n/b) + f(n)$ of such algorithms, and its solution for all $n$ and not only for powers of $b$, are the subject of Chapter 16.

## Rules with many terms

The rules so far reach back a fixed number of steps. Some rules use all earlier terms. The Catalan numbers of Chapter 7 obey
$$ C_0 = 1 , \qquad C_{n+1} = C_0 C_n + C_1 C_{n-1} + \dots + C_n C_0 , $$
a sum of products. The first terms are $1, 1, 2, 5, 14, 42$. No change of the sequence makes this rule linear, but a generating function solves it, and Chapter 7 finds $C_n = \frac{1}{n+1} \binom{2n}{n}$. Recurrences with coefficients that depend on $n$, such as $D_n = (n - 1)(D_{n-1} + D_{n-2})$ for the derangements of Chapter 5, also need other tools, and Chapter 7 treats this one with an exponential generating function.

## Guesses

To solve a recurrence by a guess, we compute the first terms, guess a formula, and prove it by induction. The proof step is not optional, as the next example shows.

::: pitfall pit:rec-guess
Put $n$ points on a circle, join each two of them by a chord, and choose the points so that no three chords pass through one point inside. Into how many regions do the chords cut the disc? For $n = 1, 2, 3, 4, 5$ the counts are $1, 2, 4, 8, 16$, and the guess $2^{n-1}$ is tempting. But for $n = 6$ there are 31 regions. The true count is $1 + \binom{n}{2} + \binom{n}{4}$, which agrees with $2^{n-1}$ for $n \le 5$ only. A few terms never prove a formula. A recurrence, or a count that explains each term, does.
:::

::: check chk:rec-nonlinear
1. Solve $a_{n+1} = a_n^3$ with $a_0 = 2$.
2. Use the substitution $b_n = 1/a_n$ to solve $a_{n+1} = \frac{a_n}{1 + 2a_n}$ with $a_0 = 1$.
3. Solve $M(n) = 2M(n/2) + 1$ with $M(1) = 0$, for $n$ a power of 2.
:::
