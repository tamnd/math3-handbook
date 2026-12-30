---
title: Discrepancy
---

To compare point sets we need one number that says how evenly a set spreads. The idea is to count. A box at the corner $0$ with the volume $0.3$ should hold about $30\%$ of the points, and the discrepancy measures how far the counts are from the volumes.

Throughout the chapter $P = (x_0, \dots, x_{n-1})$ is a list of $n$ points in $[0, 1)^d$, and a point may occur more than once. The rule is $Q_n(f) = \frac{1}{n} \sum_{i < n} f(x_i)$, and the integral is $\theta = \pi(f) = \int_{[0,1]^d} f(x) \, dx$ with $\pi$ the uniform law. For $a \in [0, 1]^d$ we write $[0, a) = \prod_j [0, a_j)$, $\lvert a \rvert_\times = a_1 a_2 \cdots a_d$ for its volume, and $A([0, a))$ for the number of indices $i$ with $x_i \in [0, a)$.

## Counting points in boxes

::: definition def:qmcd-local-discrepancy (Local discrepancy) {lean="none: a definition of this chapter; Mathlib has no discrepancy"}
The *local discrepancy* of $P$ at $a \in [0, 1]^d$ is

$$ \delta(a) = \frac{A([0, a))}{n} - a_1 a_2 \cdots a_d . $$
:::

So $\delta(a) = Q_n(\mathbb{1}_{[0, a)}) - \pi(\mathbb{1}_{[0, a)})$ is the error of the rule on the indicator of one box. In @fig:qmcd-local-discrepancy the box $[0, 0.6) \times [0, 0.5)$ has the volume $0.3$ and holds 6 of the 12 points, so $\delta(0.6, 0.5) = 0.2$.

::: figure fig:qmcd-local-discrepancy {fig=c13-qmcd-local-discrepancy width=0.5}
The first 12 Halton points in the bases 2 and 3 (@sec:qmcd-halton) and the box $[0, 0.6) \times [0, 0.5)$. The box has the volume $0.3$ and holds 6 points, so the local discrepancy there is $6/12 - 0.3 = 0.2$.
:::

::: definition def:qmcd-star-discrepancy (Star discrepancy) {lean="none: a definition of this chapter; Mathlib has no discrepancy"}
The **star discrepancy** of $P$ is $D^*_n = \sup_{a \in [0, 1]^d} \lvert \delta(a) \rvert$.
:::

::: definition def:qmcd-l2-discrepancy (L² discrepancy) {lean="none: a definition of this chapter; Mathlib has no discrepancy"}
The **L² discrepancy** of $P$ is $D_2 = \big( \int_{[0, 1]^d} \delta(a)^2 \, da \big)^{1/2}$.
:::

Since $\lvert \delta \rvert \le D^*_n$ everywhere, $D_2 \le D^*_n$. The word "star" says that the boxes have one corner at $0$. Other volumes use the word discrepancy for colourings of sets, which is a different notion.

## One dimension

In $d = 1$ the boxes are the intervals $[0, a)$, and the star discrepancy has a closed form. Take the $n$ midpoints $(2i - 1)/(2n)$. An interval $[0, a)$ with $a$ slightly above a midpoint holds one point more than $na$ by about $1/2$, so $D^*_n = 1/(2n)$. The next result says that every other set does worse, by its largest distance from the midpoints.

::: proposition prop:qmcd-one-dimension (Star discrepancy in one dimension) {lean="none: not in Mathlib"}
Let $d = 1$, and let $x_{(1)} \le x_{(2)} \le \dots \le x_{(n)}$ be the points in increasing order. Then

$$ D^*_n = \frac{1}{2n} + \max_{1 \le i \le n} \Big\lvert x_{(i)} - \frac{2i - 1}{2n} \Big\rvert . $$
:::

::: proof
Let $M$ be the maximum on the right, so that $\frac{2i-1}{2n} - M \le x_{(i)} \le \frac{2i-1}{2n} + M$ for each $i$.

First, $\lvert \delta(a) \rvert \le \frac{1}{2n} + M$ for each $a \in [0, 1]$. Let $k = A([0, a))$, so $\delta(a) = k/n - a$. The points below $a$ are $x_{(1)}, \dots, x_{(k)}$, so $x_{(k)} < a$ if $k \ge 1$ and $a \le x_{(k+1)}$ if $k < n$. If $k \ge 1$, then $a > x_{(k)} \ge \frac{2k-1}{2n} - M$, so $\delta(a) < \frac{k}{n} - \frac{2k-1}{2n} + M = \frac{1}{2n} + M$. If $k = 0$, then $\delta(a) = -a \le 0$. If $k < n$, then $a \le x_{(k+1)} \le \frac{2k+1}{2n} + M$, so $-\delta(a) \le \frac{1}{2n} + M$. If $k = n$, then $-\delta(a) = a - 1 \le 0$.

Second, the bound is reached or approached. Let $i$ attain $M$. If $x_{(i)} = \frac{2i-1}{2n} + M$, take $a = x_{(i)}$. At most $i - 1$ points lie below $a$, so $\delta(a) \le \frac{i-1}{n} - \frac{2i-1}{2n} - M = -\frac{1}{2n} - M$. If $x_{(i)} = \frac{2i-1}{2n} - M$, take $a$ in $(x_{(i)}, 1]$. At least $i$ points lie below $a$, so $\delta(a) \ge \frac{i}{n} - a$, and this tends to $\frac{i}{n} - x_{(i)} = \frac{1}{2n} + M$ as $a$ decreases to $x_{(i)}$. In both cases $D^*_n \ge \frac{1}{2n} + M$.
:::

So $D^*_n \ge 1/(2n)$ for every set in one dimension, with equality only for the midpoints. A set of $n$ points can therefore never have a discrepancy below the order $1/n$. The question of the chapter is how close to $1/n$ we can come in $d$ dimensions.

## Discrepancy and convergence

We now ask what $D^*_n \to 0$ means for an infinite sequence $x_0, x_1, \dots$, where $D^*_n$ belongs to its first $n$ points. A sequence in $[0, 1)^d$ is called equidistributed when, for each $a \in [0, 1]^d$, the fraction of its first $n$ points in $[0, a)$ tends to $a_1 \cdots a_d$. The next result says that this holds exactly when $D^*_n \to 0$, and exactly when the rule converges for every continuous integrand.

::: proposition prop:qmcd-convergence (Discrepancy and convergence of the rule) {lean="none: not in Mathlib"}
For a sequence $x_0, x_1, \dots$ in $[0, 1)^d$, with $Q_n$ and $D^*_n$ formed from its first $n$ points, these three statements are equivalent:

1. $D^*_n \to 0$;
2. $Q_n(f) \to \int_{[0, 1]^d} f$ for every continuous $f$ on $[0, 1]^d$;
3. the sequence is equidistributed: $\delta_n(a) \to 0$ for each $a \in [0, 1]^d$.
:::

::: proof
1 implies 2. Each half-open box $B = \prod_j [b_j, c_j)$ with $0 \le b_j \le c_j \le 1$ has $\mathbb{1}_B(x) = \prod_j (\mathbb{1}_{[0, c_j)}(x_j) - \mathbb{1}_{[0, b_j)}(x_j))$. Multiply out: $\mathbb{1}_B$ is a sum of $2^d$ indicators of boxes $[0, e)$ with signs. Both $Q_n$ and the integral are linear, so the error of the rule on $\mathbb{1}_B$ is at most $2^d D^*_n$. Now let $f$ be continuous and $\varepsilon > 0$. The cube is compact, so $f$ is uniformly continuous, and there is an $m$ with $\lvert f(x) - f(y) \rvert \le \varepsilon$ when all $\lvert x_j - y_j \rvert \le 1/m$. Cut $[0, 1)^d$ into the $m^d$ boxes $B_k = \prod_j [k_j/m, (k_j + 1)/m)$, and let $s = \sum_k f(k/m) \mathbb{1}_{B_k}$. Then $\lvert f - s \rvert \le \varepsilon$ on $[0, 1)^d$, and

$$ \lvert Q_n(f) - \pi(f) \rvert \le 2\varepsilon + \sum_k \lvert f(k/m) \rvert \, \lvert Q_n(\mathbb{1}_{B_k}) - \pi(\mathbb{1}_{B_k}) \rvert \le 2\varepsilon + m^d \lVert f \rVert_\infty 2^d D^*_n . $$

So $\limsup_n \lvert Q_n(f) - \pi(f) \rvert \le 2\varepsilon$ for each $\varepsilon > 0$.

2 implies 3. Fix $a$ with all $a_j > 0$; if some $a_j = 0$, then $\delta_n(a) = 0$. For $\eta > 0$ let $g^+_j$ be $1$ on $[0, a_j]$, $0$ on $[a_j + \eta, 1]$ and linear between, and let $g^-_j$ be $1$ on $[0, a_j - \eta]$, $0$ on $[a_j, 1]$ and linear between. The products $g^\pm(x) = \prod_j g^\pm_j(x_j)$ are continuous, and $g^- \le \mathbb{1}_{[0, a)} \le g^+$. The one-variable integrals of $g^+_j$ and $g^-_j$ lie in $[0, 1]$ and differ by at most $2\eta$. For numbers $u_j, w_j$ in $[0, 1]$ we have $\lvert \prod u_j - \prod w_j \rvert \le \sum_j \lvert u_j - w_j \rvert$, so $\pi(g^+) - \pi(g^-) \le 2d\eta$. From $Q_n(g^-) \le Q_n(\mathbb{1}_{[0, a)}) \le Q_n(g^+)$ and statement 2, the limits superior and inferior of $A_n([0, a))/n$ lie within $2d\eta$ of $a_1 \cdots a_d$.

3 implies 1. Fix $m$. For $a \in [0, 1]^d$ let $a^-$ and $a^+$ have the coordinates $\lfloor m a_j \rfloor/m$ and $\lceil m a_j \rceil/m$. Then $[0, a^-) \subseteq [0, a) \subseteq [0, a^+)$, and the volumes of $[0, a^+)$ and $[0, a^-)$ differ by at most $d/m$ by the same product inequality. So $\delta_n(a) \le \delta_n(a^+) + d/m$ and $\delta_n(a) \ge \delta_n(a^-) - d/m$, and

$$ D^*_n \le \max_{g} \lvert \delta_n(g) \rvert + \frac{d}{m} , $$

where $g$ runs over the $(m + 1)^d$ points of the grid. A maximum of finitely many sequences that tend to $0$ tends to $0$, so $\limsup_n D^*_n \le d/m$ for each $m$.
:::

Weyl proved in 1916 that the sequence $\{k\alpha\}$, $k = 0, 1, \dots$, of fractional parts is equidistributed in $[0, 1)$ for each irrational $\alpha$ [@weyl1916]. The proposition gives no rate. The rest of the chapter is about the rate, and the inequality of @sec:qmcd-koksma turns a rate for $D^*_n$ into a rate for the error.

## A formula for the L² discrepancy

The star discrepancy is a supremum over a continuum of boxes. The supremum is attained, or approached, at corners whose coordinates are coordinates of points or $1$, because $A([0, a))$ changes only there. So a direct computation looks at about $n^d$ corners and counts $n$ points at each, about $n^{d+1}$ steps. The $L^2$ discrepancy is an integral, and Warnock's formula computes it with $d n^2$ operations.

::: proposition prop:qmcd-l2-formula (Warnock's formula) {lean="none: not in Mathlib"}
For points $x_i = (x_{i1}, \dots, x_{id})$,

$$ D_2^2 = \frac{1}{3^d} - \frac{2}{n} \sum_{i < n} \prod_{j \le d} \frac{1 - x_{ij}^2}{2} + \frac{1}{n^2} \sum_{i, k < n} \prod_{j \le d} \big( 1 - \max(x_{ij}, x_{kj}) \big) . $$
:::

::: proof
Write $\delta(a) = \frac{1}{n} \sum_i \mathbb{1}\{x_i < a\} - \prod_j a_j$, where $x_i < a$ means $x_{ij} < a_j$ for each $j$, so that $\mathbb{1}\{x_i < a\} = \prod_j \mathbb{1}\{x_{ij} < a_j\}$. Square, and integrate term by term. Each term is a product of functions of one coordinate each, so by Tonelli's theorem (@thm:fub-tonelli) its integral is the product of the one-variable integrals:

$$ \begin{aligned} &\int_0^1 a^2 \, da = \frac{1}{3}, \qquad \int_0^1 \mathbb{1}\{x_{ij} < a\} \, a \, da = \frac{1 - x_{ij}^2}{2}, \\ &\int_0^1 \mathbb{1}\{x_{ij} < a\} \mathbb{1}\{x_{kj} < a\} \, da = 1 - \max(x_{ij}, x_{kj}) . \end{aligned} $$

The square $(u - v)^2 = u^2 - 2uv + v^2$ then gives the three sums.
:::

For the 12 Halton points of @fig:qmcd-local-discrepancy the program gives $D^*_{12} = 0.25$ by the corner search and $D_2 = 0.0917$ by Warnock's formula. For one point $x$ in $d = 1$ the formula gives $D_2^2 = \frac{1}{3} - x + x^2$, which is smallest at $x = 1/2$.

::: pitfall pit:qmcd-l2-small (A small L² discrepancy can hide a bad box)
$D_2 \le D^*_n$, and the inequality can be far from equality. A set can have one box with a large local discrepancy that has little volume near it, so $D_2$ is small and $D^*_n$ is not. The bounds of @sec:qmcd-koksma use $D^*_n$; the lower bound of @sec:qmcd-lower uses $D_2$, and so it is also a lower bound for $D^*_n$.
:::

::: check chk:qmcd-discrepancy

1. Find $D^*_n$ of the $n$ points $0, 1/n, \dots, (n-1)/n$ in $[0, 1)$.
2. Why does the proof that statement 1 implies statement 2 need boxes $[b, c)$ and not only boxes $[0, a)$?
3. Compute $D_2$ of the single point $x = 0$ in $[0, 1)^d$ from Warnock's formula.
:::
