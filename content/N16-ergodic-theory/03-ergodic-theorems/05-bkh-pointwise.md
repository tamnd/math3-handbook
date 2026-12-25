---
title: The pointwise ergodic theorem
---

We have a limit in $L^2$, a candidate for the limit at a point, and a bound for the largest average. The next theorem puts them together. Most of the later chapters use it.

::: theorem thm:bkh-birkhoff (Pointwise ergodic theorem)
Let $(X, \mathcal{B}, \mu, T)$ be a system and $f \in L^1(\mu)$. Then
$$ A_N f(x) \to \mathbb{E}[f \mid \mathcal{I}](x) \quad \text{for almost every } x , \qquad \text{and} \qquad \lVert A_N f - \mathbb{E}[f \mid \mathcal{I}] \rVert_1 \to 0 . $$ {#eq:bkh-birkhoff}
:::

This is Birkhoff's **pointwise ergodic theorem**. The map need not be invertible, the space need not be standard, and the system need not be ergodic.

::: proof
We may take $f$ real. Let $g$ be a version of $\mathbb{E}[f \mid \mathcal{I}]$ that is $\mathcal{I}$-measurable and finite at each point. By @lem:bkh-invariant $g \circ T = g$ everywhere, so $A_N g = g$. We replace $f$ by $f - g$ and must show for this new $f$ with $\mathbb{E}[f \mid \mathcal{I}] = 0$ that $A_N f \to 0$.

*Almost every point.* Let $\varepsilon > 0$ and $F = \{ x : \limsup_N A_N f(x) > \varepsilon \}$. From
$$ A_N f(Tx) = \frac{N + 1}{N} A_{N+1} f(x) - \frac{f(x)}{N} $$
we see that the upper limit is the same at $Tx$ and at $x$. So $T^{-1}F = F$, that is, $F \in \mathcal{I}$.

Apply @thm:bkh-maximal to $f' = (f - \varepsilon) 1_F$. Since $F$ is invariant, $A_N f' = 1_F \cdot (A_N f - \varepsilon)$. This is $0$ outside $F$, and at each point of $F$ it is positive for some $N$. So the set $E$ of the theorem is $F$, and
$$ 0 \le \int_F (f - \varepsilon) \, d\mu = \int_F \mathbb{E}[f \mid \mathcal{I}] \, d\mu - \varepsilon \mu(F) = - \varepsilon \mu(F) . $$
Hence $\mu(F) = 0$. Take $\varepsilon = 1, \frac12, \frac13, \dots$ to get $\limsup_N A_N f \le 0$ almost everywhere. The same for $-f$ gives $\liminf_N A_N f \ge 0$ almost everywhere.

*Convergence in $L^1$.* Go back to the first $f$. For $K > 0$ let $f_K = f$ where $\lvert f \rvert \le K$ and $f_K = 0$ elsewhere. The map $T$ keeps integrals, so $\lVert A_N(f - f_K) \rVert_1 \le \lVert f - f_K \rVert_1$. The conditional expectation is a contraction of $L^1$ (@prop:cexp-contraction). Therefore
$$ \lVert A_N f - \mathbb{E}[f \mid \mathcal{I}] \rVert_1 \le 2 \lVert f - f_K \rVert_1 + \lVert A_N f_K - \mathbb{E}[f_K \mid \mathcal{I}] \rVert_1 . $$
For fixed $K$ the last function tends to $0$ almost everywhere by the first part, and it is at most $2K$ in absolute value. By dominated convergence its norm tends to $0$. So the upper limit of the left side is at most $2 \lVert f - f_K \rVert_1$, and this tends to $0$ for $K \to \infty$.
:::

@fig:bkh-pointwise shows the theorem for the doubling map.

::: figure fig:bkh-pointwise {fig=n16-bkh-pointwise width=0.95}
The averages $A_N f$ of $f = 1_{[0, 1/2)}$ along twenty orbits of the doubling map, with $N$ on a logarithmic scale. All of them approach $\frac12$, each at its own times.
:::

This system is ergodic, and almost all orbits have the same limit. The next example has two.

::: example ex:bkh-two-parts (Two ergodic parts)
Let $T$ map each half of $[0, 1)$ to itself by doubling: $Tx = 2x \bmod \frac12$ on $[0, \frac12)$ and $Tx = \frac12 + \big( 2(x - \frac12) \bmod \frac12 \big)$ on $[\frac12, 1)$. Each half carries a copy of the doubling map, scaled by $\frac12$. So $T$ keeps $m$, and an invariant set meets each half in a null set or in almost all of it. Up to null sets $\mathcal{I}$ consists of $\emptyset$, the two halves and $[0, 1)$. The conditional expectation is the mean over the half that contains $x$. For $f(x) = x^2$ this gives
$$ \begin{gathered} \lim_{N \to \infty} A_N f(x) = 2 \int_0^{1/2} t^2 \, dt = \frac{1}{12} \ \text{ for almost every } x < \tfrac12 , \\ 2 \int_{1/2}^{1} t^2 \, dt = \frac{7}{12} \ \text{ for almost every } x \ge \tfrac12 . \end{gathered} $$
The integral of $f$ over the whole space is $\frac13$, and no typical orbit has this average (@fig:bkh-two-parts).
:::

::: figure fig:bkh-two-parts {fig=n16-bkh-two-parts width=0.95}
The system of @ex:bkh-two-parts. Left: the map. Right: the averages of $x^2$ along five orbits in each half, with the limits $\frac{1}{12}$ and $\frac{7}{12}$. The dashed line is the integral $\frac13$.
:::

Chapter 10 shows that this example is typical: each standard system is put together from ergodic parts, and the limit of $A_N f$ at $x$ is the integral of $f$ over the part of $x$.

::: pitfall pit:bkh-null-set (The null set depends on $f$)
The theorem gives one null set for each $f$, not one null set for all $f$. Let $x$ be a point of $[0, 1)$ and let $f$ be the indicator function of its orbit under the doubling map. The orbit is countable, so $\int f \, dm = 0$. But $A_N f(x) = 1$ for all $N$. So each point is exceptional for some $f$. For countably many functions one null set is enough, since a countable union of null sets is a null set.
:::

::: check chk:bkh-pointwise
1. Let $T$ be a permutation of a finite set, each point with the same measure. What does @thm:bkh-birkhoff say?
2. Does the proof use @thm:bkh-von-neumann?
3. Let $f \ge 0$ be integrable. Show that $\int f \, d\mu = 0$ if $\mathbb{E}[f \mid \mathcal{I}] = 0$ almost everywhere.
:::
