---
title: How soon a set meets itself
---

Kac's theorem is about the average point of $A$. When are the first points back? We look at the numbers $n$ with $\mu(A \cap T^{-n}A) > 0$: at such a time a part of $A$ of positive measure is in $A$ again. Let $(X, \mathcal{B}, \mu, T)$ be a system and $\mu(A) > 0$.

::: proposition prop:prc-soon (A return soon)
There is an $n$ with $1 \le n \le \frac{1}{\mu(A)}$ and $\mu(A \cap T^{-n}A) > 0$.
:::

::: proof
Let $N = \lfloor 1/\mu(A) \rfloor$. The $N + 1$ sets $A, T^{-1}A, \dots, T^{-N}A$ have the total measure $(N + 1)\mu(A) > 1$. So two of them, say $T^{-i}A$ and $T^{-j}A$ with $i < j$, meet in a set of positive measure. This set is $T^{-i}(A \cap T^{-(j-i)}A)$, so it has the measure of $A \cap T^{-(j-i)}A$, and $1 \le j - i \le N$.
:::

No better bound depends on $\mu(A)$ only (@exr:prc-soon-sharp). For $A = [0, 0.1)$ the bound is $10$, and the golden rotation has its first return at the time $5$.

The set $R_A = \{ n \ge 1 : \mu(A \cap T^{-n}A) > 0 \}$ is infinite by @thm:prc-poincare. Its gaps are also bounded.

::: definition def:prc-syndetic (Syndetic set)
A **syndetic set** is a set $S$ of positive integers for which there is an $L$ such that each block of $L$ consecutive positive integers contains an element of $S$.
:::

The multiples of $7$ are a syndetic set with $L = 7$. The squares are not one, because their gaps grow.

::: theorem thm:prc-difference (The return times of a set are syndetic)
Let $(X, \mathcal{B}, \mu, T)$ be a system and $\mu(A) > 0$. Then the set $R_A$ of the $n \ge 1$ with $\mu(A \cap T^{-n}A) > 0$ is syndetic.
:::

::: proof
Look at the families $0 = n_1 < n_2 < \dots < n_k$ for which the sets $T^{-n_i}A$ meet pairwise only in null sets. Then $k \mu(A) \le 1$, so we can take a family with the largest $k$. Let $m \ge 1$ and $n = m + n_k$. Since $n > n_k$, the family with $n$ added is not allowed any more. So $T^{-n}A$ meets some $T^{-n_i}A$ in positive measure, and as above $n - n_i \in R_A$. This number lies between $m$ and $m + n_k$. Hence $L = n_k + 1$ works for each block.
:::

For the golden rotation and $A = [0, 0.1)$ the set $R_A$ consists of the $n$ for which $n\alpha$ is within $0.1$ of an integer: $5, 8, 13, 21, 26, 29, 34, 42, 47, 50, 55, \dots$ The gaps here are $3$, $5$ and $8$. The number $L$ depends on $T$, and not only on $\mu(A)$: for the rotation by a small angle $\delta$, the interval is away from itself for about $\frac{0.8}{\delta}$ steps.
Khinchin's theorem in Chapter 3 says that $\mu(A \cap T^{-n}A) > \mu(A)^2 - \varepsilon$ for a syndetic set of times. Chapter 11 studies more sets at once, $A \cap T^{-n}A \cap \dots \cap T^{-kn}A$. The next section does this without a measure.

::: check chk:prc-return-bounds
1. Is the set of the integers $n \ge 1$ with an even number of decimal digits syndetic?
2. Find $R_A$ for the doubling map and $A = [0, \frac12)$, and for $A = [0, \frac14) \cup [\frac12, \frac34)$ and the rotation by $\frac14$.
:::
