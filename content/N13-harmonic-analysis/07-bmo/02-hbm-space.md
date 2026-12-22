---
title: The space
---

::: definition def:hbm-bmo (Bounded mean oscillation) {lean="none: Mathlib has no functions of bounded mean oscillation"}
For $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$ let
$$ \lVert f \rVert_{\mathrm{BMO}} = \sup_Q \frac{1}{|Q|} \int_Q |f - f_Q| \, dx , $$ {#eq:hbm-bmo}
where $Q$ runs through all cubes. If this number is finite, $f$ has **bounded mean oscillation**. The space of these functions is **BMO**, or $\mathrm{BMO}(\mathbb{R}^n)$. If $Q$ runs through the dyadic cubes only, we write $\lVert f \rVert_{\mathrm{BMO}_d}$.
:::

The number is a seminorm. It is $0$ for a constant. If it is $0$, then $f$ is constant almost everywhere on each cube, so $f$ is constant. Hence $\lVert \cdot \rVert_{\mathrm{BMO}}$ is a norm on the space of classes $f + \mathbb{C}$. We speak of functions in BMO, but two functions that differ by a constant are the same element.

The seminorm does not change under $f \mapsto f(\cdot - h)$ and $f \mapsto f(r \, \cdot)$, because these maps send cubes to cubes. For $f \in L^\infty$ the Cauchy-Schwarz inequality gives
$$ \frac{1}{|Q|} \int_Q |f - f_Q| \, dx \le \Big( \frac{1}{|Q|} \int_Q |f|^2 \, dx - |f_Q|^2 \Big)^{1/2} \le \lVert f \rVert_\infty . $$ {#eq:hbm-bounded}
So $L^\infty \subseteq \mathrm{BMO}$, and $\lVert f \rVert_{\mathrm{BMO}} \le \lVert f - c \rVert_\infty$ for each constant $c$.

## Other constants and other sets

We often know a good constant for a cube, but not the mean. This is enough.

::: proposition prop:hbm-equivalent (Equivalent seminorms) {lean="none: the comparison with any constant is new; Mathlib has no BMO"}
Let $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$.

1. For each cube $Q$ and each constant $c$
$$ \frac{1}{|Q|} \int_Q |f - f_Q| \, dx \le \frac{2}{|Q|} \int_Q |f - c| \, dx . $$ {#eq:hbm-any-constant}
2. Let $S = \sup_B \frac{1}{|B|} \int_B |f - f_B| \, dx$, where $B$ runs through all balls. There is $C$ that depends only on $n$ with $\frac1C S \le \lVert f \rVert_{\mathrm{BMO}} \le C S$.
3. If $Q \subseteq R$ are cubes, then $|f_Q - f_R| \le \frac{|R|}{|Q|} \lVert f \rVert_{\mathrm{BMO}}$. For $j \ge 1$
$$ |f_{2^j Q} - f_Q| \le 2^n j \, \lVert f \rVert_{\mathrm{BMO}} . $$ {#eq:hbm-drift}
:::

::: proof
*Part 1.* We have $|f - f_Q| \le |f - c| + |c - f_Q|$, and $|c - f_Q|$ is at most the mean of $|f - c|$. The same proof works for balls.

*Part 2.* A ball $B$ of radius $r$ lies in a cube $Q$ of side $2r$. The mean of $|f - f_Q|$ over $B$ is at most $\frac{|Q|}{|B|}$ times its mean over $Q$, and the quotient depends only on $n$. Now use part 1 for $B$ and $c = f_Q$. In the same way a cube $Q$ lies in a ball of radius $\frac12 \sqrt n \, \ell(Q)$.

*Part 3.* The number $|f_Q - f_R|$ is at most the mean of $|f - f_R|$ over $Q$. This is at most $\frac{|R|}{|Q|}$ times the mean over $R$. For the second claim add the $j$ inequalities for the pairs $2^{i-1} Q \subseteq 2^i Q$.
:::

So the mean can move when the cube grows, but only by a bounded amount for each doubling (@fig:hbm-chain). For $\log |x|$ and $Q = [-r, r]$ the mean moves by exactly $\log 2$ each time, so the factor $j$ in @eq:hbm-drift is necessary.

::: figure fig:hbm-chain {fig=n13-hbm-chain width=0.95}
Left: a square $Q$ with $2Q$ and $4Q$. Right: the means of $\log |x|$ over the squares $2^j Q$, where $Q$ has the side $1$ and the center $0$. They lie on a line with the slope $\log 2$.
:::

A sum with weights that decay turns the factor $j$ into a constant. We use the next lemma in most of the proofs of this chapter.

::: lemma lem:hbm-tail (Far cubes) {lean="none: new; Mathlib has no BMO"}
Let $f \in \mathrm{BMO}(\mathbb{R}^n)$, let $Q$ be a cube with center $z$, and let $\delta > 0$. There is $C$ that depends only on $n$ and $\delta$ with
$$ \int_{\mathbb{R}^n \setminus Q} \frac{|f(y) - f_Q|}{|y - z|^{n + \delta}} \, dy \le C \, \ell(Q)^{-\delta} \, \lVert f \rVert_{\mathrm{BMO}} . $$ {#eq:hbm-tail}
:::

::: proof
For $j \ge 0$ and $y \in 2^{j+1} Q \setminus 2^j Q$ we have $|y - z| \ge 2^{j-1} \ell(Q)$. By @eq:hbm-drift the integral of $|f - f_Q|$ over $2^{j+1} Q$ is at most $|2^{j+1} Q| \, (1 + 2^n (j + 1)) \, \lVert f \rVert_{\mathrm{BMO}}$. So the left side is at most
$$ \sum_{j=0}^\infty \big( 2^{j-1} \ell(Q) \big)^{-n-\delta} \, 2^{(j+1)n} \ell(Q)^n \, (1 + 2^n (j + 1)) \, \lVert f \rVert_{\mathrm{BMO}} = \ell(Q)^{-\delta} \, \lVert f \rVert_{\mathrm{BMO}} \sum_{j=0}^\infty 2^{2n + \delta - j \delta} (1 + 2^n (j + 1)) , $$
and the last series converges.
:::

For the cube $Q$ with the center $0$ and the side $1$ this shows that
$$ \int_{\mathbb{R}^n} \frac{|f(x)|}{(1 + |x|)^{n + \delta}} \, dx < \infty \qquad (f \in \mathrm{BMO}, \ \delta > 0) . $$ {#eq:hbm-growth}
In particular the Poisson integral of $f$ converges.

::: proposition prop:hbm-complete (Completeness) {lean="none: new; Mathlib has no BMO"}
With the norm $\lVert \cdot \rVert_{\mathrm{BMO}}$ the space of classes $f + \mathbb{C}$, $f \in \mathrm{BMO}(\mathbb{R}^n)$, is a Banach space.
:::

The proof is @exr:hbm-complete. One fixes the constants by the condition $f_{Q_0} = 0$ for one cube $Q_0$. Then @eq:hbm-drift shows that a Cauchy sequence in BMO is a Cauchy sequence in $L^1(R)$ for each cube $R$.

## Examples

::: example ex:hbm-log (The logarithm in all dimensions)
The function $\log |x|$ is in $\mathrm{BMO}(\mathbb{R}^n)$. As $\log |rx| = \log r + \log |x|$, it is enough to take cubes $Q$ with $\ell(Q) = 1$. Let $z$ be the center of $Q$. If $|z| \le 2 \sqrt n$, then $Q$ lies in the ball $|x| \le 3 \sqrt n$. By @eq:hbm-any-constant with $c = 0$ the mean oscillation is at most $2 \int_{|x| \le 3 \sqrt n} \big| \log |x| \big| \, dx < \infty$. If $|z| > 2 \sqrt n$, then $\big| |x| - |z| \big| \le \frac12 \sqrt n < \frac14 |z|$ for $x \in Q$. So $\log |x|$ differs from $\log |z|$ by at most $\log \frac43$, and the mean oscillation is at most $2 \log \frac43$.
:::

On the line the seminorm of $\log |x|$ is larger than the value $\frac2e$ of the intervals $(0, r)$. Numerically the largest mean oscillation is $0.9306$, for intervals such as $(-0.1374, 1)$.

New functions come from old ones by maps that do not increase distances. Let $\varphi \colon \mathbb{C} \to \mathbb{C}$ satisfy $|\varphi(s) - \varphi(t)| \le L |s - t|$. By @eq:hbm-any-constant with $c = \varphi(f_Q)$
$$ \lVert \varphi \circ f \rVert_{\mathrm{BMO}} \le 2L \, \lVert f \rVert_{\mathrm{BMO}} . $$ {#eq:hbm-lipschitz}
So $|f|$ is in BMO, and for real $f$ the cuts $f_N = \max(-N, \min(f, N))$ are in BMO with one bound for all $N$. A cut in the variable $x$ is different.

::: pitfall
A product of $f \in \mathrm{BMO}$ with an indicator function can fail to be in BMO. Let $f(x) = \log x$ for $x > 0$ and $f(x) = 0$ for $x \le 0$, and let $L = \log \frac1r \ge 1$. Over $[-r, r]$ the mean of $f$ is $m = -\frac{1 + L}{2}$. The points with $f > m$ are those of $[-r, 0]$, up to a null set, since $\log x < -L \le m$ on $(0, r)$. So the mean oscillation is
$$ \frac{1}{2r} \int_{-r}^r |f - m| \, dx = \frac{2}{2r} \int_{-r}^0 (0 - m) \, dx = \frac{1 + \log \frac1r}{2} , $$ {#eq:hbm-cut}
and it has no bound (@fig:hbm-cut). Near $0$ the function $\log |x|$ is large on both sides of $0$, and the cut destroys this balance.
:::

::: figure fig:hbm-cut {fig=n13-hbm-cut width=0.95}
The mean oscillation over $[-r, r]$ against $\log \frac1r$, for $1_{\{x > 0\}} \log x$ and for $\log |x|$. The first grows with the slope $\frac12$. The second is $\frac2e$ for each $r$.
:::

::: check chk:hbm-space
1. Let $f \in \mathrm{BMO}$ with $\lVert f \rVert_{\mathrm{BMO}} = 1$. How far apart can the means over $Q$ and over $8Q$ be, by @eq:hbm-drift?
2. Why does @eq:hbm-any-constant show that the mean is at most a factor $2$ worse than the best constant?
3. Is $1_{\{x > 0\}} \log x$ in the space with the seminorm $\lVert \cdot \rVert_{\mathrm{BMO}_d}$?
:::
