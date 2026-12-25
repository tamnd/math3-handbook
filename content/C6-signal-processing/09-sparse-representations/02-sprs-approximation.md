---
title: Jumps in two bases
---

Many signals are smooth except at a few jumps. A row of a picture jumps at the edges of the objects. We compare how fast the error falls in the Haar basis and in the Fourier basis.

A best approximation $f_k$ of $f \in L^2[0,1]$ in an orthonormal basis keeps $k$ coefficients of largest size, as in @sec:sprs-opening. The Haar system is an orthonormal basis of $L^2[0,1]$ (@prop:hilb-haar-complete). Its function $\psi_{j,l}$ has the height $2^{j/2}$ on the left half of the interval $[l 2^{-j}, (l+1) 2^{-j})$ and $-2^{j/2}$ on the right half.

::: proposition prop:sprs-piecewise (Functions with jumps) {lean="none: the best k-term Haar approximation of a function with jumps needs the Haar basis of L^2 of the interval as an orthonormal basis, which Mathlib does not have"}
Let $f : [0,1) \to \mathbb{R}$ have finitely many jumps, and let $f$ be Lipschitz on each interval between them.

1. There is a constant $C$ such that the best approximation of $f$ by $k$ Haar terms has an error of at most $\frac Ck$ for all $k \ge 1$.
2. Extend $f$ with period $1$, and let $s_1, \dots, s_r$ be the heights of the jumps in one period. Then the sum $f_K$ of the Fourier terms with the frequencies $|n| \le K$ satisfies
$$ K \, \lVert f - f_K \rVert^2 \longrightarrow \frac{1}{2\pi^2} \sum_{l=1}^{r} s_l^2 \quad (K \to \infty) . $$ {#eq:sprs-fourier-jump}
:::

So with a jump the Fourier error falls like $K^{-1/2}$ and no faster. The periodic function also jumps at $0$ when the values of $f$ at the two ends differ.

::: proof
Part 1. Let $|f| \le M$, let $L$ be a Lipschitz constant for all pieces, and let $J$ be the number of jumps inside $(0,1)$. If no jump lies in the interval of $\psi_{j,l}$, compare each point $t$ of the left half with $t + 2^{-j-1}$:
$$ |\langle \psi_{j,l}, f \rangle| \le 2^{j/2} \cdot 2^{-j-1} \cdot L \, 2^{-j-1} = \tfrac14 L \, 2^{-3j/2} . $$ {#eq:sprs-smooth-coefficient}
If a jump lies in the interval, we have only $|\langle \psi_{j,l}, f \rangle| \le M 2^{j/2} \cdot 2^{-j} = M 2^{-j/2}$. This happens for at most $J$ intervals on each level $j$.

Now let $n \ge 0$. Keep the constant and all terms of the levels $j < n$. These are $2^n$ terms. For $n \le j < 2n$ keep also the terms whose interval contains a jump, at most $nJ \le 2^n J$ terms. The squares of the other coefficients have at most the sum
$$ \sum_{j \ge n} 2^j \cdot \tfrac{1}{16} L^2 2^{-3j} + \sum_{j \ge 2n} J M^2 2^{-j} = \big( \tfrac{1}{12} L^2 + 2 J M^2 \big) 4^{-n} . $$ {#eq:sprs-haar-tail}
So $(1 + J) 2^n$ terms are enough for an error of at most $C_1 2^{-n}$. For $k \ge 1 + J$ choose $n$ with $(1 + J) 2^n \le k < (1 + J) 2^{n+1}$. Then $2^{-n} < \frac{2(1+J)}{k}$. For $k < 1 + J$ the error is at most $\lVert f \rVert \le M \le M\frac{1+J}{k}$.

Part 2. Let $t_1, \dots, t_r$ be the places of the jumps in one period. Between them $f$ is absolutely continuous (@def:ldiff-absolutely-continuous) with a bounded derivative $f'$. Integrating by parts on each piece, we get for $n \ne 0$
$$ \hat f(n) = \int_0^1 f(t) e^{-2\pi i n t} \, dt = \frac{1}{2\pi i n} \Big( P(n) + \widehat{f'}(n) \Big) , \qquad P(n) = \sum_{l=1}^{r} s_l e^{-2\pi i n t_l} . $$ {#eq:sprs-parts}
Here $s_l$ is the value to the right of $t_l$ minus the value to the left. By Bessel's inequality $\widehat{f'}(n) \to 0$, so $|P(n) + \widehat{f'}(n)|^2 = |P(n)|^2 + o(1)$. The mean of $|P(n)|^2$ over $R$ successive integers $n$ tends to $\sum_l s_l^2$ for $R \to \infty$, because the mixed terms $s_l s_m e^{-2\pi i n (t_l - t_m)}$ are geometric sequences with bounded sums. By partial summation we may replace $|P(n)|^2$ by its mean in the sum
$$ \lVert f - f_K \rVert^2 = \sum_{|n| > K} |\hat f(n)|^2 = \frac{1}{4\pi^2} \sum_{|n| > K} \frac{|P(n)|^2 + o(1)}{n^2} . $$
Since $K \sum_{|n| > K} n^{-2} \to 2$, the product of $K$ and this sum tends to $\frac{1}{2\pi^2} \sum_l s_l^2$.
:::

A jump touches one Haar interval on each level, so it costs one large coefficient per level. The sinusoids are spread over the whole interval, and the jump affects all of them (@fig:sprs-jump).

::: example ex:sprs-step (One step in both bases)
Let $f = 1$ on $[0, \frac13)$ and $f = 0$ on $[\frac13, 1)$. Then $\lVert f \rVert^2 = \frac13$, and the constant term has the coefficient $\frac13$. On each level $j$ exactly one interval contains $\frac13$. The jump divides this interval in the ratio $1 : 2$ or $2 : 1$, because $2^j \cdot \frac13$ has the fractional part $\frac13$ or $\frac23$. In both cases the coefficient has the size $2^{j/2} \cdot \frac13 2^{-j}$ and the square $\frac19 2^{-j}$. So the best $k \ge 1$ terms are the constant and the levels $0, \dots, k-2$, and $\lVert f - f_k \rVert^2 = \sum_{j \ge k - 1} \frac19 2^{-j} = \frac49 \, 2^{-k}$. The function has no slopes, so the error falls much faster than $\frac1k$. For $k = 4, 8, 16$ its square is $0.027778$, $0.0017361$ and $0.0000068$.

In the Fourier basis $|\hat f(n)|^2 = \frac{\sin^2(\pi n/3)}{\pi^2 n^2}$. The squared errors for $|n| \le 4, 8, 16$, that is for $9$, $17$ and $33$ terms, are $0.02275$, $0.01119$ and $0.00615$. With two jumps of height $1$, @eq:sprs-fourier-jump predicts $\frac{1}{\pi^2 K}$, and this is $0.00633$ for $K = 16$. The largest coefficients in place of the lowest frequencies improve the constant, not the order: the best $17$ terms have the squared error $0.00841$ in place of $0.01119$.
:::

::: figure fig:sprs-jump {fig=c6-sprs-jump width=0.95}
The step at $\frac13$ with $8$ Haar terms (left) and with $17$ Fourier terms (right). The Haar sum differs from the step only on an interval of length $\frac1{128}$.
:::

For smooth parts the order $\frac1k$ is the true one. The function $f(t) = t$ has equality in @eq:sprs-smooth-coefficient with $L = 1$, and its best approximation with $k = 2^n$ terms has the error $\frac{1}{\sqrt{12} \, k}$. The Haar basis has no slopes. Wavelets with $p$ vanishing moments, as in Chapter 7, have coefficients of the order $2^{-j(p + 1/2)}$ where $f$ is smooth enough.

In a picture an edge is a curve, and it costs more. On level $j$ it meets about $2^j$ squares of side $2^{-j}$, not one. The same count then gives an error of order $k^{-1/2}$ for $k$ terms of a Haar basis of the square.

::: check chk:sprs-approximation
1. Which Haar coefficients of the step at $\frac12$ are not $0$?
2. A function of period $1$ is Lipschitz and has no jump. What does part 2 of @prop:sprs-piecewise say?
3. In the opening example of the chapter the signal has jumps of height $4.4$ and $5$ inside the interval. Which other jump does the Fourier basis see?
:::
