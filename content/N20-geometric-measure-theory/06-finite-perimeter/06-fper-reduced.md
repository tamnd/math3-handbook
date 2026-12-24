---
title: The reduced boundary
---

The measure $D1_E$ knows where the boundary of $E$ is. At which points does the boundary have a direction? @fig:fper-reduced shows three points on the boundary of a set and a small disc around each. We take the mean of the outer normal over the boundary in the disc. If the normals agree nearly, the mean has nearly the length $1$. If they do not agree, a part of them cancels.

::: figure fig:fper-reduced {fig=n20-fper-reduced width=0.95}
Small discs at a smooth point, at a corner of $90°$ and at the cusp of $\{ |y| < x^2, \ x > 0 \}$. The arrow is the mean of the outer normals over the part of the boundary in the disc. Its length tends to $1$, to $\frac{\sqrt2}{2}$ and to $0$ for small discs.
:::

In this section $E$ has locally finite perimeter in the open set $U$.

::: definition def:fper-reduced-boundary (Reduced boundary)
The **reduced boundary** $\partial^*E$ of $E$ in $U$ is the set of all $x \in U$ with $|D1_E|(\overline{B}(x, r)) > 0$ for all small $r > 0$ for which the limit
$$ \nu_E(x) = \lim_{r \to 0} \frac{-D1_E(\overline{B}(x, r))}{|D1_E|(\overline{B}(x, r))} $$ {#eq:fper-normal-limit}
exists and has the length $1$. The vector $\nu_E(x)$ is the *outer normal* of $E$ at $x$.
:::

We already have a function $\nu_E$ from the polar form, which is defined only almost everywhere for $|D1_E|$. The next result says that the two agree there. From now on @eq:fper-normal-limit fixes the values of $\nu_E$ on $\partial^*E$.

::: proposition prop:fper-reduced-full (Almost every point)
The set $\partial^*E$ is a Borel set, and $\nu_E \colon \partial^*E \to S^{n-1}$ is a Borel function. We have $|D1_E|(U \setminus \partial^*E) = 0$, and @eq:fper-normal-limit gives the function of the polar form at $|D1_E|$-almost every point. For each $x \in \partial^*E$
$$ \lim_{r \to 0} \frac{1}{|D1_E|(\overline{B}(x, r))} \int_{\overline{B}(x, r)} |\nu_E(y) - \nu_E(x)|^2 \, d|D1_E|(y) = 0 . $$ {#eq:fper-excess}
:::

::: proof
Let $\nu$ be the function of the polar form. By @cor:hcov-lebesgue-points $|D1_E|$-almost every $x$ is a Lebesgue point of $\nu$. At such a point the quotient in @eq:fper-normal-limit is the mean of $\nu$ over $\overline{B}(x, r)$, and it tends to $\nu(x)$, which has the length $1$. This proves the second statement.

*Borel sets.* Let $\mu$ be a Radon measure on $U$. For fixed $r$ the function $x \mapsto \mu(\overline{B}(x, r))$ is upper semicontinuous where $\overline{B}(x, r) \subset U$: if $x_j \to x$, then the points that lie in infinitely many of the balls $\overline{B}(x_j, r)$ lie in $\overline{B}(x, r)$. The components of $D1_E$ are differences of two Radon measures. So the quotient in @eq:fper-normal-limit is a Borel function of $x$ for each $r$. As a function of $r$ it is continuous from the right. So the limit for $r \to 0$ exists if and only if it exists for rational $r$, and it is the same. Hence the set where the limit exists is a Borel set, and the limit is a Borel function.

*The last formula.* We have $|\nu(y) - \nu_E(x)|^2 = 2 - 2 \nu(y) \cdot \nu_E(x)$. Take the mean over $\overline{B}(x, r)$. The right side tends to $2 - 2|\nu_E(x)|^2 = 0$.
:::

::: example ex:fper-corner (Corners and cusps)
*A square.* Let $Q = (0, 1)^2$. Inside a side the normal is constant, so these points belong to $\partial^*Q$. In a small disc at the corner $0$ there are two pieces of the boundary of the same length, with the normals $(-1, 0)$ and $(0, -1)$. The mean is $(-\frac12, -\frac12)$. Its length is $\frac{\sqrt2}{2} = 0.7071$ for each small $r$, so $0 \notin \partial^*Q$. The reduced boundary is the boundary without the four corners.

*A cusp.* Let $E = \{ (x, y) : 0 < x < 1, \ |y| < x^2 \}$. At the points $(x, \pm x^2)$ the outer normal is $\frac{(-2x, \pm 1)}{\sqrt{1 + 4x^2}}$ and the element of length is $\sqrt{1 + 4x^2} \, dx$. The part of the boundary in $\overline{B}(0, r)$ is given by $0 \le x \le \rho$ for a number $\rho \le r$. So the mean of the normals is
$$ \frac{\int_0^\rho (-4x, 0) \, dx}{2 \int_0^\rho \sqrt{1 + 4x^2} \, dx} , \qquad \text{with the length at most } \frac{2\rho^2}{2\rho} = \rho \to 0 . $$
The two sides have nearly opposite normals. Both corners and cusps are points of the topological boundary that the reduced boundary leaves out.
:::

## Cutting with a ball

We want to compare the perimeter of $E$ in a small ball with the measure of $E$ there. For this we cut $E$ with the ball. The new set has the old boundary in the ball and a part of the sphere.

::: lemma lem:fper-cut (The perimeter of $E \cap B(x, r)$)
Let $n \ge 2$, $\overline{B}(x, R) \subset U$, and let $E$ be a Borel set. For almost every $r \in (0, R)$ the following holds for all $X \in C^1(U; \mathbb{R}^n)$, with $B_r = B(x, r)$:
$$ \int_{E \cap B_r} \operatorname{div} X \, dy = \int_{B_r} X \cdot \nu_E \, d|D1_E| + \int_{E \cap \partial B_r} X \cdot \frac{y - x}{r} \, d\mathcal{H}^{n-1}(y) . $$ {#eq:fper-cut}
For these $r$ we have $P(E \cap B_r) = P(E; B_r) + \mathcal{H}^{n-1}(E \cap \partial B_r)$.
:::

::: proof
Let $x = 0$. For a continuous field $X$ on $\overline{B}(0, R)$ and $0 < \rho < R$ let $G_X(\rho) = \int_{E \cap \partial B_\rho} X \cdot \frac y\rho \, d\mathcal{H}^{n-1}$. By @cor:arco-coarea-change with the function $|y|$ this is a measurable and bounded function of $\rho$.

*The null set of radii.* Let $\mathcal{P}$ be the countable set of the fields whose components are polynomials with rational coefficients. We use the radii $r$ with
$$ \lim_{\delta \to 0} \frac1\delta \int_{r - \delta}^r G_X(\rho) \, d\rho = G_X(r) $$ {#eq:fper-good-radius}
for all $X \in \mathcal{P}$. By @thm:ldiff-lebesgue-differentiation almost every $r$ has this property. By the theorem of Stone and Weierstrass (@thm:sw-stone-weierstrass) each continuous field on $\overline{B}(0, R)$ is a uniform limit of fields of $\mathcal{P}$. Since $|G_X - G_Y| \le n \omega_n R^{n-1} \sup |X - Y|$, @eq:fper-good-radius holds for all continuous $X$ at these $r$.

*The formula.* Let $\eta_\delta(y) = 1$ for $|y| \le r - \delta$, $\eta_\delta(y) = 0$ for $|y| \ge r$, and linear in $|y|$ between. The field $\eta_\delta X$ is Lipschitz with compact support in $U$. So @eq:fper-normal and polar coordinates give
$$ \int_E \eta_\delta \operatorname{div} X \, dy - \frac1\delta \int_{r - \delta}^r G_X(\rho) \, d\rho = \int \eta_\delta \, X \cdot \nu_E \, d|D1_E| . $$
Let $\delta \to 0$. Then $\eta_\delta \to 1_{B_r}$ at every point, and @eq:fper-cut follows by dominated convergence.

So $-D1_{E \cap B_r}$ is the sum of the measures $\nu_E |D1_E| \llcorner B_r$ and $\frac yr \mathcal{H}^{n-1} \llcorner (E \cap \partial B_r)$. They live on disjoint sets, so the total variations add.
:::

If we change $E$ on a null set, then $\mathcal{H}^{n-1}(E \cap \partial B_r)$ does not change for almost every $r$, by polar coordinates.

::: lemma lem:fper-density (Density bounds)
Let $n \ge 2$. There is a constant $c > 0$ that depends only on $n$ with the following property. For each $x \in \partial^*E$ there is an $r_0 > 0$ such that for all $r \in (0, r_0)$
$$ |E \cap B(x, r)| \ge c \, r^n , \qquad |B(x, r) \setminus E| \ge c \, r^n , $$ {#eq:fper-volume-density}
$$ c \, r^{n-1} \le P(E; B(x, r)) \le 2 n \omega_n \, r^{n-1} . $$ {#eq:fper-area-density}
:::

::: proof
Let $B_r = B(x, r)$, $\nu = \nu_E(x)$ and $m(r) = |E \cap B_r|$. By @eq:fper-normal-limit there is an $r_0$ with $B_{r_0} \Subset U$ and
$$ -\nu \cdot D1_E(\overline{B_r}) \ge \tfrac12 |D1_E|(\overline{B_r}) \qquad \text{for } 0 < r < r_0 . $$ {#eq:fper-half}

*The upper bound.* The measure $|D1_E|(\partial B_r)$ is $0$ for all $r$ up to countably many. Let $r < r_0$ be such a radius for which also @lem:fper-cut holds. Use @eq:fper-cut with the constant field $X = \nu$, whose divergence is $0$. By @eq:fper-half
$$ \tfrac12 P(E; B_r) \le \int_{B_r} \nu \cdot \nu_E \, d|D1_E| = - \int_{E \cap \partial B_r} \nu \cdot \frac{y - x}{r} \, d\mathcal{H}^{n-1} \le \mathcal{H}^{n-1}(E \cap \partial B_r) . $$ {#eq:fper-sphere-bound}
The right side is at most $n \omega_n r^{n-1}$. This gives the upper bound in @eq:fper-area-density for almost every $r$. Both sides are continuous from the left in $r$, so it holds for every $r < r_0$.

*The volume.* By polar coordinates $m$ is absolutely continuous with $m'(r) = \mathcal{H}^{n-1}(E \cap \partial B_r)$ for almost every $r$. By @lem:fper-cut and @eq:fper-sphere-bound $P(E \cap B_r) \le 3 m'(r)$. The inequality @eq:fper-isoperimetric for $E \cap B_r$ gives
$$ m(r)^{(n-1)/n} \le \frac{3}{2 \sqrt n} \, m'(r) \qquad \text{for almost every } r \in (0, r_0) . $$ {#eq:fper-ode}
Moreover $m(r) > 0$ for each $r > 0$, since otherwise $D1_E = 0$ in $B_r$. So $m^{1/n}$ is absolutely continuous on compact subintervals of $(0, r_0)$, with the derivative $\frac1n m^{1/n - 1} m' \ge \frac{2}{3 \sqrt n}$. We integrate from $0$ and get $m(r) \ge \big( \frac{2r}{3 \sqrt n} \big)^n$.

The set $U \setminus E$ has the normal $-\nu$ at $x$, and $x \in \partial^*(U \setminus E)$. So the same bound holds for $|B_r \setminus E|$.

*The lower bound.* By @thm:fper-relative $C(n) P(E; B_r) \ge \big( \frac{2r}{3 \sqrt n} \big)^{n-1}$.
:::

The radius $r_0$ depends on the point. Take the set $E$ with the cusp of @ex:fper-corner and its boundary point $x = (d, d^2)$ with a small $d > 0$. For $r \le d$ we have $|E \cap B(x, r)| \le 2r \cdot 2 (d + r)^2 \le 16 d^2 r$. This is less than $c \, r^2$ for $r > \frac{16 d^2}{c}$. So $r_0$ is at most $\frac{16 d^2}{c}$, much less than the distance $d$ to the cusp. At the cusp $0$ itself $|E \cap B(0, r)| \le \frac23 r^3$, and no $r_0 > 0$ works.

By @prop:fper-line a point of $\partial^*E$ for $n = 1$ is an end point of an interval of $E$. There $|E \cap B(x, r)| = r$ and $P(E; B(x, r)) = 1$ for small $r$.

::: check chk:fper-reduced
1. Find the length of the mean normal at the corner of a polygon with the interior angle $\beta$.
2. Is a point $x$ with $|E \Delta B(x, 1)| = 0$ in the reduced boundary?
3. Where does the proof of @lem:fper-density use that $x$ is in the reduced boundary, and not only in the support of $|D1_E|$?
:::
