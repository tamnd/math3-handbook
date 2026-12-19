---
title: Lebesgue's differentiation theorem
---

By @eq:ldiff-average-error, the averages converge at $x$ when the mean of $|f(y) - f(x)|$ over small balls tends to $0$. Such points have a name.

::: definition def:ldiff-lebesgue-point (Lebesgue point)
Let $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$. A point $x$ is a **Lebesgue point** of $f$ if
$$ \lim_{r \to 0} \frac{1}{m(B(x, r))} \int_{B(x, r)} |f(y) - f(x)| \, dy = 0 . $$ {#eq:ldiff-lebesgue-point}
:::

Each point of continuity of $f$ is a Lebesgue point, by @eq:ldiff-average-error, and at a Lebesgue point $A_r f(x) \to f(x)$. For $f = \mathbf{1}_{[0, 1]}$ the mean of $|f(y) - f(0)|$ over $B(0, r)$ is $\frac12$, so $0$ is not a Lebesgue point.

::: theorem thm:ldiff-lebesgue-differentiation (Lebesgue's differentiation theorem)
Let $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$. Then almost every point of $\mathbb{R}^n$ is a Lebesgue point of $f$. In particular
$$ \lim_{r \to 0} \frac{1}{m(B(x, r))} \int_{B(x, r)} f \, dm = f(x) \qquad \text{for almost every } x . $$ {#eq:ldiff-differentiation}
:::

This is **Lebesgue's differentiation theorem**. The idea of the proof is in @fig:ldiff-proof. Write $f = g + h$, with $g$ continuous and $\lVert h \rVert_1$ small. The function $g$ causes no trouble. The function $h$ can be large only on a set of small measure, and the maximal inequality says the same of its averages.

::: figure fig:ldiff-proof {fig=n6-ldiff-proof width=0.95}
Left: a step function $f$ with eight steps on $[0, 1]$ (ink), and a continuous $g$ with $\lVert f - g \rVert_1 \approx 0.046$ (accent), which is linear on short intervals at the jumps. Right: $|h| = |f - g|$ (ink) and $Mh$ (accent). The points where $Mh > \alpha$ for $\alpha = 0.2$ form the thick segments, of total length about $0.08$, below the bound $3 \lVert h \rVert_1 / \alpha = 0.69$. Outside them the averages of $f$ stay close to those of $g$.
:::

::: proof
For $x \in \mathbb{R}^n$ let
$$ \Omega f(x) = \limsup_{r \to 0} \frac{1}{m(B(x, r))} \int_{B(x, r)} |f(y) - f(x)| \, dy , $$
so that $x$ is a Lebesgue point when $\Omega f(x) = 0$. For $|x| < N$ and $r < 1$ the ball $B(x, r)$ lies in $B(0, N + 1)$, so $\Omega f = \Omega (f \mathbf{1}_{B(0, N+1)})$ on $B(0, N)$. A countable union of null sets is null, so it is enough to prove the theorem for each $f \mathbf{1}_{B(0, N+1)}$, which is in $L^1(\mathbb{R}^n)$. So let $f \in L^1(\mathbb{R}^n)$.

Let $\varepsilon > 0$. By @thm:lsp-dense there is a continuous $g$ with compact support and $\lVert f - g \rVert_1 < \varepsilon$. Put $h = f - g$. By @eq:ldiff-average-error, $\Omega g = 0$ everywhere. Since $|f(y) - f(x)| \le |g(y) - g(x)| + |h(y)| + |h(x)|$,
$$ \Omega f(x) \le \Omega g(x) + Mh(x) + |h(x)| = Mh(x) + |h(x)| . $$
Let $\alpha > 0$. If $\Omega f(x) > 2\alpha$, then $Mh(x) > \alpha$ or $|h(x)| > \alpha$. By @thm:ldiff-maximal-inequality and @prop:lint-markov, the set $\{ \Omega f > 2\alpha \}$ lies in a measurable set of measure at most
$$ \frac{3^n}{\alpha} \lVert h \rVert_1 + \frac{1}{\alpha} \lVert h \rVert_1 < \frac{(3^n + 1) \varepsilon}{\alpha} . $$
This holds for each $\varepsilon > 0$, so $\{ \Omega f > 2\alpha \}$ is a null set, and it is Lebesgue measurable. The union of these sets for $\alpha = 1, \frac12, \frac13, \dots$ is the null set $\{ \Omega f > 0 \}$. The limit @eq:ldiff-differentiation holds at each Lebesgue point, by @eq:ldiff-average-error.
:::

The averages do not change when $f$ changes on a null set, but the value $f(x)$ in @eq:ldiff-lebesgue-point does. Two functions equal almost everywhere have the same Lebesgue points up to a null set. The theorem also gives $|f| \le Mf$ almost everywhere. On $\mathbb{R}$ it is the statement of @rem:riem-milestone.

For an indicator function the theorem says something about sets.

::: definition def:ldiff-density-point (Point of density)
Let $E \subseteq \mathbb{R}^n$ be measurable. A point $x$ is a **point of density** of $E$ if
$$ \lim_{r \to 0} \frac{m(E \cap B(x, r))}{m(B(x, r))} = 1 . $$
:::

::: theorem thm:ldiff-density (Lebesgue's density theorem)
Let $E \subseteq \mathbb{R}^n$ be measurable. Then almost every point of $E$ is a point of density of $E$, and at almost every point $x \notin E$ the ratio $m(E \cap B(x, r)) / m(B(x, r))$ tends to $0$.
:::

::: proof
The function $\mathbf{1}_E$ is locally integrable, and $A_r \mathbf{1}_E(x)$ is the ratio. Apply @thm:ldiff-lebesgue-differentiation.
:::

So a measurable set can not be spread out evenly. No set $E \subseteq \mathbb{R}$ has $m(E \cap I) = \frac12 m(I)$ for every interval $I$ (@exr:ldiff-half-density). The fat Cantor set $S$ of @ex:omeas-fat-cantor-intervals contains no interval, but almost all its points are points of density. At a boundary point the ratio may tend to a number between $0$ and $1$, as @fig:ldiff-density shows.

::: figure fig:ldiff-density {fig=n6-ldiff-density width=0.95}
Left: an equilateral triangle $E$, with discs of radius $r = 0.15$ around an inner point, a point on a side, a corner and an outer point. Right: the ratio $m(E \cap B(x, r)) / m(B(x, r))$ against $r$ for these four points, each in the colour of its point. As $r \to 0$ it tends to $1$, $\frac12$, $\frac16$ and $0$. The corner has the angle $\frac{\pi}{3}$, a sixth of the full angle.
:::

::: check chk:ldiff-theorem
1. Find the Lebesgue points of $f = \mathbf{1}_{[0, 1]}$ on $\mathbb{R}$.
2. Let $f = \mathbf{1}_{\mathbb{Q}}$. Is $0$ a Lebesgue point of $f$? Of the function $0$, which is equal to $f$ almost everywhere?
3. Where does the proof use that $g$ is continuous, and where that $\lVert h \rVert_1$ is small?
:::
