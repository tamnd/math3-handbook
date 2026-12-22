---
title: Many maximal functions at once
---

The maximal function is not linear, so @prop:hlp-marcinkiewicz-zygmund says nothing about it. But a bound for lists of maximal functions is what we need if each piece $\Delta_j f$ is hit by its own average. For $r = \infty$ there is one at once: $\sup_j Mf_j \le M(\sup_j |f_j|)$. What holds for a sum of powers in place of the supremum?

::: theorem thm:hlp-fefferman-stein (Fefferman-Stein) {lean="none: new; the Carleson project has the maximal theorem but not for sequences"}
Let $1 < p, r < \infty$. There is a constant $C$ that depends only on $n$, $p$ and $r$ such that for all sequences $(f_j)$ of measurable functions on $\mathbb{R}^n$
$$ \Big\lVert \Big( \sum_j (Mf_j)^r \Big)^{1/r} \Big\rVert_p \le C \, \Big\lVert \Big( \sum_j |f_j|^r \Big)^{1/r} \Big\rVert_p . $$ {#eq:hlp-fefferman-stein}
:::

This is the **vector-valued maximal inequality**. The case $p = r$ is the maximal theorem for each $f_j$. For $p > r$ we test the sum of the $(Mf_j)^r$ against a weight $w$, and @thm:hmx-weighted moves the maximal operator from the $f_j$ to $w$. There is no such step for $p < r$. There we prove a weak bound at $p = 1$, and interpolate between $1$ and $r$.

::: proof
Let the right side be finite. Then each $f_j$ is in $L^p$. By monotone convergence it is enough to treat finitely many functions $f_1, \dots, f_N$, with $C$ independent of $N$. Let $F = \big( \sum_j |f_j|^r \big)^{1/r}$.

*The case $p = r$.* By @prop:ldiff-maximal-lp, $\sum_j \int (Mf_j)^r \, dx \le C \sum_j \int |f_j|^r \, dx$.

*The case $p > r$.* Let $q$ be conjugate to $\frac pr$, and let $w \ge 0$ be a simple function with $\lVert w \rVert_q \le 1$. By @eq:hmx-weighted-strong with the exponent $r$, Hölder's inequality and the maximal theorem in $L^q$, $1 < q < \infty$,
$$ \int \sum_j (Mf_j)^r \, w \, dx \le C \int F^r \, Mw \, dx \le C \, \lVert F^r \rVert_{p/r} \lVert Mw \rVert_q \le C' \lVert F \rVert_p^r . $$ {#eq:hlp-weight-duality}
For a complex simple function $h$ we use $w = |h|$. The function $\sum_j (Mf_j)^r$ is in $L^{p/r}$, so @lem:hip-converse bounds its norm there by $C' \lVert F \rVert_p^r$. The root of order $r$ is the claim.

*The case $p < r$.* @exr:hlp-fs-small-p proves for $F \in L^1(\mathbb{R}^n)$ and $\alpha > 0$
$$ \Big| \Big\{ \Big( \sum_j (Mf_j)^r \Big)^{1/r} > \alpha \Big\} \Big| \le \frac{C}{\alpha} \int F \, dx . $$ {#eq:hlp-fs-weak}
Its proof takes the stopping cubes $Q_k$ of $F$ at the height $\alpha$. Outside the cubes $F \le \alpha$, and the case $p = r$ is enough. Inside we replace each $|f_j|$ by its means over the cubes. Away from the cubes this changes $Mf_j$ only by a constant factor, and the new functions have a small $F$. The operator $\varphi \mapsto \big( \sum_j M(\varphi f_j / F)^r \big)^{1/r}$ is sublinear, and it is of weak type $(1, 1)$ and of type $(r, r)$. So @thm:hip-marcinkiewicz gives the bound for $1 < p < r$, and $\varphi = F$ is the claim.
:::

If $k$ has an integrable radial majorant, then $\sup_t |f_j * k_t| \le C Mf_j$ by @thm:hmx-majorant. So the theorem bounds every list $(f_j * k_{t_j})_j$, with different scales $t_j$ for different $j$.

The theorem has no constant for $r = 1$.

::: example ex:hlp-many-intervals (Many short intervals)
Let $n = 1$, and let $f_j$ be the indicator function of $[\frac{j-1}{N}, \frac jN)$ for $1 \le j \le N$. Then $\sum_j f_j = 1_{[0, 1)}$ has the norm $1$ in each $L^p$. In the middle of the interval with the number $i$ the best interval for $Mf_j$ ends at the far end of the interval with the number $j$. So $Mf_j = \frac{1}{2|i - j| + 1}$ there. For $N = 2K + 1$ and the middle interval
$$ \sum_{j=1}^N Mf_j\big( \tfrac12 \big) = 1 + 2 \sum_{m=1}^{K} \frac{1}{2m + 1} , $$ {#eq:hlp-many-intervals}
which grows like $\log N$. It is $2.5746$ for $N = 9$ and $4.8755$ for $N = 99$. @exr:hlp-fs-one shows that the sum is at least $\frac12 \log N$ on all of $[0, 1)$. For $r > 1$ the sum of the powers $(2m + 1)^{-r}$ converges, and nothing grows.
:::

::: check chk:hlp-vector-maximal
1. Prove $\sup_j Mf_j \le M(\sup_j |f_j|)$.
2. Why can we not take $r = 1$ in @eq:hlp-weight-duality?
3. Let $f_j = 1_{E_j}$ with disjoint sets $E_j$. What does the theorem say for $p = r$?
:::
