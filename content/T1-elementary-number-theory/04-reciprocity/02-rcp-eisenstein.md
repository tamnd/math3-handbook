---
title: "Eisenstein's lemma"
---

Gauss's lemma computes $\left(\frac{a}{p}\right)$ as $(-1)^{\mu}$, where $\mu$ counts the remainders above $p/2$. For odd $a$, Eisenstein replaced the count $\mu$ by a sum of integer parts, which is easier to see in a picture.

::: theorem thm:rcp-eisenstein (Eisenstein's lemma)
Let $p$ be an odd prime, $a$ an odd integer with $p \nmid a$, and $h = (p - 1)/2$. Then
$$
\left(\frac{a}{p}\right) = (-1)^{T}, \qquad T = \sum_{k=1}^{h} \left\lfloor \frac{ka}{p} \right\rfloor.
$$
:::

::: lean thm:rcp-eisenstein
:::

This formula is **Eisenstein's lemma**. Here $\lfloor x \rfloor$ is the floor of $x$, the largest integer $\leq x$.

::: proof
Divide: $ka = p \lfloor ka/p \rfloor + r_k$ with $0 < r_k < p$. As in the proof of @thm:qres-gauss-lemma, let $s_k = r_k$ when $r_k < p/2$ and $s_k = p - r_k$ when $r_k > p/2$; the second case happens $\mu$ times. The $s_k$ are the numbers $1, \dots, h$ in some order, so $\sum_k s_k = \sum_k k$. Let $R$ be the sum of the $r_k$ above $p/2$. Then
$$
\sum_{k=1}^{h} k = \sum_{k=1}^{h} s_k = \sum_{k=1}^{h} r_k - 2R + \mu p.
$$
Summing the divisions gives $a \sum k = pT + \sum r_k$. Subtract the two equations:
$$
(a - 1) \sum_{k=1}^{h} k = pT - \mu p + 2R.
$$
The left side is even, since $a$ is odd. Modulo 2, then, $0 \equiv T - \mu$, as $p$ is odd. So $(-1)^{\mu} = (-1)^{T}$, and Gauss's lemma gives the claim.
:::

The sum $T$ has a picture. The number $\lfloor ka/p \rfloor$ counts the integers $y$ with $1 \leq y \leq ka/p$, that is, the lattice points $(k, y)$ with $y \geq 1$ on or below the line $y = ax/p$ above $x = k$. So $T$ is the number of lattice points with $1 \leq x \leq h$ and $y \geq 1$ below this line. @fig:rcp-eisenstein shows them for $p = 11$ and $a = 7$.

::: figure fig:rcp-eisenstein {fig=t1-rcp-eisenstein width=0.6}
Eisenstein's lemma for $p = 11$ and $a = 7$. Above $x = k$, the column of points under the line $y = 7x/11$ has $\lfloor 7k/11 \rfloor$ points: 0, 1, 1, 2 and 3 for $k = 1, \dots, 5$. So $T = 7$, and $\left(\frac{7}{11}\right) = -1$.
:::

::: example ex:rcp-eisenstein-13
For $p = 13$ and $a = 5$, the integer parts $\lfloor 5k/13 \rfloor$ for $k = 1, \dots, 6$ are $0, 0, 1, 1, 1, 2$. So $T = 5$ and $\left(\frac{5}{13}\right) = -1$. This agrees with @fig:qres-gauss-lemma, where $\mu = 3$: the parities of $T$ and $\mu$ agree, although the numbers differ.
:::

The lemma needs $a$ odd. For $a = 2$ all the integer parts $\lfloor 2k/p \rfloor$ are 0, since $2k < p$, but 2 is not a residue modulo every prime. The value of $\left(\frac{2}{p}\right)$ came from Gauss's lemma in Chapter 3.

::: check chk:rcp-eisenstein
1. Compute $\left(\frac{3}{11}\right)$ with Eisenstein's lemma.
2. Compute $\left(\frac{11}{7}\right)$ with Eisenstein's lemma, and compare with @fig:rcp-opening.
:::
