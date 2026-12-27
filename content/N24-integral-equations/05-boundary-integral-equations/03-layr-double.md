---
title: The double layer
---

In @sec:layr-opening the solution was an integral of dipoles over the edge. We now give this function a name and compute its limits at the curve.

Let $\varphi \in C(\Gamma)$. The **double layer potential** of $\varphi$ is the function
$$ D\varphi(x) = \int_\Gamma \frac{\partial \Phi(x - y)}{\partial n(y)} \, \varphi(y) \, ds(y) = \int_\Gamma \frac{(x - y) \cdot n(y)}{2\pi |x - y|^2} \, \varphi(y) \, ds(y) , \qquad x \notin \Gamma . $$ {#eq:layr-double}
We call $\varphi$ its density. The name comes from two layers of opposite charges at a very small distance from each other.

For fixed $y$ the kernel is harmonic in $x \ne y$. On a disc that has a positive distance from $\Gamma$, all its derivatives in $x$ are bounded, uniformly for $y \in \Gamma$. So we can differentiate under the integral (@thm:mct-parameter-derivative), and $D\varphi$ is harmonic in $\Omega$ and in $\Omega'$. Far away it is small. The kernel is at most $\frac{1}{2\pi |x - y|}$, and its derivatives in $x$ are of the order $|x - y|^{-2}$, so
$$ |D\varphi(x)| \le \frac{A}{|x|} , \qquad |\nabla D\varphi(x)| \le \frac{A}{|x|^2} \qquad \text{for large } |x| , $$ {#eq:layr-double-decay}
with a number $A$ that depends on $\varphi$.

## The kernel on the curve

If $x$ is on $\Gamma$, then numerator and denominator of the kernel both go to 0 as $y \to x$. For a curve of class $C^2$ the quotient has a limit.

::: lemma lem:layr-kernel (The kernel is continuous) {lean="none: the library has no closed curves of class C^2 with their normals and no layer potentials"}
For $x, y \in \Gamma$ let
$$ k(x, y) = \frac{(x - y) \cdot n(y)}{2\pi |x - y|^2} \quad (x \ne y) , \qquad k(x, x) = - \frac{\kappa(x)}{4\pi} . $$ {#eq:layr-kernel}
Then $k$ is continuous on $\Gamma \times \Gamma$.
:::

::: proof
Each pair of points of $\Gamma$ has parameters $t$ and $\tau$ with $|t - \tau| \le \pi$. Taylor's formula with the rest as an integral says that
$$ \gamma(t) = \gamma(\tau) + (t - \tau) \, \gamma'(\tau) + (t - \tau)^2 R(t, \tau) , \qquad R(t, \tau) = \int_0^1 (1 - \sigma) \, \gamma''(\tau + \sigma (t - \tau)) \, d\sigma . $$
We also write $\gamma(t) - \gamma(\tau) = (t - \tau) \, B(t, \tau)$ with $B(t, \tau) = \int_0^1 \gamma'(\tau + \sigma(t - \tau)) \, d\sigma$. The functions $R$ and $B$ are continuous in both variables together, since $\gamma''$ and $\gamma'$ are uniformly continuous. By part 1 of @lem:layr-tube $B(t, \tau) \ne 0$ for $|t - \tau| \le \pi$.

The scalar product of $\gamma'(\tau)$ with $n(\tau)$ is 0. So for $0 < |t - \tau| \le \pi$ the factor $(t - \tau)^2$ cancels, and
$$ k(\gamma(t), \gamma(\tau)) = \frac{R(t, \tau) \cdot n(\tau)}{2\pi \, |B(t, \tau)|^2} . $$ {#eq:layr-kernel-smooth}
The right side is continuous for $|t - \tau| \le \pi$, also at $t = \tau$. There $R = \frac12 \gamma''(t)$ and $B = \gamma'(t)$, so by @eq:layr-curvature its value is
$$ \frac{\gamma''(t) \cdot n(t)}{4\pi |\gamma'(t)|^2} = - \frac{\kappa(t)}{4\pi} . $$
:::

The proof needs the second derivative of $\gamma$ and no third one. It also shows more than a limit along the diagonal: $x$ and $y$ can move at the same time. In the program the diagonal of the matrix is the value $-\frac{\kappa}{4\pi}$, and not a value from a neighbor.

Let $K$ be the operator with this kernel,
$$ (K\varphi)(x) = \int_\Gamma k(x, y) \, \varphi(y) \, ds(y) , \qquad x \in \Gamma . $$ {#eq:layr-operator}
By part 1 of @lem:layr-tube the points of $\Gamma$ at a distance less than $\rho$ from $x$ form a set with a length of at most a constant times $\rho$. So $\Gamma$ with the length $ds$ is one of the spaces of @sec:fdet-alternative, with $d = 1$ in @eq:fdet-balls. By @thm:fdet-weak-compact $K$ is a compact operator on $C(\Gamma)$ and on $L^2(\Gamma)$. The middle case of @lem:layr-gauss is
$$ K 1 = - \tfrac12 . $$ {#eq:layr-operator-one}

## The jump

The three numbers $-1$, $-\frac12$ and $0$ of Gauss's lemma show what we have to expect. The potential $D1$ jumps at $\Gamma$, and the value on $\Gamma$ is the mean of the two limits. The next theorem says the same for each continuous density. Its idea is to subtract from $\varphi$ its value at the nearest point of $\Gamma$. The rest of the density is small where the kernel is large.

::: theorem thm:layr-double-jump (Jump of the double layer potential) {lean="none: the library has no layer potentials and no jump relations"}
Let $\varphi \in C(\Gamma)$. The function $D\varphi$ on $\Omega$ extends to a continuous function on $\Omega \cup \Gamma$, and $D\varphi$ on $\Omega'$ extends to a continuous function on $\Omega' \cup \Gamma$. The boundary values from inside and from outside are
$$ (D\varphi)^{\mathrm{in}} = K\varphi - \tfrac12 \varphi , \qquad (D\varphi)^{\mathrm{ex}} = K\varphi + \tfrac12 \varphi . $$ {#eq:layr-double-jump}
:::

::: proof
The plan: we bound the integral of the modulus of the kernel for all $x$ near $\Gamma$ by one number. Then we compare the point $x$ with the nearest point $x_0$ of $\Gamma$ for the density $\varphi - \varphi(x_0)$. In the end Gauss's lemma gives the part that belongs to the constant $\varphi(x_0)$.

*Step 1: a uniform bound.* Let $x \notin \Gamma$, let $x_0 \in \Gamma$ be a point with the least distance from $x$, and let $\delta = |x - x_0|$. For $y \in \Gamma$ let $r = |x_0 - y|$. By part 2 of @lem:layr-tube
$$ |(x - y) \cdot n(y)| \le |x - x_0| + |(x_0 - y) \cdot n(y)| \le \delta + C r^2 . $$
We have $|x - y| \ge \delta$, and $|x - y| \ge \frac r2$ by @eq:layr-near. So $5 |x - y|^2 \ge \delta^2 + r^2$, and since $5 < 2\pi$,
$$ \Big| \frac{\partial \Phi(x - y)}{\partial n(y)} \Big| \le \frac{\delta + C r^2}{\delta^2 + r^2} \le \frac{\delta}{\delta^2 + r^2} + C . $$ {#eq:layr-kernel-bound}
Let $t_0$ and $\tau$ be the parameters of $x_0$ and $y$ with $|\tau - t_0| \le \pi$. By part 1 of @lem:layr-tube $r \ge \frac1C |\tau - t_0|$, and $|\gamma'| \le C$. Hence
$$ \int_\Gamma \frac{\delta}{\delta^2 + r^2} \, ds(y) \le C \int_{-\infty}^\infty \frac{\delta}{\delta^2 + \tau^2/C^2} \, d\tau = \pi C^2 . $$
With $M = \pi C^2 + C |\Gamma|$ this gives
$$ \int_\Gamma \Big| \frac{\partial \Phi(x - y)}{\partial n(y)} \Big| \, ds(y) \le M \qquad \text{for all } x \in \mathbb{R}^2 . $$ {#eq:layr-kernel-integral}
For $x \in \Gamma$ it is true since then the kernel is at most $C$.

*Step 2: the comparison.* For $x \notin \Gamma$, with $x_0$ and $\delta$ as in step 1, let
$$ w(x) = \int_\Gamma \frac{\partial \Phi(x - y)}{\partial n(y)} \, \big( \varphi(y) - \varphi(x_0) \big) \, ds(y) , \qquad w_0(x_0) = \int_\Gamma k(x_0, y) \, \big( \varphi(y) - \varphi(x_0) \big) \, ds(y) . $$
We show that $w(x) - w_0(x_0)$ tends to 0 as $\delta \to 0$, uniformly in $x$. Let $\varepsilon > 0$. Since $\varphi$ is uniformly continuous, there is $\eta > 0$ with $|\varphi(y) - \varphi(x_0)| \le \varepsilon$ for $|y - x_0| < \eta$. By @eq:layr-kernel-integral this part of $\Gamma$ gives at most $M \varepsilon$ to each of the two integrals. Now let $|y - x_0| \ge \eta$. Then $|x - y| \ge \frac\eta2$ by @eq:layr-near. The function $\frac{(x - y) \cdot n(y)}{2\pi |x - y|^2}$ is uniformly continuous on the set of all $(x, y)$ with $y \in \Gamma$, $|x - y| \ge \frac\eta2$ and $x$ in a fixed large disc. So its values for $(x, y)$ and $(x_0, y)$ differ by at most $\varepsilon$ if $\delta$ is small. This part gives at most $2 \max |\varphi| \, |\Gamma| \, \varepsilon$ to the difference. Together $|w(x) - w_0(x_0)| \le (2M + 2 \max|\varphi| \, |\Gamma|) \, \varepsilon$ for all $x$ with small $\delta$.

*Step 3: the constant.* By @eq:layr-operator-one $w_0(x_0) = (K\varphi)(x_0) + \frac12 \varphi(x_0)$. For $x \in \Omega$ the integral of the kernel is $-1$, so $D\varphi(x) = w(x) - \varphi(x_0)$. For $x \in \Omega'$ it is 0, so $D\varphi(x) = w(x)$. Hence, uniformly as $\delta \to 0$,
$$ D\varphi(x) - \big( K\varphi - \tfrac12 \varphi \big)(x_0) \to 0 \quad (x \in \Omega) , \qquad D\varphi(x) - \big( K\varphi + \tfrac12 \varphi \big)(x_0) \to 0 \quad (x \in \Omega') . $$
Let $x$ tend to a point $z \in \Gamma$ in any way. Then $\delta \to 0$ and $x_0 \to z$. The functions $K\varphi \pm \frac12 \varphi$ are continuous on $\Gamma$. So $D\varphi(x)$ tends to their value at $z$, and the extended functions are continuous.
:::

So the outer limit minus the inner limit is $\varphi$, and their mean is $K\varphi$ (@fig:layr-double). The limits exist for each way in which $x$ tends to the curve. We say nothing about the normal derivative of $D\varphi$. It exists only for better densities, and we do not need it.

::: figure fig:layr-double {fig=n24-layr-double width=0.8}
The double layer potential on the ellipse of @sec:layr-opening for the density $\varphi(x) = 1 + \frac14 x_1$, on the line $x_2 = 0$. The function jumps at $x_1 = -2$ by $\varphi = \frac12$ and at $x_1 = 2$ by $\varphi = \frac32$. The two dots between the limits are the values of $K\varphi$.
:::

::: example ex:layr-disc-kernel (The disc)
Let $\Gamma$ be the circle of radius $r$ around 0, so $n(y) = \frac yr$. For $x, y \in \Gamma$ we have $(x - y) \cdot y = x \cdot y - r^2$ and $|x - y|^2 = 2(r^2 - x \cdot y)$. So the kernel is the constant
$$ k(x, y) = - \frac{1}{4\pi r} , $$ {#eq:layr-disc-kernel}
in agreement with $\kappa = \frac1r$ on the diagonal. The operator takes the mean of the density: $K\varphi = - \frac12 \bar\varphi$ with $\bar\varphi = \frac{1}{2\pi r} \int_\Gamma \varphi \, ds$. By the theorem the values of $D\varphi$ at the circle are $-\frac12 (\varphi + \bar\varphi)$ from inside and $\frac12 (\varphi - \bar\varphi)$ from outside. For $\varphi = 1$ these are the numbers $-1$ and 0 of Gauss's lemma.
:::

::: check chk:layr-double
1. At a point of $\Gamma$ the potential $D\varphi$ has the limit 1 from inside and the limit 3 from outside. What are $\varphi$ and $K\varphi$ there?
2. A part of $\Gamma$ is a straight segment. What is $k(x, y)$ if $x$ and $y$ are both on this segment?
3. In step 2 of the proof, why do we subtract $\varphi(x_0)$ and not $\varphi(y_0)$ for a fixed point $y_0$?
:::
