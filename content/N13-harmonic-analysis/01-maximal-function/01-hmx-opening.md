---
title: The largest mean
---

For $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$ the [[hardy-littlewood-maximal-function|maximal function]] of N6 is
$$ Mf(x) = \sup_{r > 0} \frac{1}{|B_r(x)|} \int_{B_r(x)} |f(y)| \, dy . $$ {#eq:hmx-centred}
Its balls have their center at $x$. If the ball may have $x$ at any place inside, we get the uncentred maximal function
$$ \widetilde{M}f(x) = \sup_{B \ni x} \frac{1}{|B|} \int_{B} |f(y)| \, dy , $$ {#eq:hmx-uncentred}
where $B$ runs through the open balls that hold $x$. The second supremum is over more balls, so $Mf \le \widetilde{M}f$. In the other direction, a ball $B$ of radius $r$ that holds $x$ lies in $B_{2r}(x)$, whose measure is $2^n |B|$. So
$$ Mf(x) \le \widetilde{M}f(x) \le 2^n Mf(x) . $$ {#eq:hmx-two-means}

## The block

Let $n = 1$ and $f = 1_{[0, 1]}$. Let $x > 1$. The interval $(x - r, x + r)$ meets the block for $r > x - 1$. For $x - 1 < r \le x$ the mean is
$$ \frac{1 - (x - r)}{2r} = \frac12 - \frac{x - 1}{2r} , $$
and this grows with $r$. For $r \ge x$ the mean is $\frac{1}{2r}$, and this falls. So $r = x$ is the best radius, and $Mf(x) = \frac{1}{2x}$. For $0 < x < 1$ a short interval lies in the block, so $Mf(x) = 1$. By symmetry $Mf(x) = Mf(1 - x)$.

Let $\alpha < \frac12$. For $x > 1$ we have $Mf(x) > \alpha$ exactly if $x < \frac{1}{2\alpha}$. With the symmetric part, the set $\{Mf > \alpha\}$ is the interval from $1 - \frac{1}{2\alpha}$ to $\frac{1}{2\alpha}$, and
$$ |\{Mf > \alpha\}| = \frac1\alpha - 1 \qquad \Big( 0 < \alpha < \frac12 \Big) . $$ {#eq:hmx-block-centred}

For the uncentred function and $x > 1$, an interval that holds $x$ and has a part $s \le 1$ of its length in the block is longer than $x - 1 + s$. The quotient $\frac{s}{x - 1 + s}$ grows with $s$, so the supremum is $\frac1x$. The intervals $(0, x + \varepsilon)$ come near to it. So $\widetilde{M}f(x) = \frac1x$ for $x > 1$, and
$$ |\{\widetilde{M}f > \alpha\}| = \frac2\alpha - 1 \qquad (0 < \alpha < 1) . $$ {#eq:hmx-block-uncentred}
At $\alpha = \frac14$ the two lengths are $3$ and $7$, as in @fig:hmx-opening.

## What the block shows

The norm of the block in $L^1$ is $1$. So @eq:hmx-block-centred and @eq:hmx-block-uncentred say that a [[weak-type-inequality|weak type inequality]] $|\{Mf > \alpha\}| \le \frac{C}{\alpha} \lVert f \rVert_1$ needs $C \ge 1$ for centred intervals, and $C \ge 2$ for all intervals. We prove in this chapter that $2$ is enough for all intervals. For centred intervals the best constant is known too, and it is a strange number: @exr:hmx-melas.

The function $Mf$ of the block falls like $\frac{1}{2x}$, so its integral is infinite. By @prop:ldiff-maximal-not-integrable this happens for each $f \ne 0$. So the weak bound cannot become a bound of the integral, and $M$ maps $L^1$ out of $L^1$.

Three questions lead through the chapter.

1. *Which means?* Balls, cubes and dyadic cubes give comparable maximal functions (Sections 1.2 and 1.4). Rectangles of all shapes do not (Section 1.7), but averages with a decreasing kernel do (Section 1.8).
2. *Which measure?* The proof of N6 uses that a ball of radius $3r$ has at most $3^n$ times the measure of the ball of radius $r$. A general measure does not have this property. Dyadic cubes do not need it (Section 1.2), and centred balls do not need it either (Section 1.5). For uncentred balls the bound fails.
3. *What is left at $p = 1$?* The weak bound remains, and Section 1.3 gives it a space. Section 1.6 finds the functions whose maximal function is integrable on a ball.

::: pitfall
The two functions $Mf$ and $\widetilde{M}f$ are comparable by @eq:hmx-two-means only because Lebesgue measure gives the ball $B_{2r}$ the measure $2^n |B_r|$. For another measure the uncentred function can be much larger, and Section 1.5 has an example.
:::

::: check chk:hmx-opening
1. Find $Mf(x)$ and $\widetilde{M}f(x)$ at $x = 5$ for $f = 1_{[0, 1]}$.
2. Let $f = 1_{[0, 1]}$. For which $x$ is $Mf(x) = f(x)$?
3. Let $g(x) = f(rx)$ with $r > 0$. Express $Mg$ by $Mf$. What does the weak bound for $f$ say for $g$?
:::
