---
title: Counting zeros off the line
---

For $\frac12 \le \sigma \le 1$ and $T > 0$ let $N(\sigma, T)$ be the number of zeros with $\beta_\rho \ge \sigma$ and $0 < \gamma_\rho \le T$, counted with their orders. We have $N(\frac12, T) \ge \frac12 N(T)$ by the symmetry, and $N(1, T) = 0$. The Riemann hypothesis says that $N(\sigma, T) = 0$ for all $\sigma > \frac12$. What can we prove? A bound for $N(\sigma, T)$ that is much smaller than $T$ is a [[zero-density-estimate|**zero density estimate**]].

## Littlewood's lemma

The argument principle counts all zeros of a rectangle in the same way. In the next formula a zero counts with its distance from the left side.

Let $f$ be holomorphic on an open set that contains the rectangle $a \le \sigma \le b$, $T_1 \le t \le T_2$, and let $f$ have no zeros on the side $\sigma = b$ and on the two horizontal sides. Choose $\log f$ continuously on the side $\sigma = b$. For each height $t$ without a zero, continue it along the horizontal segment from $b + it$ to the left. This defines $\log f = \log |f| + i \arg f$ on the rectangle, except on the cuts to the left of the zeros (@fig:anrh-littlewood).

::: figure fig:anrh-littlewood {fig=t3-anrh-littlewood width=0.8}
The rectangle of Littlewood's lemma with three zeros. The logarithm starts on the right side and is continued to the left. At each zero there is a cut (dashed) to the left side, and its length $\beta - a$ is what the lemma counts.
:::

::: lemma lem:anrh-littlewood (Littlewood's lemma)
Let $\nu(\sigma)$ be the number of zeros of $f$ in the rectangle with a real part larger than $\sigma$, counted with their orders. Then
$$ \begin{aligned} 2\pi \int_a^b \nu(\sigma) \, d\sigma = & \int_{T_1}^{T_2} \log |f(a + it)| \, dt - \int_{T_1}^{T_2} \log |f(b + it)| \, dt \\ & + \int_a^b \arg f(\sigma + iT_2) \, d\sigma - \int_a^b \arg f(\sigma + iT_1) \, d\sigma , \end{aligned} $$ {#eq:anrh-littlewood}
$$ \int_{T_1}^{T_2} \arg f(a + it) \, dt - \int_{T_1}^{T_2} \arg f(b + it) \, dt = \int_a^b \log |f(\sigma + iT_2)| \, d\sigma - \int_a^b \log |f(\sigma + iT_1)| \, d\sigma . $$ {#eq:anrh-littlewood-real}
Zeros on the left side are allowed.
:::

::: proof
The left side of @eq:anrh-littlewood is $2\pi \sum (\beta - a)$ over the zeros $\beta + i\gamma$. We show that
$$ \int_a^b \log f(\sigma + iT_2) \, d\sigma - \int_a^b \log f(\sigma + iT_1) \, d\sigma = i \int_{T_1}^{T_2} \big( \log f(b + it) - \log f(a + it) \big) \, dt + 2\pi i \sum (\beta - a) . $$ {#eq:anrh-littlewood-complex}
The two parts of the lemma are its imaginary part and its real part.

Write $f(s) = g(s) \prod (s - \rho)$ over the zeros in the rectangle, where $g$ has no zero in it. The logarithm of a product, continued from the right, is the sum of the logarithms up to a constant multiple of $2\pi i$, and a constant cancels on both sides. So it is enough to prove the formula for $g$ and for one factor $s - \rho$. For $g$ the logarithm is holomorphic, and the formula is Cauchy's theorem for the rectangle.

For $s - \rho$ with $\rho = \beta + i\gamma$ the continuation from the right gives the principal logarithm, with a cut on $\sigma \le \beta$, $t = \gamma$. We apply Cauchy's theorem to the rectangle below the height $\gamma$ and to the one above it. The logarithm has an integrable singularity at $\rho$, so the theorem holds by a limit. In the sum of the two formulas the segment at the height $\gamma$ remains. There the logarithm above the cut minus the one below is $2\pi i$ for $a \le \sigma < \beta$ and $0$ for $\sigma > \beta$. This gives $2\pi i (\beta - a)$.
:::

## Carlson's theorem

The first idea is to apply the lemma to $\zeta$. The mean of $\log|\zeta(\sigma + it)|$ on $[T, 2T]$ is bounded for $\sigma > \frac12$, and this gives $O_\sigma(T)$ zeros (@exr:anrh-few-zeros). To save a power of $T$ we use a function that is close to 1 more often. Multiply $\zeta$ by a partial sum of $\frac1\zeta$:
$$ P(s) = \sum_{n \le X} \frac{\mu(n)}{n^s} , \qquad f(s) = \zeta(s) P(s) - 1 . $$ {#eq:anrh-mollifier}
Where $\zeta$ has a zero, $f = -1$. We show that $f$ is small in the mean.

::: theorem thm:anrh-density (Carlson)
There is an absolute constant $C$ such that for $\frac12 \le \sigma \le 1$ and $T \ge 2$
$$ N(\sigma, T) \le C \, T^{4\sigma(1 - \sigma)} (\log T)^6 . $$ {#eq:anrh-density}
:::

::: proof
Let $e(\sigma) = 4\sigma(1 - \sigma) = 1 - (2\sigma - 1)^2 \ge 0$. All constants are absolute.

*Step 1: blocks.* It is enough to find $O(T^{e(\sigma)} \log^5 T)$ zeros with $T < \gamma_\rho \le 2T$, for $T \ge T_0$. Then we add the blocks for $\frac T2, \frac T4, \dots$, and there are $O(\log T)$ of them. If $\sigma < \frac12 + \frac{2}{\log T}$, then $T^{e(\sigma)} \ge T e^{-16/\log T}$, and the bound $O(T \log T)$ for all zeros is enough. So let $\sigma \ge \frac12 + \frac{2}{\log T}$, and put
$$ \sigma_0 = \sigma - \frac{1}{\log T} , \qquad X = T^{2\sigma_0 - 1} . $$
Then $e^2 \le X \le T$, and $T^{e(\sigma_0)} \le e^4 \, T^{e(\sigma)}$ because $|e'| \le 4$.

*Step 2: the lemma.* Let $h = 1 - f^2 = \zeta P \, (2 - \zeta P)$. Each zero of $\zeta$ is a zero of $h$ with at least the same order. Take @eq:anrh-littlewood for $h$ with $a = \sigma_0$ and $b = 3$, and with heights $T_1 \in [T - 1, T]$ and $T_2 \in [2T, 2T + 1]$ at which $h$ has no zero. A zero with $\beta_\rho \ge \sigma$ contributes at least $\frac{2\pi}{\log T}$ to the left side. So the block has at most $\frac{\log T}{2\pi}$ times the right side many zeros.

*Step 3: the left side of the rectangle.* We have $\log|h| \le \log(1 + |f|^2) \le |f|^2$. By @lem:anzf-approximation with $x = 2T$
$$ \zeta(s) = \sum_{n \le 2T} \frac{1}{n^s} + O(T^{-\sigma_0}) \qquad (\sigma = \sigma_0 , \ T_1 \le t \le T_2) . $$
Multiply by $P(s)$. The product of the two sums is $\sum c_n n^{-s}$ over $n \le 2TX$ with $c_n = \sum \mu(d)$ over the divisors $d \le X$ of $n$ with $\frac nd \le 2T$. So $c_1 = 1$, $c_n = 0$ for $1 < n \le X$, and $|c_n| \le \tau(n)$. Hence $f = \sum_{X < n \le 2TX} c_n n^{-s} + O(T^{-\sigma_0} |P|)$. Now @thm:anls-mean-value gives
$$ \int_{T_1}^{T_2} |f(\sigma_0 + it)|^2 \, dt = O\Big( \sum_{X < n \le 2TX} \frac{\tau(n)^2}{n^{2\sigma_0}} (T + n) + T^{-2\sigma_0} \sum_{n \le X} \frac{T + n}{n^{2\sigma_0}} \Big) . $$
Here $2\sigma_0 > 1$, and $\sum_{n \le y} \frac{\tau(n)^2}{n} \le \big( \sum_{n \le y} \frac1n \big)^4$, because $\tau(n)^2$ is at most the number $d_4(n)$ of ways to write $n$ as an ordered product of four factors. So the first sum is
$$ O\big( ( T X^{1 - 2\sigma_0} + (TX)^{2 - 2\sigma_0} ) \log^4 T \big) = O\big( T^{e(\sigma_0)} \log^4 T \big) . $$ {#eq:anrh-density-balance}
The choice of $X$ makes both terms equal to $T^{e(\sigma_0)}$. The second sum contributes $O(\log T)$.

*Step 4: the right side.* On $\sigma = 3$ the function $f$ is the sum of $c'_n n^{-s}$ over $n > X$ with $|c'_n| \le \tau(n)$. So $|f(3 + it)|^2 \le (\zeta(3)^2 - 1)^2 < 0.21$ and $f(3 + it) = O(X^{-2} \log X)$. Therefore $-\log |h(3 + it)| \le 2 |f(3 + it)|^2$, and this side contributes $O(T X^{-4} \log^2 X) = O(T X^{1 - 2\sigma_0} \log^2 T)$. This is again $O(T^{e(\sigma_0)} \log^2 T)$.

*Step 5: the horizontal sides.* On $\sigma = 3$ the real part of $h$ is positive, and we start with $|\arg h| < \frac\pi2$ there. We bound $\arg h(\sigma + iT_j)$ as in @prop:anxf-s-bound. It is $O(m + 1)$, where $m$ is the number of zeros of $\operatorname{Re} h(\sigma + iT_j)$ on $[\frac12, 3]$. Let $g(z) = \frac12 \big( h(z + iT_j) + \overline{h(\bar z + iT_j)} \big)$. On $|z - 3| \le \frac{11}{4}$ it is $O(T^A)$ with an absolute $A$, and $g(3) > 0.7$. The zeros in question have a distance of at most $\frac52$ from $3$. So Jensen's formula gives $m = O(\log T)$, and the horizontal sides contribute $O(\log T)$.

*Step 6: the sum.* The right side of the lemma is $O(T^{e(\sigma)} \log^4 T)$. With Step 2 the block has $O(T^{e(\sigma)} \log^5 T)$ zeros.
:::

For $\sigma = \frac34$ there are at most about $T^{3/4}$ zeros to the right, among about $T \log T$ zeros in total. So almost all zeros are close to the critical line.

## Better exponents

We write a density estimate as $N(\sigma, T) = O_\varepsilon(T^{A(\sigma)(1 - \sigma) + \varepsilon})$. Carlson has $A = 4\sigma$, which tends to 4 at $\sigma = 1$. The following bounds are stated without proof.

| Year | $A(\sigma)$ | $\sigma = 0.6$ | $0.7$ | $0.8$ | $0.9$ | Source |
| --- | --- | --- | --- | --- | --- | --- |
| 1921 | $4\sigma$ | 0.960 | 0.840 | 0.640 | 0.360 | Carlson [@carlson1921] |
| 1940 | $\frac{3}{2 - \sigma}$ | 0.857 | 0.692 | 0.500 | 0.273 | Ingham [@ingham1940] |
| 1972 | $\frac{3}{3\sigma - 1}$ | 1.500 | 0.818 | 0.429 | 0.176 | Huxley [@huxley1972] |
| 2026 | $\frac{15}{3 + 5\sigma}$ | 1.000 | 0.692 | 0.429 | 0.200 | Guth and Maynard [@guthmaynard2026] |
|  | $2$ | 0.800 | 0.600 | 0.400 | 0.200 | not proved for all $\sigma$ |

The four columns in the middle show the exponent $A(\sigma)(1 - \sigma)$. Ingham's bound is the best one for $\sigma \le \frac{7}{10}$, the new bound for $\frac{7}{10} \le \sigma \le \frac45$, and Huxley's bound from there on. @fig:anrh-density shows the same data.

::: figure fig:anrh-density {fig=t3-anrh-density width=0.95}
The exponent of $T$ in the bounds for $N(\sigma, T)$. From top to bottom at $\sigma = \frac34$: Carlson (short dashes), Ingham and Huxley (long dashes, they meet at $\sigma = \frac34$), Guth and Maynard (solid), and the density hypothesis (dotted).
:::

For primes the largest value of $A(\sigma)$ matters. With Ingham and Huxley it is $\frac{12}{5}$, at $\sigma = \frac34$. With the bound of Guth and Maynard it is $\frac{30}{13}$, at $\sigma = \frac{7}{10}$.

::: definition def:anrh-density-hypothesis (Density hypothesis)
The [[density-hypothesis|**density hypothesis**]] says: for every $\varepsilon > 0$, for $\frac12 \le \sigma \le 1$ and $T \ge 2$,
$$ N(\sigma, T) = O_\varepsilon\big( T^{2(1 - \sigma) + \varepsilon} \big) . $$ {#eq:anrh-density-hypothesis}
:::

The Riemann hypothesis implies it, since then $N(\sigma, T) = 0$ for $\sigma > \frac12$. For $\sigma \ge \frac56$ it is known: there Huxley's $A(\sigma)$ is at most 2. For many questions about primes the density hypothesis is as good as the Riemann hypothesis, as the next section shows.

::: check chk:anrh-density
1. For $f(s) = s - \rho$ with $\rho = 0.8 + 5i$, $a = \frac12$ and $b = 2$, find the left side of @eq:anrh-littlewood on the heights from 0 to 10.
2. In Step 3 of the proof, what happens to the bound for $X = 1$?
3. Find the $\sigma$ with $\frac{3}{2 - \sigma} = \frac{15}{3 + 5\sigma}$.
:::
