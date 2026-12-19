---
title: Polar coordinates and the sphere
---

In the plane, the map $P(r, \theta) = (r \cos\theta, r \sin\theta)$ is a $C^1$ diffeomorphism of $(0, \infty) \times (0, 2\pi)$ onto the plane without the half line $\{ (x, 0) : x \ge 0 \}$, and $\det DP(r, \theta) = r$. @fig:cvar-polar shows a cell and its image. The half line is a null set, so @thm:cvar-change-of-variables and Tonelli's theorem give
$$ \int_{\mathbb{R}^2} f \, dm = \int_0^\infty \int_0^{2\pi} f(r \cos\theta, r \sin\theta) \, d\theta \; r \, dr $$ {#eq:cvar-polar-plane}
for every measurable $f \ge 0$ and every integrable $f$ on $\mathbb{R}^2$. N2 proved this formula for continuous functions on regions between two polar curves (@thm:polar-integral), and the formula in spherical coordinates in $\mathbb{R}^3$ (@thm:spherical-integral). Here $f$ can be any measurable function, and the next theorem does the same in every dimension $n$.

::: figure fig:cvar-polar {fig=n6-cvar-polar width=0.9}
Left: a grid in the $(r, \theta)$ plane and the cell $W = [2, 2.5] \times [\frac{\pi}{4}, \frac{\pi}{3}]$, of area $0.5 \cdot \frac{\pi}{12} \approx 0.131$. Right: the images under $P(r, \theta) = (r \cos\theta, r \sin\theta)$. The sector $P(W)$ has the area $\frac{2.5^2 - 2^2}{2} \cdot \frac{\pi}{12} \approx 0.295$, which is the area of $W$ times the middle radius $2.25$.
:::

In $\mathbb{R}^n$ we use the unit sphere $S^{n-1} = \{ \xi \in \mathbb{R}^n : |\xi| = 1 \}$, with its Borel sets. We write $\omega_n = m(B(0, 1))$ for the [[unit-ball-volume|volume of the unit ball]], which N2 computed with a recursion (@thm:volume-ball). By @prop:omeas-jordan the Lebesgue measure of the ball is its Jordan content. Each $x \ne 0$ is $x = r\xi$ with $r = |x| > 0$ and $\xi = x / |x| \in S^{n-1}$. The cone over $A \subseteq S^{n-1}$ is $C_A = \{ r\xi : 0 < r < 1, \ \xi \in A \}$.

::: example ex:cvar-sector (Arcs and sectors)
In the plane, let $A$ be the arc of the unit circle with the angles in $(0, \theta)$, where $0 < \theta \le 2\pi$. Its length is $\theta$. The cone $C_A$ is the open sector of radius $1$ and angle $\theta$, and @eq:cvar-polar-plane gives $m(C_A) = \int_0^1 \theta \, r \, dr = \frac{\theta}{2}$. So the length of $A$ is $2 \, m(C_A)$.
:::

In $\mathbb{R}^n$ the factor $2$ becomes $n$, as N2 found with thin shells (@rem:cov-sphere-area).

::: definition def:cvar-surface-measure (Surface measure)
The **surface measure** on $S^{n-1}$ is $\sigma(A) = n \, m(C_A)$ for the Borel sets $A \subseteq S^{n-1}$.
:::

The map $x \mapsto (|x|, x / |x|)$ is continuous, so $C_A$ is a Borel set. Disjoint sets $A$ have disjoint cones, so $\sigma$ is a measure, and $\sigma(S^{n-1}) = n \, m(B(0, 1) \setminus \{0\}) = n \omega_n$. For $n = 2$, @ex:cvar-sector shows that $\sigma$ is the length of arcs.

The next theorem, **integration in polar coordinates**, splits an integral over $\mathbb{R}^n$ into an integral over the radius and an integral over the sphere.

::: theorem thm:cvar-polar (Integration in polar coordinates)
For every Borel function $f : \mathbb{R}^n \to [0, \infty]$,
$$ \int_{\mathbb{R}^n} f \, dm = \int_0^\infty \Big( \int_{S^{n-1}} f(r\xi) \, d\sigma(\xi) \Big) r^{n-1} \, dr . $$ {#eq:cvar-polar}
The same holds for every integrable Borel $f$. The measure $\sigma$ is invariant under rotations: $\sigma(R(A)) = \sigma(A)$ for every linear $R$ with $|Rx| = |x|$ for all $x$.
:::

::: proof
The plan has three steps. Write $m$ as an image measure on $(0, \infty) \times S^{n-1}$. Show that it equals a product measure, by a check on the sets $[a, b) \times A$ and the uniqueness of measures. Then apply Tonelli's theorem to the product.

Let $\Pi(x) = (|x|, x / |x|)$ on $\mathbb{R}^n \setminus \{0\}$, a homeomorphism onto $(0, \infty) \times S^{n-1}$ with the inverse $(r, \xi) \mapsto r\xi$. Let $\mathcal{A}$ be the product of the Borel σ-algebras of $(0, \infty)$ and $S^{n-1}$. Since $\Pi$ is continuous, the image measure $\mu = \Pi_* m$ is defined on $\mathcal{A}$ (@def:mfn-image). Let $\rho$ be the measure on $(0, \infty)$ with $\rho(I) = \int_I r^{n-1} \, dr$.

For $0 < a < b$ and a Borel set $A \subseteq S^{n-1}$, the set $\Pi^{-1}([a, b) \times A)$ is $b C_A \setminus a C_A$. By @prop:omeas-dilation,
$$ \mu([a, b) \times A) = (b^n - a^n) \, m(C_A) = \frac{b^n - a^n}{n} \, \sigma(A) = (\rho \otimes \sigma)([a, b) \times A) . $$
These sets form a π-system that generates $\mathcal{A}$, and the sets $[\frac1k, k) \times S^{n-1}$ have finite measure and increase to the whole space. By @prop:salg-sigma-finite-uniqueness, $\mu = \rho \otimes \sigma$.

Each coordinate $r \xi_i$ of the inverse map is a product of two $\mathcal{A}$-measurable functions, so by @prop:fub-borel-plane the function $F(r, \xi) = f(r\xi)$ is $\mathcal{A}$-measurable. The point $0$ is null, so by @prop:lint-translation and Tonelli's theorem
$$ \int_{\mathbb{R}^n} f \, dm = \int F \, d\mu = \int_0^\infty \int_{S^{n-1}} F(r, \xi) \, d\sigma(\xi) \, d\rho(r) , $$
which is @eq:cvar-polar by @prop:radn-chain-rule. For integrable $f$, use $f^+$ and $f^-$. Last, $R(C_A) = C_{R(A)}$, so $\sigma(R(A)) = \sigma(A)$ by @prop:cvar-rotation.
:::

::: definition def:cvar-radial (Radial function)
A function $f$ on $\mathbb{R}^n$ is **radial** when there is a function $f_0$ on $(0, \infty)$ with $f(x) = f_0(|x|)$ for all $x \ne 0$.
:::

For a radial Borel $f \ge 0$ the inner integral in @eq:cvar-polar is $f_0(r) \, \sigma(S^{n-1})$, so
$$ \int_{\mathbb{R}^n} f \, dm = n \omega_n \int_0^\infty f_0(r) \, r^{n-1} \, dr . $$ {#eq:cvar-radial}

::: proposition prop:cvar-power-integrable (Powers of $|x|$)
Let $a \in \mathbb{R}$. The function $|x|^{-a}$ is integrable on the unit ball $B(0, 1)$ if and only if $a < n$, and then its integral is $\frac{n \omega_n}{n - a}$. It is integrable on $\{ |x| > 1 \}$ if and only if $a > n$, and then its integral is $\frac{n \omega_n}{a - n}$.
:::

::: proof
By @eq:cvar-radial the integral over the ball is $n \omega_n \int_0^1 r^{n - 1 - a} \, dr$, which is finite exactly when $n - 1 - a > -1$. The integral over $\{ |x| > 1 \}$ is $n \omega_n \int_1^\infty r^{n - 1 - a} \, dr$, finite exactly when $n - 1 - a < -1$.
:::

So $|x|^{-1}$ is integrable near $0$ in the plane, but not on the line. The more room there is near $0$, the larger the singularity that it can hold.

::: check chk:cvar-polar
1. Use @eq:cvar-polar-plane to find the area of the disc of radius $R$.
2. For which $a$ is $|x|^{-a}$ integrable on all of $\mathbb{R}^n$?
3. Find $\sigma(A)$ for the half sphere $A = \{ \xi \in S^{n-1} : \xi_n > 0 \}$.
:::
