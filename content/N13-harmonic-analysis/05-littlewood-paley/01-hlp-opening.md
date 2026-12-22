---
title: Frequencies in octaves
---

Two trigonometric sums with $N$ terms have the same coefficients but different frequencies:
$$ f_N = \sum_{j=1}^N e_{2^j} , \qquad g_N = \sum_{j=1}^N e_j . $$ {#eq:hlp-two-sums}
Both have the norm $\sqrt N$ in $L^2(\mathbb{T})$. How large are they in $L^4(\mathbb{T})$?

Let $f = \sum_j e_{k_j}$ with different integers $k_j$. The function $f^2$ has the coefficient $r(m)$ at $e_m$, where $r(m)$ is the number of pairs $(i, j)$ with $k_i + k_j = m$. So Parseval's formula for $f^2$ gives
$$ \lVert f \rVert_4^4 = \lVert f^2 \rVert_2^2 = \sum_m r(m)^2 , $$ {#eq:hlp-count}
which is the number of the solutions of $k_i + k_j = k_{i'} + k_{j'}$.

::: example ex:hlp-opening (Fourth powers by counting)
For $f_N$ the sum $2^i + 2^j$ determines the set $\{i, j\}$, because a number has only one binary expansion and $2^i + 2^i = 2^{i+1}$ is a single power. So $r(m) = 2$ for the $\frac12 N(N - 1)$ sums with $i \ne j$ and $r(m) = 1$ for the $N$ sums with $i = j$. Hence
$$ \frac{\lVert f_N \rVert_4^4}{\lVert f_N \rVert_2^4} = \frac{4 \cdot \frac12 N(N - 1) + N}{N^2} = 2 - \frac1N . $$ {#eq:hlp-ratio}
For $g_N$ the numbers $r(m)$ for $m = 2, \dots, 2N$ are $1, 2, \dots, N, \dots, 2, 1$. The sum of their squares is $\frac{2N^3 + N}{3}$, and the ratio is $\frac13 \big( 2N + \frac1N \big)$. For $N = 16$ the two ratios are $1.9375$ and $10.6875$.
:::

@fig:hlp-opening shows both functions. All terms of $g_N$ point in the same direction near $x = 0$, and there $|g_N|$ is close to $N$. The function $|f_N|$ has the value $N$ at $0$ too, but its peak is much thinner, and elsewhere it stays near its mean size $\sqrt N$.

::: figure fig:hlp-opening {fig=n13-hlp-opening width=0.95}
The absolute values of the two sums with $16$ terms on $[0, 1]$. Left: the frequencies $2, 4, 8, \dots, 2^{16}$. Each point of the curve is the maximum over a short interval. Right: the frequencies $1, 2, \dots, 16$. The dashed line is the norm $4$ in $L^2$. The fourth powers of the norms in $L^4$ and $L^2$ have the ratio $1.9375$ on the left and $10.6875$ on the right.
:::

The bound $2$ in @eq:hlp-ratio does not depend on $N$. We find a similar number for a sum of random signs. Throw a fair coin $N$ times and let $\varepsilon_j = 1$ or $-1$. The mean of $\big( \sum \varepsilon_j \big)^4$ is the sum of the means of $\varepsilon_i \varepsilon_j \varepsilon_k \varepsilon_l$. This mean is $0$ unless the indices agree in pairs, so at most $3N^2$ terms remain. For the exponentials the reason is the same: the integral of a product is $0$ unless the frequencies cancel, and frequencies in different octaves cancel only in pairs.

So exponentials whose frequencies lie in different octaves behave as if they were independent. This is still true if each octave holds many frequencies, and we use it in this chapter in two steps. First we study random signs, where the independence is exact. Then we divide a function into octaves and compare.

::: check chk:hlp-opening
1. Find $r(m)$ for $f = e_1 + e_2 + e_4$, and compute $\lVert f \rVert_4^4$ from it.
2. Why does the count fail for the frequencies $1, 2, 3$?
3. Show that $\lVert f_N \rVert_\infty = N$. Is there a bound of $\lVert f_N \rVert_\infty$ by $\lVert f_N \rVert_2$?
:::
