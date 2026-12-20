---
title: Exercises
---

::: exercise exr:tdsc-image-origin {level=1}
On $y^2 = x^3 - x$, take $e_1 = 0$, $e_2 = 1$, $e_3 = -1$. Compute $\delta(0, 0)$, $\delta(1, 0)$ and $\delta(-1, 0)$, and check that the three pairs multiply to $(1, 1)$.
:::

::: exercise exr:tdsc-divisors {level=1}
List the squarefree divisors of 2 and of 6, of either sign. If $d_1$ runs over the first list and $d_2$ over the second, how many candidates are there, and how many pass the test $d_1d_2 > 0$?
:::

::: exercise exr:tdsc-real-conic {level=1}
Is $2x^2 = -y^2 + 1$ soluble over $\mathbb{R}$? Over $\mathbb{Q}$? What about $2x^2 = -y^2 - 1$?
:::

::: exercise exr:tdsc-covering-x3-x {level=1}
Write down the covering $C_{1,2}$ of $y^2 = x^3 - x$, with $e_1 = 0$, $e_2 = 1$, $e_3 = -1$. Find a rational point on it with $v = 0$, and find its image on the curve.
:::

::: exercise exr:tdsc-lean-mod8 {level=1 lean=true}
In Lean, prove by `decide` that 3 is not a square modulo 8, as `∀ x : ZMod 8, x ^ 2 ≠ 3`. Prove also that every square modulo 8 is 0, 1 or 4, and that 2 is not a square modulo 8. Which steps of @sec:tdsc-local and @sec:tdsc-examples use these facts?
:::

::: exercise exr:tdsc-x3-4x-isogeny {level=2}
@prop:tdsc-n2-n3 finds the rank of $y^2 = x^3 - 4x$ by complete 2-descent. Find it again by 2-isogeny, as in @sec:tdsc-isogeny. Show that $\alpha$ hits all four classes $\pm 1$, $\pm 2$, and that $\bar{\alpha}$ on $y^2 = x^3 + 16x$ hits only 1.
:::

::: exercise exr:tdsc-x3-9x-isogeny {level=2}
Find the rank of $y^2 = x^3 - 9x$ by 2-isogeny. The partner curve is $y^2 = x^3 + 36x$; rule out its candidates 2, 3 and 6 by tests at 2 and 3.
:::

::: exercise exr:tdsc-grid-36 {level=2}
Take the grid of @fig:tdsc-grid for $y^2 = x^3 - 36x$. (a) How many of the 64 cells fail the real test? (b) Find integer points that hit $(2, 3)$, $(3, 6)$ and $(-2, -2)$. (c) Show that $(2, 1)$ is not hit, using the proof of @prop:tdsc-n6.
:::

::: exercise exr:tdsc-x3-5x {level=2}
Find the rank of $y^2 = x^3 + 5x$ by 2-isogeny. Show that $\alpha$ has image $\{1, 5\}$, find a point on the partner curve $y^2 = x^3 - 20x$ with $\bar{\alpha} = -1$, and rule out the class 2 by a test at 5.
:::

::: exercise exr:tdsc-n7 {level=2}
Check that $(25, 120)$ lies on $E_7 : y^2 = x^3 - 49x$, and compute its image under $\delta$. Show with @thm:tors-nagell-lutz that it has infinite order. What does this say about the number 7?
:::

::: exercise exr:tdsc-congruent-table {level=2 compute=true}
Run @alg:tdsc-rank on $E_n : y^2 = x^3 - n^2x$ for every squarefree $n \leq 50$, with search bound $B = 100$. List the $n$ with Selmer rank $s > 0$ and the $n$ where $f < s$. Raise the bound for the gaps, and say which gap no bound can close.
:::

::: exercise exr:tdsc-doubling {level=3}
Let $E$ be @eq:tdsc-full-two and $P = (x, y)$ with $y \neq 0$. Show that
$$ x(2P) - e_1 = \frac{\bigl((x - e_1)^2 - (e_1 - e_2)(e_1 - e_3)\bigr)^2}{4y^2} , $$
so that the first component of $\delta(2P)$ is 1, as @thm:tdsc-descent-hom predicts. Check the formula on $y^2 = x^3 - 36x$ at $P = (-3, 9)$.
:::

::: exercise exr:tdsc-rational-roots {level=3}
Let $E : y^2 = (x - e_1)(x - e_2)(x - e_3)$ with distinct rational $e_i$, not all integers. Choose an integer $c > 0$ with every $ce_i$ an integer. Show that $(x, y) \mapsto (c^2x, c^3y)$ maps $E(\mathbb{Q})$ onto the points of a curve with integer roots $c^2e_i$, and that it does not change $\delta$. Deduce that @thm:tdsc-image-finite and @thm:tdsc-rank-formula hold for $E$.
:::

::: exercise exr:tdsc-torsion-index {level=3}
Let $E$ be an elliptic curve over $\mathbb{Q}$ of rank $r$, and let $t$ be the number of points $P$ of $E(\mathbb{Q})$ with $2P = O$. Show that $|E(\mathbb{Q})/2E(\mathbb{Q})| = t \cdot 2^r$. For the curves of @sec:tdsc-isogeny with only one rational point of order 2, what does this give?
:::

::: exercise exr:tdsc-odd-classes {level=3}
Let $p$ be an odd prime and $c$ an integer that is not a square modulo $p$. (a) Show with @prop:tdsc-local-test that $\mathbb{Q}_p^\times/\mathbb{Q}_p^{\times 2}$ has exactly the four classes of 1, $c$, $p$ and $cp$. (b) Which of 10, 15, $-1$, $1/5$ and 6 are squares in $\mathbb{Q}_5$? (c) Show that $-1$ is a square in $\mathbb{Q}_p$ exactly when $p \equiv 1 \pmod 4$.
:::

::: exercise exr:tdsc-alpha-first {level=3}
On $E_n : y^2 = x^3 - n^2x$ the point $T_1 = (0, 0)$ plays the part of $T$ in @sec:tdsc-isogeny, with $a = 0$ and $b = -n^2$. Show that $\alpha(P)$ is the first component of $\delta(P)$ for every point $P$. Deduce that the image of $\alpha$ is the set of first components of the image of $\delta$, and check this for $n = 6$.
:::

::: exercise exr:tdsc-selmer-cubic-local {level=4 source=selmer1951}
Selmer's cubic $3x^3 + 4y^3 + 5z^3 = 0$ of @prop:tdsc-selmer-cubic is studied in [@selmer1951]. Find a point over $\mathbb{R}$, and points over $\mathbb{Q}_2$, $\mathbb{Q}_3$ and $\mathbb{Q}_5$. For $\mathbb{Q}_2$ take $x = y = 1$, for $\mathbb{Q}_5$ take $y = 1$ and $z = 0$, and for $\mathbb{Q}_3$ take $x = 0$, $z = 1$ and look for $y$ near 7.
:::

::: exercise exr:tdsc-quartic-model {level=4 source=birch1963}
Birch and Swinnerton-Dyer ran their descents by machine with coverings written as quartics $w^2 = g(M, N)$ [@birch1963]. Take the covering $C_{-3,-1}$ of $y^2 = x^3 - 36x$, with equations $v^2 - 3u^2 = 6t^2$ and $u^2 + w^2 = 2t^2$. (a) Parametrize the first conic by the lines through its point $(u, v, t) = (1, 3, 1)$. (b) Substitute into the second equation to get a quartic $w^2 = g(M, N)$. (c) Find two rational points on the quartic and their images on the curve.
:::
