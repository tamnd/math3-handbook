---
title: From cubes to balls
---

We have the best weak bound for $M_d$. To carry it over to centred means we compare sets, since we cannot compare the functions at each point. For a cube $Q$ let $2Q$ be the cube with the same center and twice the side. Let
$$ M_c f(x) = \sup_{Q} \frac{1}{|Q|} \int_Q |f| \, dy $$ {#eq:hmx-cube-maximal}
be the maximal function on the cubes $Q$ with center $x$ and sides parallel to the axes.

::: proposition prop:hmx-compare (Centred cubes and dyadic cubes)
Let $1 \le p < \infty$, $f \in L^p(\mathbb{R}^n)$ and $\alpha > 0$. Let $Q_1, Q_2, \dots$ be the maximal dyadic cubes on which the mean of $|f|$ is above $\alpha$. Then
$$ \{M_c f > 4^n \alpha\} \subseteq \bigcup_j 2Q_j , \qquad |\{M_c f > 4^n \alpha\}| \le 2^n |\{M_d f > \alpha\}| . $$ {#eq:hmx-compare}
:::

::: proof
By Hölder's inequality the mean of $|f|$ over a cube $Q$ is at most $|Q|^{-1/p} \lVert f \rVert_p$. So the cubes with a mean above $\alpha$ have bounded sides, and the $Q_j$ exist, are disjoint, and fill $\{M_d f > \alpha\}$ (@prop:hmx-dyadic-cubes).

Let $x \notin \bigcup_j 2Q_j$, and let $Q$ be a cube with center $x$ and side $\ell$. Choose the integer $k$ with $2^{k-1} \le \ell < 2^k$. In each coordinate $Q$ has a length below $2^k$, so it meets at most two dyadic intervals of length $2^k$. Hence $Q$ meets at most $2^n$ dyadic cubes $R$ of side $2^k$.

None of these $R$ lies in a cube $Q_j$. Suppose that $R \subseteq Q_j$. Then the side of $Q_j$ is at least $2^k > \ell$. The cube $Q$ meets $Q_j$, so each coordinate of $x$ has at most the distance $\frac{\ell}{2}$ from the matching side of $Q_j$. Since $\frac\ell2 < \frac12 \ell(Q_j)$, the point $x$ lies in $2Q_j$, against our choice of $x$.

So no $R$ has a mean above $\alpha$, for else $R$ would lie in a maximal cube. We conclude
$$ \frac{1}{|Q|} \int_Q |f| \, dy \le \frac{1}{\ell^n} \sum_R \int_R |f| \, dy \le \frac{2^n \cdot 2^{kn} \alpha}{\ell^n} \le 4^n \alpha , $$
because $2^k \le 2\ell$. Hence $M_c f(x) \le 4^n \alpha$. This is the first claim of @eq:hmx-compare. The second follows, since the measure of the union is at most $\sum_j 2^n |Q_j| = 2^n |\{M_d f > \alpha\}|$.
:::

A ball $B_r(x)$ lies in the cube with center $x$ and side $2r$, and this cube lies in the closed ball of radius $r \sqrt n$. So for all $x$
$$ Mf(x) \le \frac{2^n}{\omega_n} M_c f(x) , \qquad M_c f(x) \le \frac{\omega_n n^{n/2}}{2^n} Mf(x) . $$ {#eq:hmx-balls-cubes}
With @thm:hmx-dyadic we get a new proof of the weak bound, $|\{Mf > \alpha\}| \le \frac{16^n}{\omega_n \alpha} \lVert f \rVert_1$, and of the $L^p$ bounds. For $n = 1$ the constant is $8$ and not $3$. The gain is that every step was about disjoint cubes. The inclusion in @eq:hmx-compare names the cubes that do the work, and Section 1.6 uses this for weights.

## Shifted grids

The cubes $2Q_j$ were necessary because a small cube can lie across a face that belongs to dyadic cubes of all sizes. The interval $(-\varepsilon, \varepsilon)$ is in no dyadic interval at all. A second grid whose end points are far from those of the first repairs this. Shifting all of $\mathcal{D}$ by one number does not help for all scales at once, so the shift changes its sign from one generation to the next.

For $\tau \in \{0, \frac13\}^n$ let $\mathcal{D}^\tau_k$ be the set of the cubes $2^{-k} \big( j + (-1)^k \tau + [0, 1)^n \big)$ with $j \in \mathbb{Z}^n$, and let $\mathcal{D}^\tau$ be the union over all $k \in \mathbb{Z}$. Then $\mathcal{D}^0 = \mathcal{D}$.

::: lemma lem:hmx-shifted-grids (Shifted grids)
1. For each $\tau$ the cubes of $\mathcal{D}^\tau$ have the properties 1 to 4 of @prop:hmx-dyadic-cubes.
2. For each cube $Q$ there are $\tau \in \{0, \frac13\}^n$ and $Q' \in \mathcal{D}^\tau$ with $Q \subseteq Q'$ and $\ell(Q') \le 6 \, \ell(Q)$.
:::

::: proof
*Part 1.* It is enough to look at one coordinate and $\tau = \frac13$. The end points of generation $k$ are the numbers $2^{-k}\big( j + \frac{(-1)^k}{3} \big)$. An end point of generation $k - 1$ is
$$ 2^{-k+1} \Big( j - \frac{(-1)^k}{3} \Big) = 2^{-k} \Big( 2j - (-1)^k + \frac{(-1)^k}{3} \Big) , $$
because $-\frac23 = -1 + \frac13$. So it is an end point of generation $k$ too. Hence each interval of generation $k - 1$ is the union of two intervals of generation $k$, and the other properties follow from this as before.

*Part 2.* Let $\ell = \ell(Q)$, and choose $k$ with $3\ell < 2^{-k} \le 6\ell$. The end points of generation $k$ in one coordinate are $2^{-k}\mathbb{Z}$ for the shift $0$ and $2^{-k}(\mathbb{Z} \pm \frac13)$ for the shift $\frac13$. A point of the first set and a point of the second have at least the distance $\frac13 2^{-k} > \ell$. So for each $i$ the $i$-th side of $Q$, an interval of length $\ell$, cannot hold end points of both kinds. Let $\tau_i$ be a shift of which it holds no end point. Then this side lies in one interval of generation $k$ with the shift $\tau_i$. The product of these intervals is a cube $Q' \in \mathcal{D}^\tau$ of side $2^{-k}$.
:::

::: figure fig:hmx-shifted {fig=n13-hmx-shifted width=0.95}
The end points of the grids with the shifts $0$ (top) and $\frac13$ (bottom), for four generations. The interval $I = [-0.1, 0.1]$ holds the point $0$, which is an end point of each generation of the first grid. In the second grid $I$ lies in $[-\frac16, \frac13)$, and the length $\frac12$ of this interval is less than $6 \cdot 0.2$.
:::

In @fig:hmx-shifted the interval around $0$ fits in no interval of the first grid, and it fits in a short one of the second. By part 1, @thm:hmx-dyadic holds for each grid $\mathcal{D}^\tau$, with its maximal function $M^\tau$ and the same proof. By part 2, a mean over a cube $Q$ that holds $x$ is at most $6^n$ times the mean over a cube $Q' \ni x$ of one of the grids. So
$$ \sup_{Q \ni x} \frac{1}{|Q|} \int_Q |f| \, dy \le 6^n \max_\tau M^\tau f(x) . $$ {#eq:hmx-grids-pointwise}
This is a comparison at each point, and $2^n$ dyadic maximal functions control all cubes. @exr:hmx-two-shifts shows that one grid is not enough.

## One side of a point

On the line we can also look only to the right. Let
$$ M_+ f(x) = \sup_{h > 0} \frac1h \int_x^{x+h} |f(y)| \, dy , $$ {#eq:hmx-one-sided}
and let $M_- f$ be the same with the intervals $(x - h, x)$. F. Riesz found that the weak bound for $M_+$ is an equality. Consider the function $F(x) = \int_0^x |f| \, dy - \alpha x$. The mean over $(x, x + h)$ is above $\alpha$ exactly if $F(x + h) > F(x)$. Think of the graph of $F$ as a mountain range, with the sun on the horizon at the far right. A point $x$ is in the shadow if a later point is higher. So $\{M_+ f > \alpha\}$ is the set in the shadow.

::: lemma lem:hmx-rising-sun (Rising sun lemma)
Let $f \in L^1(\mathbb{R})$ and $\alpha > 0$. The set $E = \{M_+ f > \alpha\}$ is open, and it is a countable union of disjoint bounded open intervals $(a_j, b_j)$ with
$$ \int_{a_j}^{b_j} |f| \, dy = \alpha (b_j - a_j) . $$ {#eq:hmx-rising-interval}
In particular
$$ \alpha \, |\{M_+ f > \alpha\}| = \int_{\{M_+ f > \alpha\}} |f| \, dy . $$ {#eq:hmx-rising-sun}
:::

This is the **rising sun lemma**, and its proof is @exr:hmx-rising-sun. The picture shows the reason. A valley in the shadow starts at a point $a_j$ from which the light passes over the valley and touches the next higher or equal ridge at $b_j$, so $F(a_j) = F(b_j)$. @fig:hmx-rising-sun shows this for a step function.

::: figure fig:hmx-rising-sun {fig=n13-hmx-rising-sun width=0.95}
The function $F(x) = \int_0^x f \, dy - 2x$ for the step function $f$ with the values $0, 0, 1, 4, 0, 0, 3, 0$ on $[0, 8)$. The light comes from the right. The shadows are over $(1.5, 4)$ and $(5.5, 7)$, of total length $4$, and the integral of $f$ over them is $8 = 2 \cdot 4$.
:::

The point $x$ cuts an open interval that holds it into two parts, and the mean over the interval is a weighted mean of the means over the parts. In the other direction, the intervals $(x - \varepsilon, x + h)$ come near to $(x, x + h)$. So on the line
$$ \widetilde{M}f(x) = \max\big( M_+ f(x), M_- f(x) \big) , \qquad |\{\widetilde{M}f > \alpha\}| \le \frac2\alpha \lVert f \rVert_1 . $$ {#eq:hmx-uncentred-line}
The block showed that $2$ is best possible. Hence $C = 2$ is enough for the centred function too, which is better than the constant $3$ of N6. The one-sided function also obeys $\lVert M_+ f \rVert_p \le p' \lVert f \rVert_p$ for $1 < p < \infty$, because the proof of part 2 of @thm:hmx-dyadic used only the inequality in part 1.

::: check chk:hmx-comparison
1. Let $n = 1$, $f = 1_{[0, 1)}$ and $\alpha = \frac18$. Find $\{M_d f > \alpha\}$, and compare its length with that of $\{M_c f > 4\alpha\}$.
2. Find an interval of $\mathcal{D}^{1/3}$ of length at most $6 \cdot 0.02$ that holds $[0.99, 1.01]$.
3. Find $M_+ f$ for $f = 1_{[0, 1]}$, and check @eq:hmx-rising-sun for $0 < \alpha < 1$.
:::
