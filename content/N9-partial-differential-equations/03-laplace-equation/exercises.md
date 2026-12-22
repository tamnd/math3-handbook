---
title: Exercises
---

::: exercise exr:plp-which {level=1}
Which of these functions are harmonic? Compute each Laplacian.

1. $x^3 - 3xy^2$ on $\mathbb{R}^2$.
2. $e^{2x} \sin y$ on $\mathbb{R}^2$.
3. $x^2 + y^2 - 2z^2$ on $\mathbb{R}^3$.
4. $|x|^{-2}$ on $\mathbb{R}^4 \setminus \{0\}$.
5. $|x|^{-1}$ on $\mathbb{R}^2 \setminus \{0\}$.
:::

::: exercise exr:plp-constant {level=1}
Find the constant $a$ for which $x^2 + y^2 + az^2$ is harmonic on $\mathbb{R}^3$. For which $a$ is it subharmonic?
:::

::: exercise exr:plp-mean {level=1}
Find the mean of $x^2 + 3y$ over the unit sphere of $\mathbb{R}^3$, without an integral. Then find its mean over the sphere with center $(1, 2, 0)$ and radius $2$.
:::

::: exercise exr:plp-max-disc {level=1}
Find the maximum and the minimum of $x^2 - y^2$ on the closed unit disc, and all points where they are attained.
:::

::: exercise exr:plp-radial {level=2}
Prove @prop:plp-radial.

1. Derive @eq:plp-radial-laplacian.
2. Compute $\frac{d}{dr} \big( r^{n-1} \varphi'(r) \big)$, and find all $\varphi$.
:::

::: exercise exr:plp-square-harmonic {level=2}
Let $u$ and $u^2$ be harmonic on a connected open set $U$. Show that $u$ is constant. What is true if $U$ is not connected?
:::

::: exercise exr:plp-ball-source {level=2}
Let $-\Delta u = 1$ on the unit ball of $\mathbb{R}^n$ and $u = 0$ on the boundary, with $u$ continuous on the closed ball. Use @prop:plp-bound to bound $u$ from above and below. Then find $u$.
:::

::: exercise exr:plp-gradient-subharmonic {level=2}
Let $u$ be harmonic on $U$. Show that $|\nabla u|^2$ is subharmonic. On a connected $U$, where can $|\nabla u|$ have a maximum, if $u$ is not affine?
:::

::: exercise exr:plp-positive {level=2}
Let $u$ be harmonic on $\mathbb{R}^n$ with $u > 0$. Show that $u$ is constant. Deduce that a harmonic function on $\mathbb{R}^n$ with an upper bound is constant.
:::

::: exercise exr:plp-gradient {level=3}
Prove the bound $|\nabla u(x)| \le \frac{n}{r} \max_{\partial B(x, r)} |u|$ of @prop:plp-gradient by the divergence theorem.

1. For a unit vector $e$, apply the mean value property to $e \cdot \nabla u$, and turn the integral over the ball into one over the sphere.
2. Keep the factor $|e \cdot \nu|$, and find the better constant $\frac{3}{2r}$ for $n = 3$.
:::

::: exercise exr:plp-polynomial {level=3}
Let $u$ be harmonic on $\mathbb{R}^n$ with $|u(x)| \le C(1 + |x|)^k$ for all $x$ and an integer $k \ge 0$. Show that $u$ is a polynomial of degree at most $k$.
:::

::: exercise exr:plp-removable {level=3}
Let $n \ge 2$, and let $u$ be harmonic and bounded for $0 < |x| < R$. Show that $u$ extends to a harmonic function on $B(0, R)$. You may use that the Dirichlet problem in a ball has a solution for continuous data (N5 for $n = 2$, Chapter 4 for all $n$).

1. Let $0 < \rho < R$, and let $h$ solve the problem in $B(0, \rho)$ with $h = u$ on the sphere. Compare $u - h$ with a small multiple of a radial harmonic function that is $0$ for $|x| = \rho$.
2. Where does the proof use that $u$ is bounded? Which weaker condition is enough for $n \ge 3$?
:::

::: exercise exr:plp-exterior {level=3}
Let $E = \{ x \in \mathbb{R}^n : |x| > 1 \}$.

1. Find a harmonic function on $E$ that is continuous on $\bar E$, is $0$ for $|x| = 1$ and is not $0$ everywhere, for each $n \ge 2$.
2. Let $n \ge 3$. Show that for given values on $|x| = 1$ there is at most one solution with $u(x) \to 0$ as $|x| \to \infty$.
3. Let $n = 2$. Show that there is at most one bounded solution.
:::

::: exercise exr:plp-corner {level=3}
Let $Q = (0, 1)^2$ and $u(x, y) = -xy$.

1. Show that $u$ is harmonic, has its maximum over $\bar Q$ at the corner $0$, with $u < u(0)$ in $Q$, and that all directional derivatives at $0$ are $0$.
2. Show that no open ball in $Q$ has $0$ on its boundary.
3. Let $S$ be the sector $0 < r < 1$, $0 < \theta < \alpha$ in polar coordinates, with $\alpha < \pi$. Find a harmonic function on $S$ that shows the same failure at $0$.
:::

::: exercise exr:plp-harnack-1887 {level=4 source=harnack1887}
In his book of 1887 on the logarithmic potential Harnack proved his inequality in the plane. Let $u$ be harmonic for $|z| < R$, and write $q(r) = \frac{R + r}{R - r}$.

1. Let $u \ge 0$. Use the Poisson formula of N5 (@thm:harm-poisson-formula) to show that $\frac{1}{q(r)} u(0) \le u(z) \le q(r) u(0)$ for $|z| = r < R$.
2. Let $m \le u \le M$ for $|z| < R$. Apply part 1 to $M - u$ and $u - m$, and show that
$$ \max_{|z| \le r} u - \min_{|z| \le r} u \le \frac{2r}{R + r} (M - m) . $$
3. Let $u$ be harmonic on $\mathbb{R}^2$, and let $\omega(R)$ be the difference between its supremum and its infimum for $|z| < R$. Show that $u$ is constant if $\omega(R)/R$ does not stay above a positive number as $R \to \infty$.
:::

::: exercise exr:plp-hopf-1952 {level=4 source=hopf1952}
Hopf's paper of 1952 treats equations with variable coefficients. Let $Lu = \sum_{i,j} a_{ij} u_{x_i x_j} + \sum_i b_i u_{x_i}$ with functions $a_{ij} = a_{ji}$ and $b_i$ on $U$. Suppose that there are constants $0 < \lambda \le \Lambda$ and $\beta \ge 0$ with $\lambda |\xi|^2 \le \sum a_{ij}(x) \xi_i \xi_j \le \Lambda |\xi|^2$ and $|b(x)| \le \beta$ for all $x \in U$ and $\xi \in \mathbb{R}^n$.

1. Show that $Lw > 0$ on $U$ excludes a local maximum of $w$ in $U$.
2. For the function $v$ of @eq:plp-barrier find an $\alpha$ with $Lv > 0$ for $\frac{R}{2} < |x| < R$. Deduce @thm:plp-hopf with $Lu \ge 0$ in place of $\Delta u \ge 0$.
3. Let $U$ be connected, $u$ of class $C^2$ with $Lu \ge 0$, and let $u$ have its maximum over $U$ at a point of $U$. Show that $u$ is constant. This proof uses no mean values.
:::

::: exercise exr:plp-best-factor {level=2 compute=true}
Use @alg:plp-relax for the square with one hot side, with the tolerance $10^{-10}$. For $N = 8, 16, 32$ try the factors $\omega = 1.00, 1.01, \dots, 1.99$, and find the one with the fewest sweeps. How do the best factor and the number of sweeps change with $N$? Compare $\frac{2}{\omega} - 1$ with $\sin \frac{\pi}{N}$.
:::

::: exercise exr:plp-lean-add {level=1 lean=true}
In Lean with Mathlib, prove that the sum of two functions harmonic on a set $U \subseteq \mathbb{R}^3$ is harmonic on $U$. Use `InnerProductSpace.HarmonicOnNhd.add`.
:::

## Talk about it

- Three proofs of the maximum principle appear in this chapter: with means, with $\varepsilon |x|^2$, and with Hopf's ring. Which of them would survive for $\Delta u + u_{x_1} = 0$, or for $\Delta u + u = 0$?
- A map shows the mean temperature of each region. Can the true temperature be harmonic, if one region is hotter than all its neighbors? What could the map tell about heat sources?
- Teach the mean value property to someone who knows only averages. Start with the grid of @sec:plp-discrete and $N = 2$.
- Project: change the program so that the square has a hole held at temperature $1$. Check the discrete maximum principle, and find how the best factor changes.
