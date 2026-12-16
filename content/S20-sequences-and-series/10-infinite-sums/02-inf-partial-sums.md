---
title: "Partial sums and the sum of a series"
---

This section gives a meaning to an endless sum. The idea comes from @sec:inf-zeno: add the first $n$ terms, and ask where these sums go when $n$ grows.

## Series and partial sums

::: definition def:inf-series (Infinite series and partial sums)
Let $a_1, a_2, a_3, \dots$ be a sequence. The expression $a_1 + a_2 + a_3 + \dots$, also written $\sum_{k=1}^{\infty} a_k$, is an **infinite series**. Its $n$-th **partial sum** is the sum of its first $n$ terms:
$$ S_n = a_1 + a_2 + \dots + a_n = \sum_{k=1}^{n} a_k. $$
:::

The symbol $\infty$ on top of the sigma says that the terms go on without end. It is not a number, and we never put it in place of $k$. The partial sums $S_1, S_2, S_3, \dots$ form a new sequence. Each partial sum is a finite sum, so the tools of Chapters 3, 5 and 6 apply to it. We also have
$$ S_n = S_{n-1} + a_n \quad \text{for } n \ge 2, $$
since the $n$-th partial sum adds one more term to the partial sum before it.

## The sum of a series

::: definition def:inf-sum (The sum of a series)
A number $S$ is the **sum of the series** $a_1 + a_2 + a_3 + \dots$ if its partial sums settle near $S$: for every tolerance $\varepsilon > 0$ there is a whole number $N$ such that
$$ |S_n - S| < \varepsilon \quad \text{for every } n \ge N. $$
Then we say that the series has a sum, and we write $a_1 + a_2 + a_3 + \dots = S$ or $\sum_{k=1}^{\infty} a_k = S$.
:::

The number $|S_n - S|$ is the distance between $S_n$ and $S$ on the number line. So $|S_n - S| < \varepsilon$ says that $S_n$ lies in the band from $S - \varepsilon$ to $S + \varepsilon$. You can read the definition as a game. Your friend names a tolerance $\varepsilon$, as small as she likes. You must find a place $N$ from which all the partial sums stay in the band. If you can win for every tolerance, then $S$ is the sum. A smaller tolerance usually needs a larger $N$.

Chapter 1 described sequences that settle near a number in words. The definition above says the same thing in symbols, for the sequence of the partial sums.

::: theorem thm:inf-halves (Zeno's series)
$$ \frac12 + \frac14 + \frac18 + \dots = 1. $$
:::

::: proof
By @prop:dmn-halves, $S_n = 1 - \frac1{2^n}$, so $|S_n - 1| = \frac1{2^n}$. Let $\varepsilon > 0$ be a tolerance, and choose a whole number $N > \frac1\varepsilon$. By induction, $2^n \ge n + 1$ for every $n \ge 1$, since $2^{n+1} = 2 \cdot 2^n \ge 2n + 2 \ge n + 2$. So for every $n \ge N$,
$$ |S_n - 1| = \frac1{2^n} \le \frac1{2^N} < \frac1N < \varepsilon. $$
:::

@fig:inf-band shows one round of the game, with the tolerance $\varepsilon = 0.05$.

::: figure fig:inf-band {fig=s20-inf-band width=0.65}
The partial sums $S_n = 1 - \frac1{2^n}$ of Zeno's series for $n = 1, \dots, 12$. The shaded band holds the numbers from $0.95$ to $1.05$, the band of the tolerance $\varepsilon = 0.05$. From $n = 5$ on, every partial sum lies in the band.
:::

The proof gives an $N$ that works, but often a smaller $N$ also works. For $\varepsilon = 0.05$ we need $\frac1{2^n} < 0.05$, so $2^n > 20$, and $N = 5$ is the smallest choice (@fig:inf-band). For $\varepsilon = 0.001$ we need $2^n > 1000$, so $N = 10$.

::: example ex:inf-unit (Unit fractions that telescope)
Chapter 6 found in @ex:sig-unit-fractions that
$$ \frac1{1 \cdot 2} + \frac1{2 \cdot 3} + \dots + \frac1{n(n + 1)} = 1 - \frac1{n + 1}. $$
So the partial sums of $\sum_{k=1}^{\infty} \frac{1}{k(k + 1)}$ are $S_n = 1 - \frac1{n + 1}$, and $|S_n - 1| = \frac1{n + 1}$. For a tolerance $\varepsilon$, choose a whole number $N > \frac1\varepsilon$. For $n \ge N$, $\frac1{n + 1} < \frac1N < \varepsilon$. So the series has the sum 1. For $\varepsilon = 0.01$ we need $n + 1 > 100$, so the partial sums stay in the band from $n = 100$ on. This series reaches the band much later than Zeno's series.
:::

::: example ex:inf-thirds (A repeating decimal)
The decimal $0.333\dots$ is the series $0.3 + 0.03 + 0.003 + \dots$. Its partial sums form a geometric series with $a = 0.3$ and $r = 0.1$, so by @thm:gsm-sum
$$ S_n = 0.3 \cdot \frac{1 - 0.1^n}{1 - 0.1} = \frac13\left(1 - \frac1{10^n}\right). $$
So $\left|S_n - \frac13\right| = \frac1{3 \cdot 10^n} < \frac1{10^n}$, and this is less than $\varepsilon$ when $10^n > \frac1\varepsilon$. The sum is $\frac13$.
:::

## Rules for sums

Can a series have two sums? The answer is no, and the proof uses two bands that do not meet.

::: proposition prop:inf-unique (One sum at most)
A series has at most one sum.
:::

::: proof
Suppose that the numbers $S$ and $T$ are both sums of the series, with $S < T$. Let $\varepsilon = \frac{T - S}{2}$ and let $m = \frac{S + T}{2}$, the midpoint of $S$ and $T$. There is an $N_1$ such that $|S_n - S| < \varepsilon$ for $n \ge N_1$, and there is an $N_2$ such that $|S_n - T| < \varepsilon$ for $n \ge N_2$. Let $n$ be larger than $N_1$ and $N_2$. Then $S_n < S + \varepsilon = m$ and $S_n > T - \varepsilon = m$. No number is both less than $m$ and larger than $m$, so this is impossible.
:::

The sums of series obey the rules of Chapter 6 for finite sums.

::: proposition prop:inf-rules (Sums and factors)
Let $\sum_{k=1}^{\infty} a_k = A$ and $\sum_{k=1}^{\infty} b_k = B$, and let $c$ be a number. Then
$$ \sum_{k=1}^{\infty} (a_k + b_k) = A + B \quad \text{and} \quad \sum_{k=1}^{\infty} c\,a_k = cA. $$
:::

::: proof
Let $S_n$ and $T_n$ be the partial sums of the two series. By @prop:sig-add, the partial sums of $\sum (a_k + b_k)$ are $S_n + T_n$. Let $\varepsilon > 0$. Choose $N$ so large that $|S_n - A| < \frac\varepsilon2$ and $|T_n - B| < \frac\varepsilon2$ for every $n \ge N$. The distance from $S_n + T_n$ to $A + B$ is at most the sum of the two distances, so for $n \ge N$
$$ |(S_n + T_n) - (A + B)| \le |S_n - A| + |T_n - B| < \frac\varepsilon2 + \frac\varepsilon2 = \varepsilon. $$
By @prop:sig-factor, the partial sums of $\sum c\,a_k$ are $c S_n$. If $c = 0$, they are all 0. If $c \ne 0$, choose $N$ so that $|S_n - A| < \frac{\varepsilon}{|c|}$ for $n \ge N$. Then $|cS_n - cA| = |c| \cdot |S_n - A| < \varepsilon$.
:::

For example, $\frac32 + \frac34 + \frac38 + \dots = 3 \cdot 1 = 3$, and
$$ \sum_{k=1}^{\infty} \left(\frac1{2^k} + \frac1{k(k + 1)}\right) = 1 + 1 = 2. $$

::: pitfall pit:inf-reach (The sum is not a partial sum)
Tom says: "$0.999\dots$ is a little less than 1. The numbers $0.9$, $0.99$, $0.999$ and all the others are less than 1." Each partial sum is less than 1, but the sum is not one of the partial sums. The sum is the number that the partial sums settle near. By @thm:gsm-sum, the partial sums of $0.9 + 0.09 + 0.009 + \dots$ are $1 - \frac1{10^n}$, and they settle near 1. So $0.999\dots = 1$. You can also multiply $0.333\dots = \frac13$ by 3 with @prop:inf-rules.
:::

::: check chk:inf-partial-sums
1. Write the first four partial sums of $\sum_{k=1}^{\infty} \frac{1}{k(k + 1)}$ as fractions.
2. For the series $\sum_{k=1}^{\infty} \frac{1}{k(k + 1)}$ and the tolerance $\varepsilon = 0.001$, find the smallest $N$ that works in @def:inf-sum.
3. Use @prop:inf-rules to find the sum of $\frac52 + \frac54 + \frac58 + \dots$
4. Write $0.777\dots$ as a series. Find a formula for its partial sums with @thm:gsm-sum, and find its sum.
:::
