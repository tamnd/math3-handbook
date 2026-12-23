---
title: The ball is not a multiplier
---

## The question

In one dimension the cut of the frequencies to an interval is bounded on $L^p$ for $1 < p < \infty$. In $\mathbb{R}^n$ the same holds for a half-space and for a polygon (@prop:hml-polygon). A ball is a limit of polygons with more and more sides. Is its indicator function a multiplier too? The numbers in Section 6.9 already grow.

::: theorem thm:hkk-fefferman (Fefferman) {lean="none: new; Mathlib has no multipliers on Lp"}
Let $n \ge 2$, $1 \le p \le \infty$, and let $B$ be the unit ball of $\mathbb{R}^n$. The function $1_B$ is an $L^p$ multiplier if and only if $p = 2$.
:::

This is the **ball multiplier theorem** [@fefferman1971]. By rule 4 of @prop:hml-rules it holds for each ball. The proof has three steps. A ball in $\mathbb{R}^n$ leads to a disc. A large disc looks like a half-plane near each point of its boundary, so a bound for the disc gives one bound for the half-planes of all directions together. The tree shows that there is no such bound.

## From the ball to half-planes

::: lemma lem:hkk-slices (Slices of a multiplier) {lean="none: new; Mathlib has no multipliers on Lp"}
Let $n \ge 2$, $1 < p < \infty$ and $m \in \mathcal{M}_p(\mathbb{R}^n)$. Let $m$ be a bounded Borel function that is continuous at $(\xi', 0)$ for almost every $\xi' \in \mathbb{R}^{n-1}$. Then $m_0(\xi') = m(\xi', 0)$ is in $\mathcal{M}_p(\mathbb{R}^{n-1})$ with $\lVert m_0 \rVert_{\mathcal{M}_p} \le \lVert m \rVert_{\mathcal{M}_p}$.
:::

The proof (@exr:hkk-slices) tests $m$ with functions $f(x') \varphi(\varepsilon x_n)$. Their frequencies are near the hyperplane $\xi_n = 0$. The function $1_B$ is continuous outside the unit sphere, and its slice is the indicator function of the unit ball in $\mathbb{R}^{n-1}$. So if $1_B$ were a multiplier for some $n \ge 3$, the disc would be one for the same $p$.

For a unit vector $v \in \mathbb{R}^2$ let $P_v$ be the operator with the symbol $1_{\{\xi \cdot v > 0\}}$, the cut to a half-plane.

::: lemma lem:hkk-meyer (Meyer) {lean="none: new; Mathlib has no multipliers on Lp"}
Let $1 < p < \infty$, and let $N$ be the norm of the indicator function of the unit disc in $\mathcal{M}_p(\mathbb{R}^2)$. Let $N < \infty$. Then for all unit vectors $v_1, \dots, v_J$ and all $f_1, \dots, f_J \in L^2 \cap L^p$
$$ \Big\lVert \Big( \sum_j |P_{v_j} f_j|^2 \Big)^{1/2} \Big\rVert_p \le C_p N \, \Big\lVert \Big( \sum_j |f_j|^2 \Big)^{1/2} \Big\rVert_p , $$ {#eq:hkk-meyer}
with a constant $C_p$ that does not depend on $J$, $v_j$ and $f_j$.
:::

@fig:hkk-meyer shows the idea. The discs with radius $r$ and center $r v_j$ all touch the origin. For $r \to \infty$ they grow to half-planes. But they are translates of one disc, and a translation of the symbol only multiplies the functions by waves of modulus $1$.

::: figure fig:hkk-meyer {fig=n13-hkk-meyer width=0.85}
Left: discs of radius $r = 1$, $2$ and $4$ with the center $r v$ and the limit $\xi \cdot v > 0$. Right: for five vectors $v_j$ the discs are translates of one disc around $0$ (dashed).
:::

::: proof
Let $S_r$ be the operator with the symbol $1_{\{|\xi| < r\}}$. It has the norm $N$ on $L^p$ by rule 4 of @prop:hml-rules. By @prop:hlp-marcinkiewicz-zygmund, with $C_p = \frac{B_p}{A_p}$,
$$ \Big\lVert \Big( \sum_j |S_r g_j|^2 \Big)^{1/2} \Big\rVert_p \le C_p N \, \Big\lVert \Big( \sum_j |g_j|^2 \Big)^{1/2} \Big\rVert_p . $$
Take $g_j(x) = e^{-2\pi i r v_j \cdot x} f_j(x)$. Then $|g_j| = |f_j|$, and $e^{2\pi i r v_j \cdot x} S_r g_j$ is the function whose transform is $\hat f_j$, cut to the disc $|\xi - r v_j| < r$. This disc is the set $|\xi|^2 < 2r \, \xi \cdot v_j$. For $r \to \infty$ its indicator function tends to $1_{\{\xi \cdot v_j > 0\}}$ at each $\xi$. So by Plancherel's theorem and dominated convergence $e^{2\pi i r v_j \cdot x} S_r g_j \to P_{v_j} f_j$ in $L^2$. For a sequence $r_i \to \infty$ this holds almost everywhere for all $j$. Then $|S_{r_i} g_j| \to |P_{v_j} f_j|$, and Fatou's lemma gives @eq:hkk-meyer.
:::

## A half-plane acts on a triangle

The operator $P_v$ acts only in the direction $v$. On each line parallel to $v$ it is the projection $P = \frac12(I + iH)$ of @ex:hht-half-line. So outside the support of $f$ it is half of the Hilbert transform of $f$ along the line, up to the factor $i$.

::: example ex:hkk-half-plane (The next triangle)
Let $T_j$ be a thin triangle of a tree with the vertex $V_j$, and let $R_j$ be its reflection at $V_j$. Let $u$ be the vector from the midpoint of the base to $V_j$, $v_j = \frac{u}{|u|}$, and let $h$ be a vector along half of the base. Then
$$ T_j = \{ V_j - tu + sh : 0 \le t \le 1, \ |s| \le t \} , \qquad R_j = \{ V_j + \tau u + sh : 0 \le \tau \le 1, \ |s| \le \tau \} . $$ {#eq:hkk-coordinates}
Let $f_j = 1_{R_j}$ and let $x = V_j - tu + sh$ be a point of $T_j$ with $t > 0$ and $|s| \le \frac t2$. The line through $x$ in the direction $u$ meets $R_j$ for $|s| \le \tau \le 1$. The Hilbert transform on a line does not depend on the unit of length, so
$$ |P_{v_j} f_j(x)| = \frac{1}{2\pi} \int_{|s|}^1 \frac{d\tau}{\tau + t} = \frac{1}{2\pi} \log \frac{1 + t}{|s| + t} \ge \frac{1}{2\pi} \log \frac{1 + t}{\frac32 t} \ge \frac{1}{2\pi} \log \frac43 > 0.045 . $$ {#eq:hkk-half-plane}
The points with $|s| \le \frac t2$ fill half of the area of $T_j$ (@fig:hkk-half-plane).
:::

::: figure fig:hkk-half-plane {fig=n13-hkk-half-plane width=0.9}
Left: a thin triangle, its reflection $R$, and the half of the triangle with $|s| \le \frac t2$ (dark). Right: $|P_v 1_R|$ along the line $s = 0$ in the direction $u$, with the position in units of $|u|$ and $0$ at the vertex. In the triangle, at the left, it is at least $\frac{1}{2\pi} \log 2 = 0.110$.
:::

So $P_{v_j}$ moves a fixed part of the function $1_{R_j}$ to $T_j$. The sets $R_j$ are disjoint, but the $T_j$ lie on top of each other in a small set.

## The proof

::: proof (Proof of @thm:hkk-fefferman)
For $p = 2$ each bounded function is a multiplier. Let $1_B$ be an $L^p$ multiplier for some $p \ne 2$. By rules 2 and 3 of @prop:hml-rules it is a multiplier for $p'$ and for all exponents between $p$ and $p'$. So we may assume that $2 < p < \infty$. By @lem:hkk-slices, applied $n - 2$ times, we may assume that $n = 2$. Let $N$ be the norm for this $p$.

Let $T$ be a triangle of area $1$ and $\varepsilon > 0$. By @thm:hkk-perron there is a tree $T_1, \dots, T_J$ of $T$ whose union $E$ has an area less than $\varepsilon$. Let $R_j$, $v_j$ and $f_j = 1_{R_j}$ be as in @ex:hkk-half-plane. The sum of the areas $|T_j|$ is $1$. So @eq:hkk-half-plane gives
$$ \int_E \sum_j |P_{v_j} f_j|^2 \, dx \ge \sum_j \int_{T_j} |P_{v_j} f_j|^2 \, dx \ge \sum_j (0.045)^2 \, \tfrac12 |T_j| = c_0 > 0 . $$ {#eq:hkk-lower-sum}
Here $c_0 = 0.001$ is enough. For the upper bound we use Hölder's inequality on $E$ with the exponent $\frac p2 > 1$, and then @lem:hkk-meyer:
$$ \int_E \sum_j |P_{v_j} f_j|^2 \, dx \le |E|^{1 - 2/p} \, \Big\lVert \Big( \sum_j |P_{v_j} f_j|^2 \Big)^{1/2} \Big\rVert_p^2 \le \varepsilon^{1 - 2/p} \, (C_p N)^2 \, \Big\lVert \Big( \sum_j 1_{R_j} \Big)^{1/2} \Big\rVert_p^2 . $$ {#eq:hkk-upper-sum}
By @lem:hkk-reach the $R_j$ are disjoint, so the last norm is $1$. Hence $c_0 \le \varepsilon^{1 - 2/p} (C_p N)^2$ for each $\varepsilon > 0$. This is false for small $\varepsilon$.
:::

The proof uses three facts: a half-plane moves mass to the next triangle, there are many directions, and $p > 2$ punishes a concentration on a small set. A polygon has finitely many directions, so there is no contradiction for it. But the norm of a regular polygon must grow without a bound when the number of its sides grows. Otherwise rule 5 of @prop:hml-rules would give the disc.

::: example ex:hkk-slow-growth (Many directions are needed)
How many half-planes does the proof need for $p = 4$? Let $A$ be the best constant in the place of $C_p N$ in @eq:hkk-meyer for the directions $v_j$ of a tree with $2^k$ thin triangles. The tree of @exr:hkk-best-ratio has $|E| \le \frac{2}{k+2}$ for $|T| = 1$. With @eq:hkk-lower-sum and @eq:hkk-upper-sum we get
$$ A \ge \sqrt{c_0} \, \Big( \frac{k+2}{2} \Big)^{\frac12 - \frac1p} , \qquad c_0 = \tfrac12 (0.045)^2 . $$ {#eq:hkk-slow-growth}
For $p = 4$ the power is $\frac14$. One half-plane already needs $A \ge 1$, and the right side is larger than $1$ only when $k$ is larger than about $1.95$ million. So the constant grows without a bound, but the lower bound grows only like a power of the logarithm of the number of directions. For $p$ near $2$ the power is near $0$, and for $p = 2$ nothing grows.
:::

The theorem has a consequence for Fourier series. For $f$ on the torus $\mathbb{T}^2$ the partial sums over the squares $|k_i| \le N$ converge to $f$ in $L^p$ for $1 < p < \infty$. The partial sums over the discs $|k| \le N$ do this for all $f \in L^p$ only if $p = 2$ (@exr:hkk-partial-sums). A smoother cut helps. The means of Bochner and Riesz have the symbol $(1 - |\xi|^2)^a$ in the ball, and @thm:hrs-bochner-riesz gives bounds for them.

::: check chk:hkk-ball
1. Why does @thm:hkk-fefferman not contradict @prop:hml-polygon for a square?
2. Where does the proof use $p > 2$, and why is the case $p < 2$ then also done?
3. Compute $|P_{v_j} f_j|$ at the midpoint of the base of $T_j$.
4. Is $1_{\{1 \le |\xi| < 2\}}$ an $L^p$ multiplier for some $p \ne 2$?
:::
