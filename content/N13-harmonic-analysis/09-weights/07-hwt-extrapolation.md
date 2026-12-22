---
title: Extrapolation
---

A bound on $L^2(dx)$ gives no bound on $L^p$ without more information. But a bound on $L^2(w)$ for all $w \in A_2$ contains the bounds for all $p$. The algorithm of Rubio de Francia chooses the weights.

::: theorem thm:hwt-extrapolation (Rubio de Francia extrapolation) {lean="none: new; Mathlib has no classes of weights"}
Let $1 < r < \infty$ and let $\varphi : [1, \infty) \to [0, \infty)$ be increasing. Let $\mathcal{F}$ be a family of pairs $(f, g)$ of measurable functions $\ge 0$ on $\mathbb{R}^n$ such that for all $(f, g) \in \mathcal{F}$ and all $W \in A_r$
$$ \lVert g \rVert_{L^r(W)} \le \varphi([W]_{A_r}) \, \lVert f \rVert_{L^r(W)} . $$ {#eq:hwt-start}
Let $1 < p < \infty$ and $w \in A_p$. Then there is a constant $C$ that depends only on $n$, $p$, $r$, $\varphi$ and an upper bound of $[w]_{A_p}$ such that for all $(f, g) \in \mathcal{F}$
$$ \lVert g \rVert_{L^p(w)} \le C \, \lVert f \rVert_{L^p(w)} . $$ {#eq:hwt-extrapolated}
:::

This is the **extrapolation theorem** for weights. If a right side is infinite, nothing is claimed. For an operator $T$, linear or not, we use the pairs $(|f|, |Tf|)$.

The proof writes the norm of $g$ as a supremum of $\int g h \, w \, dx$, and makes from $f$ and $h$ one weight $W \in A_r$. Hölder's inequality for $W$ then leads back to the norms in $L^p(w)$ and $L^{p'}(w)$.

::: proof
*Two algorithms.* By @thm:hwt-muckenhoupt there is $B > 0$ that bounds the norm of $M$ on $L^p(w)$ and on $L^{p'}(v)$, where $v = w^{1 - p'} \in A_{p'}$. Let $S' h = \frac1w M(hw)$ for $h \ge 0$ in $L^{p'}(w)$. As $w^{-p'} w = v$ and $w^{p'} v = w$,
$$ \int (S' h)^{p'} \, w \, dx = \int M(hw)^{p'} \, v \, dx \le B^{p'} \int (hw)^{p'} \, v \, dx = B^{p'} \int h^{p'} \, w \, dx . $$
So @lem:hwt-algorithm holds for $M$ on $L^p(w)$ and for $S'$ on $L^{p'}(w)$. Let $\mathcal{R}$ and $\mathcal{R}'$ be the two algorithms, both with $B$. Property 3 says
$$ M(\mathcal{R} k) \le 2B \, \mathcal{R} k , \qquad M(w \, \mathcal{R}' h) \le 2B \, w \, \mathcal{R}' h . $$ {#eq:hwt-two-a1}
If $k$ and $h$ are not $0$ almost everywhere, both functions are positive, because $M$ of such a function is positive everywhere. They are finite almost everywhere. So by @eq:hwt-a1-maximal both are $A_1$ weights with a characteristic at most $a = 2B \omega_n n^{n/2}$.

*The weight $W$.* Let $(f, g) \in \mathcal{F}$ with $\lVert f \rVert_{L^p(w)} < \infty$. Fix a function $k_0 > 0$ with $\lVert k_0 \rVert_{L^p(w)} = 1$, for example a multiple of $\sum_i 2^{-i} \, w(B_i(0))^{-1/p} \, 1_{B_i(0)}$. Let $\varepsilon > 0$ and $k = f + \varepsilon k_0$. Let $h \ge 0$ with $\lVert h \rVert_{L^{p'}(w)} = 1$. Put $W = (w \, \mathcal{R}' h) \, (\mathcal{R} k)^{1 - r}$. By @eq:hwt-jones, $W \in A_r$ with $[W]_{A_r} \le a \cdot a^{r-1} = a^r$. This number does not depend on $f$, $h$ and $\varepsilon$. By Hölder's inequality and property 2
$$ J := \int (\mathcal{R} k)(\mathcal{R}' h) \, w \, dx \le \lVert \mathcal{R} k \rVert_{L^p(w)} \lVert \mathcal{R}' h \rVert_{L^{p'}(w)} \le 4 \, \big( \lVert f \rVert_{L^p(w)} + \varepsilon \big) . $$ {#eq:hwt-j}

*The pairing.* As $h \le \mathcal{R}' h$, Hölder's inequality with the exponents $r$ and $r'$ gives
$$ \int g h \, w \, dx \le \int g W^{1/r} \cdot W^{-1/r} \, w \, \mathcal{R}' h \, dx \le \Big( \int g^r \, W \, dx \Big)^{1/r} \Big( \int W^{-r'/r} (w \, \mathcal{R}' h)^{r'} \, dx \Big)^{1/r'} . $$
Here $\frac{r'}{r} = r' - 1$ and $(r - 1)(r' - 1) = 1$. So $W^{-r'/r} (w \, \mathcal{R}' h)^{r'} = w \, \mathcal{R}' h \cdot \mathcal{R} k$, and the second integral is $J$. For the first integral we use @eq:hwt-start and then $f \le k \le \mathcal{R} k$:
$$ \int g^r \, W \, dx \le \varphi(a^r)^r \int f^r \, (\mathcal{R} k)^{1 - r} \, w \, \mathcal{R}' h \, dx \le \varphi(a^r)^r \, J . $$
Together $\int g h \, w \, dx \le \varphi(a^r) \, J \le 4 \varphi(a^r) \big( \lVert f \rVert_{L^p(w)} + \varepsilon \big)$.

*The end.* Let $\varepsilon \to 0$. Then $\int g h \, w \, dx \le 4 \varphi(a^r) \lVert f \rVert_{L^p(w)}$ for all $h \ge 0$ with the norm $1$ in $L^{p'}(w)$. With $h$ a multiple of $1_E$ this shows that $g$ is integrable for $w \, dx$ over each set $E$ with $w(E) < \infty$. By @lem:hip-converse for the measure $w \, dx$, $\lVert g \rVert_{L^p(w)} \le 4 \varphi(a^r) \lVert f \rVert_{L^p(w)}$.
:::

The proof does not assume that $\lVert g \rVert_{L^p(w)}$ is finite, and it covers $p < r$ and $p > r$. If we treat these cases separately, each needs only one of the two algorithms [@duoandikoetxea2001, Chapter 7].

::: example ex:hwt-extrapolate-hilbert (One exponent is enough)
Suppose we know @eq:hwt-singular only for $p = 2$. Take $r = 2$, the pairs $(|f|, |Tf|)$ for bounded $f$ with compact support. Let $\varphi(t)$ be the supremum of the norms of $T$ on $L^2(W)$ over all $W$ with $[W]_{A_2} \le t$. It is finite by @eq:hwt-singular for $p = 2$, and it is increasing. The theorem gives @eq:hwt-singular for $T$, all $p$ and all $w \in A_p$. For $w = 1$ these are the bounds on $L^p(\mathbb{R}^n)$, $1 < p < \infty$.
:::

## Sequences of functions

::: corollary cor:hwt-vector (Vector-valued bounds) {lean="none: new; Mathlib has no classes of weights"}
Let $T_1, T_2, \dots$ map the bounded functions with compact support to measurable functions. Suppose that $\lVert T_j f \rVert_{L^2(W)} \le \varphi([W]_{A_2}) \lVert f \rVert_{L^2(W)}$ for all $j$, all such $f$ and all $W \in A_2$, with one increasing function $\varphi$. Let $1 < p, r < \infty$ and $w \in A_p$. Then there is a constant $C$ such that for all sequences $(f_j)$ of bounded functions with compact support
$$ \Big\lVert \Big( \sum_j |T_j f_j|^r \Big)^{1/r} \Big\rVert_{L^p(w)} \le C \, \Big\lVert \Big( \sum_j |f_j|^r \Big)^{1/r} \Big\rVert_{L^p(w)} . $$ {#eq:hwt-vector}
:::

::: proof
We use the theorem twice. First take the pairs $(|f|, |T_j f|)$ for all $j$ and $f$, with the exponent $2$ in the hypothesis and the exponent $r$ in the conclusion. So there is an increasing function $\varphi_1$ with $\int |T_j f|^r \, W \, dx \le \varphi_1([W]_{A_r})^r \int |f|^r \, W \, dx$ for all $j$, $f$ and $W \in A_r$. For $\varphi_1(t)$ we take the least constant for all weights with $[W]_{A_r} \le t$.

Put $f = f_j$ and add over $j$. For the pair of $F = (\sum_j |f_j|^r)^{1/r}$ and $G = (\sum_j |T_j f_j|^r)^{1/r}$ this gives $\int G^r \, W \, dx \le \varphi_1([W]_{A_r})^r \int F^r \, W \, dx$. This is @eq:hwt-start for all pairs $(F, G)$. The theorem with the exponent $r$ in the hypothesis and $p$ in the conclusion is @eq:hwt-vector.
:::

The operators need not be linear. For $T_j = M$ and $w = 1$ the corollary is the inequality of Fefferman and Stein in Section 5.5 (@exr:hwt-fefferman-stein).

::: check chk:hwt-extrapolation
1. Which weight $W$ does the proof give if $p = r = 2$ and $\mathcal{R}' h$ and $\mathcal{R} k$ are equal?
2. Why does the proof add $\varepsilon k_0$ to $f$?
3. Suppose @eq:hwt-start is known only for $W = 1$. Does the conclusion hold for $w = 1$?
:::
