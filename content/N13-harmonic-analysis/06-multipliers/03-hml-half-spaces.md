---
title: "Half-lines and polygons"
---

The Hilbert transform has the symbol $-i \operatorname{sgn} \xi$. So $\frac12 (I + iH)$ has the symbol $\frac12 (1 + \operatorname{sgn} \xi)$, which is $1$ for $\xi > 0$ and $0$ for $\xi < 0$ (@ex:hht-half-line). The rules move this cut to any place in any direction, and products of cuts give polygons.

::: proposition prop:hml-polygon (Half-spaces, intervals, polygons) {lean="none: new; Mathlib has no bound for the Hilbert transform on Lp"}
Let $1 < p < \infty$, and let $N_p$ be the norm of $H$ on $L^p(\mathbb{R})$.

1. The indicator function of a half-space $\{\xi : a \cdot \xi > r\}$ with $a \in \mathbb{R}^n$, $a \ne 0$ and $r \in \mathbb{R}$ has a norm at most $\frac12 (1 + N_p)$ in $\mathcal{M}_p(\mathbb{R}^n)$.
2. The indicator function of a bounded interval has a norm at most $N_p$ in $\mathcal{M}_p(\mathbb{R})$. For a box with sides parallel to the axes in $\mathbb{R}^n$ the norm is at most $N_p^n$.
3. The indicator function of a set that is the common part of $k$ half-spaces has a norm at most $\big( \frac12 (1 + N_p) \big)^k$.

The boundary of the sets can belong to them or not.
:::

::: proof
The boundaries have measure $0$, which proves the last claim.

*Part 1.* There is an invertible matrix $L$ such that the first coordinate of $L\xi$ is $a \cdot \xi$. So the symbol is $m(L\xi - (r, 0, \dots, 0))$ with $m(\eta) = 1_{(0, \infty)}(\eta_1)$. By rule 4 of @prop:hml-rules its norm is at most that of $1_{(0, \infty)}$ on the line. The operator $\frac12 (I + iH)$ has a norm at most $\frac12 (1 + N_p)$.

*Part 2.* For $c \in \mathbb{R}$ the operator $M_c H M_{-c}$ has the symbol $-i \operatorname{sgn}(\xi - c)$ and the norm $N_p$. For an interval with the end points $c < d$ we have almost everywhere
$$ 1_{(c, d)}(\xi) = \tfrac12 \big( \operatorname{sgn}(\xi - c) - \operatorname{sgn}(\xi - d) \big) , \qquad T_{1_{(c, d)}} = \tfrac i2 \big( M_c H M_{-c} - M_d H M_{-d} \big) . $$ {#eq:hml-interval}
The triangle inequality gives $\frac12 (N_p + N_p) = N_p$. The indicator function of a box is a product of $n$ functions of one coordinate, so rules 1 and 4 give $N_p^n$.

*Part 3.* The indicator function is the product of $k$ indicator functions as in part 1. Use rule 1.
:::

The bounds do not depend on the length or the place of the interval, or on the size and the shape of the polygon. @fig:hml-polygon shows a hexagon, with the bound $\big( \frac12 (1 + N_p) \big)^6$.

::: figure fig:hml-polygon {fig=n13-hml-polygon width=0.75}
Left: the frequencies in one half-plane. The norm of this cut in $\mathcal{M}_p$ is at most $\frac12 (1 + N_p)$. Right: a hexagon is the common part of six half-planes, so its symbol is a product of six cuts.
:::

::: pitfall
The number of sides does enter. Regular polygons with $k$ sides tend to a disc for $k \to \infty$, but for $p \ne 2$ we have $N_p > 1$, and the bound of part 3 tends to infinity. So rule 5 gives nothing for the disc.
:::

On the line we can add up cuts instead of multiplying them. For a function $m$ on $\mathbb{R}$ let $V(m)$ be the least upper bound of $\sum_{i=1}^N |m(t_i) - m(t_{i-1})|$ over all finite lists $t_0 < \dots < t_N$ of real numbers. If $V(m) < \infty$, then the limits $m(-\infty)$ and $m(\infty)$ exist. In this case the real and the imaginary part of $m$ have bounded variation on each interval in the sense of @def:bv-bounded-variation. By @thm:bv-jordan they are differences of monotone functions, so $m$ is continuous outside a countable set.

::: proposition prop:hml-bounded-variation (Bounded variation) {lean="none: new; Mathlib has no bound for the Hilbert transform on Lp"}
Let $1 < p < \infty$, and let $m$ be a function on $\mathbb{R}$ with $V(m) < \infty$. Then
$$ \lVert m \rVert_{\mathcal{M}_p} \le \tfrac12 \, |m(-\infty) + m(\infty)| + \tfrac12 \, N_p \, V(m) . $$ {#eq:hml-bounded-variation}
:::

::: proof
For $k \ge 1$ let $t_i = i 2^{-k}$ for $|i| \le 4^k$. Let $m_k$ be $m(-\infty)$ to the left of the first point, $m(t_i)$ on $[t_i, t_{i+1})$, and $m(\infty)$ to the right of the last point, this point included. If $m$ is continuous at $\xi$, then $m_k(\xi) \to m(\xi)$. The other $\xi$ are countably many. So $m_k \to m$ almost everywhere, and the values of $m$ at its jumps play no part.

Let $\delta_i$ be the jump of $m_k$ at $t_i$. Then $\sum_i |\delta_i| \le V(m)$ and $\sum_i \delta_i = m(\infty) - m(-\infty)$. Almost everywhere $1_{[t, \infty)}(\xi) = \frac12 + \frac12 \operatorname{sgn}(\xi - t)$. Hence
$$ m_k(\xi) = m(-\infty) + \sum_i \delta_i \, 1_{[t_i, \infty)}(\xi) = \tfrac12 \big( m(-\infty) + m(\infty) \big) + \tfrac12 \sum_i \delta_i \operatorname{sgn}(\xi - t_i) . $$
Each function $\operatorname{sgn}(\xi - t_i)$ has the norm $N_p$. So $\lVert m_k \rVert_{\mathcal{M}_p}$ is at most the right side of @eq:hml-bounded-variation, for all $k$. Rule 5 gives the claim.
:::

For an interval $V(m) = 2$, and the limits are $0$. So @eq:hml-bounded-variation gives $N_p$ again. If $m$ has a continuous derivative, then $V(m) = \int |m'| \, d\xi$.

The condition $V(m) < \infty$ is not necessary. The next symbol has modulus $1$ and infinite variation, and it is a multiplier on the line.

::: example ex:hml-wave (The symbol of the wave equation)
Let $m(\xi) = e^{i|\xi|}$ and $\tau = \frac{1}{2\pi}$. On the line $m(\xi) = \cos \xi + i \operatorname{sgn} \xi \, \sin \xi$. The symbols $\cos \xi$ and $\sin \xi$ are $\frac12 (e^{2\pi i \tau \xi} + e^{-2\pi i \tau \xi})$ and $\frac{1}{2i} (e^{2\pi i \tau \xi} - e^{-2\pi i \tau \xi})$, and $i \operatorname{sgn} \xi$ is $-1$ times the symbol of $H$. So
$$ T_m f(x) = \tfrac12 \big( f(x + \tau) + f(x - \tau) \big) - \tfrac{1}{2i} \big( Hf(x + \tau) - Hf(x - \tau) \big) . $$ {#eq:hml-wave}
Hence $\lVert T_m f \rVert_p \le (1 + N_p) \lVert f \rVert_p$ for $1 < p < \infty$. In $\mathbb{R}^n$ with $n \ge 2$ the symbol $e^{i|\xi|}$ is a multiplier only for $p = 2$ [@peral1980]. We state this without proof; Peral's paper finds the exact exponents for the wave equation. Waves from all points of a sphere meet at its center at one time, and there the solution is large.
:::

::: check chk:hml-half-spaces
1. Let $m = 2$ on $[0, 1)$, $m = 5$ on $[1, 3)$ and $m = 0$ elsewhere. Find the bound of @eq:hml-bounded-variation.
2. Why is the norm of $1_{[c, d]}$ in $\mathcal{M}_p(\mathbb{R})$ the same for all $c < d$?
3. Bound the norm of the indicator function of a triangle in the plane, and of the plane without a triangle.
:::
