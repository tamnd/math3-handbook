---
title: The single layer
---

The second function in Green's representation has the kernel $\Phi(x - y)$ and no derivative. For $\psi \in C(\Gamma)$ the **single layer potential** is
$$ S_0\psi(x) = \int_\Gamma \Phi(x - y) \, \psi(y) \, ds(y) = \frac{1}{2\pi} \int_\Gamma \log \frac{1}{|x - y|} \, \psi(y) \, ds(y) , \qquad x \in \mathbb{R}^2 . $$ {#eq:layr-single}
It is the potential of charges on $\Gamma$ with the density $\psi$ per unit of length, and $\int_\Gamma \psi \, ds$ is the total charge. For $x \in \Gamma$ the integral converges absolutely, since a logarithm is integrable. We write $S_0\psi$ for the function in the plane and also for its restriction to $\Gamma$.

The potential itself is continuous across $\Gamma$. Its normal derivative jumps. The mean of the two limits of the normal derivative contains the operator
$$ (K'\psi)(x) = \int_\Gamma \frac{\partial \Phi(x - y)}{\partial n(x)} \, \psi(y) \, ds(y) = \int_\Gamma \frac{(y - x) \cdot n(x)}{2\pi |x - y|^2} \, \psi(y) \, ds(y) , \qquad x \in \Gamma . $$ {#eq:layr-adjoint}
Its kernel is $k(y, x)$, so $K'$ is the operator $K^{\mathsf T}$ of @def:fdet-weak. It is compact on $C(\Gamma)$ and on $L^2(\Gamma)$, and by @eq:fdet-transpose
$$ \int_\Gamma (K\varphi) \, \psi \, ds = \int_\Gamma \varphi \, (K'\psi) \, ds \qquad \text{for } \varphi, \psi \in C(\Gamma) . $$ {#eq:layr-pairing}
There is no complex conjugate in this formula. With $\varphi = 1$ and $K1 = -\frac12$ it gives a formula that we use often:
$$ \int_\Gamma K'\psi \, ds = - \frac12 \int_\Gamma \psi \, ds . $$ {#eq:layr-adjoint-charge}

::: theorem thm:layr-single-jump (The single layer potential and its normal derivative) {lean="none: the library has no layer potentials and no jump relations"}
Let $\psi \in C(\Gamma)$.

1. $S_0\psi$ is continuous in the plane and harmonic in $\Omega$ and in $\Omega'$. The operator $S_0$ on $C(\Gamma)$ is compact.
2. As $|x| \to \infty$,
$$ S_0\psi(x) = - \frac{1}{2\pi} \Big( \int_\Gamma \psi \, ds \Big) \log |x| + O \Big( \frac{1}{|x|} \Big) , \qquad \nabla S_0\psi(x) = - \frac{1}{2\pi} \Big( \int_\Gamma \psi \, ds \Big) \frac{x}{|x|^2} + O \Big( \frac{1}{|x|^2} \Big) . $$ {#eq:layr-single-infinity}
3. $S_0\psi$ has normal derivatives from inside and from outside in the sense of @def:layr-normal-derivative, and
$$ \partial_n^{\mathrm{in}} S_0\psi = K'\psi + \tfrac12 \psi , \qquad \partial_n^{\mathrm{ex}} S_0\psi = K'\psi - \tfrac12 \psi . $$ {#eq:layr-single-jump}
:::

::: proof
*Part 1.* For $\delta > 0$ let $\Phi_\delta(x) = \frac{1}{2\pi} \log \frac{1}{\max(|x|, \delta)}$. This function is continuous in the plane, and so is $\int_\Gamma \Phi_\delta(x - y) \, \psi(y) \, ds(y)$ as a function of $x$. We show that it converges uniformly to $S_0\psi$ as $\delta \to 0$. Let $x_0$ be a point of $\Gamma$ with the least distance from $x$, and let $t_0$ and $\tau$ be the parameters of $x_0$ and $y$ with $|\tau - t_0| \le \pi$. By @eq:layr-near and part 1 of @lem:layr-tube $|x - y| \ge \frac12 |x_0 - y| \ge \frac{|\tau - t_0|}{2C}$. The difference of $\Phi$ and $\Phi_\delta$ at $x - y$ is not 0 only if $|x - y| < \delta$, and then $|\tau - t_0| < 2C\delta$. So
$$ \int_\Gamma |\Phi - \Phi_\delta|(x - y) \, ds(y) \le \frac{C}{2\pi} \int_{-2C\delta}^{2C\delta} \log \frac{2C\delta}{|\tau|} \, d\tau = \frac{2C^2 \delta}{\pi} , $$
which tends to 0. This proves that the integral converges and that $S_0\psi$ is continuous. Off $\Gamma$ it is harmonic for the same reason as $D\varphi$. The kernel $\Phi(x - y)$ on $\Gamma$ has a weak singularity, since a logarithm is smaller than each negative power. So $S_0$ is compact on $C(\Gamma)$ by @thm:fdet-weak-compact.

*Part 2.* Let $|y| \le \rho$ for all $y \in \Gamma$, and let $|x| \ge 2\rho$. Then $|x - \sigma y| \ge \frac12 |x|$ for $0 \le \sigma \le 1$. So $\Phi(x - y) - \Phi(x) = - \int_0^1 y \cdot \nabla \Phi(x - \sigma y) \, d\sigma$ has a modulus of at most $\frac{\rho}{\pi |x|}$. The second derivatives of $\Phi$ at $z$ are at most $\frac{1}{2\pi |z|^2}$ in each pair of directions, so $|\nabla \Phi(x - y) - \nabla \Phi(x)| \le \frac{2\rho}{\pi |x|^2}$. We multiply by $\psi(y)$ and integrate.

*Part 3.* The idea is to compare the normal derivative with the double layer potential of the same density, whose limits we know. Let $x_0 \in \Gamma$ and $x = x_0 + s \, n(x_0)$ with $0 < |s| < \varepsilon_0$. By part 4 of @lem:layr-tube $x_0$ is the nearest point of $\Gamma$. The kernel of $D\psi$ is $- \nabla \Phi(x - y) \cdot n(y)$ by @eq:layr-dipole. So
$$ n(x_0) \cdot \nabla S_0\psi(x) + D\psi(x) = \int_\Gamma \nabla \Phi(x - y) \cdot \big( n(x_0) - n(y) \big) \, \psi(y) \, ds(y) . $$ {#eq:layr-single-compare}
The kernel on the right is bounded. Indeed $|\nabla \Phi(x - y)| = \frac{1}{2\pi |x - y|} \le \frac{1}{\pi |x_0 - y|}$ by @eq:layr-near, and $|n(x_0) - n(y)| \le C |x_0 - y|$. For $x = x_0$ the right side is $(K'\psi)(x_0) + (K\psi)(x_0)$. We show that the right side tends to this value as $s \to 0$, uniformly in $x_0$. Points $y$ with $|y - x_0| < \eta$ give at most $\frac C\pi \max |\psi|$ times the length of this part of $\Gamma$, both for $x$ and for $x_0$. This is small for small $\eta$. For $|y - x_0| \ge \eta$ we have $|x - y| \ge \frac\eta2$, and the kernel at $x$ tends to the kernel at $x_0$ uniformly, as in step 2 of the last proof.

By @thm:layr-double-jump $D\psi(x)$ tends to $(K\psi \mp \frac12 \psi)(x_0)$, uniformly in $x_0$, with the sign $-$ for $s < 0$ and $+$ for $s > 0$. So $n(x_0) \cdot \nabla S_0\psi(x)$ tends uniformly to $K'\psi + K\psi - (K\psi \mp \frac12 \psi) = K'\psi \pm \frac12 \psi$, with $+$ from inside and $-$ from outside.
:::

The four limits together are the **jump relations**.

| | from inside | from outside | outside minus inside |
| --- | --- | --- | --- |
| $D\varphi$ | $K\varphi - \frac12 \varphi$ | $K\varphi + \frac12 \varphi$ | $\varphi$ |
| $S_0\psi$ | $S_0\psi$ | $S_0\psi$ | $0$ |
| $\partial_n S_0\psi$ | $K'\psi + \frac12 \psi$ | $K'\psi - \frac12 \psi$ | $-\psi$ |

The last entry is a law of physics: the flux through a layer of charge changes by the charge. @fig:layr-single shows the last two rows for one density.

::: figure fig:layr-single {fig=n24-layr-single width=0.98}
The single layer potential on the ellipse with the half axes 2 and 1 for the density $\psi(x) = 1 + \frac14 x_1$, on the line $x_2 = 0$. Left: $S_0\psi$ is continuous and has two corners. Right: its derivative in the direction of $x_1$. It falls at $x_1 = -2$ by $\psi = \frac12$ and at $x_1 = 2$ by $\psi = \frac32$.
:::

## Green's identity from one side

The gradient of $S_0\psi$ need not extend continuously to $\Gamma$ if $\psi$ is only continuous. The normal derivative in the sense of @def:layr-normal-derivative is enough for the next identities, because we can prove them on parallel curves first.

::: lemma lem:layr-parallel (Green's identity on parallel curves) {lean="none: the library has no Green formula for a region bounded by a closed curve"}
1. Let $v$ be harmonic in $\Omega$ with the normal derivative $\partial_n^{\mathrm{in}} v$. Then
$$ \int_\Omega |\nabla v|^2 \, dx = \int_\Gamma \bar v \; \partial_n^{\mathrm{in}} v \, ds , \qquad \int_\Gamma \partial_n^{\mathrm{in}} v \, ds = 0 . $$ {#eq:layr-energy-inside}
2. Let $v$ be harmonic in $\Omega'$ with the normal derivative $\partial_n^{\mathrm{ex}} v$, and let $|v(x)| \le \frac{A}{|x|}$ and $|\nabla v(x)| \le \frac{A}{|x|^2}$ for large $|x|$. Then
$$ \int_{\Omega'} |\nabla v|^2 \, dx = - \int_\Gamma \bar v \; \partial_n^{\mathrm{ex}} v \, ds , \qquad \int_\Gamma \partial_n^{\mathrm{ex}} v \, ds = 0 . $$ {#eq:layr-energy-outside}
:::

::: proof
*Part 1.* The second formula is in @thm:layr-representation. For the first one we use the field $G = \bar v \, \nabla v$. Its divergence is $\nabla \bar v \cdot \nabla v + \bar v \, \Delta v = |\nabla v|^2$. By @eq:layr-flux with $s < 0$
$$ \int_{\Omega_s} |\nabla v|^2 \, dx = \int_\Gamma \bar v(y + s \, n(y)) \; n(y) \cdot \nabla v(y + s \, n(y)) \, (1 + s\kappa(y)) \, ds(y) . $$
Let $s$ increase to 0. The right side converges to the integral in the lemma, since all factors converge uniformly. The sets $\Omega_s$ grow, and their union is $\Omega$. By @thm:mct-monotone the left side tends to $\int_\Omega |\nabla v|^2 \, dx$, which is therefore finite.

*Part 2.* Let $s > 0$, and let $R$ be so large that $\Gamma$ and $\Gamma_s$ are inside the circle $|x| = R$. Between $\Gamma_s$ and the circle we use @prop:green-flux-form. The normal $n$ on $\Gamma_s$ points into this region, so
$$ \int_{|x| < R , \, x \notin \Omega_s} |\nabla v|^2 \, dx = \int_{|x| = R} \bar v \, \nabla v \cdot \frac xR \, ds - \int_\Gamma \bar v(y + s \, n(y)) \; n(y) \cdot \nabla v(y + s \, n(y)) \, (1 + s\kappa(y)) \, ds(y) . $$
The integral over the circle is at most $2\pi R \cdot \frac{A}{R} \cdot \frac{A}{R^2}$, and it tends to 0 as $R \to \infty$. Then we let $s$ decrease to 0. For the second formula we take the field $\nabla v$, whose flux through the circle is at most $2\pi R \cdot \frac{A}{R^2}$.
:::

The first consequence is about functions with no flow through $\Gamma$. If $\partial_n^{\mathrm{in}} v = 0$, then $\nabla v = 0$ in $\Omega$. Since $\Omega$ is connected, $v$ is constant there. If $\partial_n^{\mathrm{ex}} v = 0$ in part 2, then $v$ is constant in the connected set $\Omega'$. The constant is 0, because $v$ tends to 0 at infinity.

Now let $v = S_0\psi$. By @eq:layr-single-infinity it satisfies the assumption of part 2 if the total charge $\int_\Gamma \psi \, ds$ is 0. With @eq:layr-single-jump the two identities are
$$ \int_\Omega |\nabla v|^2 \, dx = \int_\Gamma \bar v \, \big( K'\psi + \tfrac12 \psi \big) \, ds , \qquad \int_{\Omega'} |\nabla v|^2 \, dx = \int_\Gamma \bar v \, \big( \tfrac12 \psi - K'\psi \big) \, ds \quad \text{if } \int_\Gamma \psi \, ds = 0 . $$ {#eq:layr-energy-single}

::: example ex:layr-single-circle (A charge on the unit circle)
Let $\Gamma$ be the unit circle and $\psi(\theta) = \cos \theta$. The kernel of $K'$ is the constant $-\frac{1}{4\pi}$ by @ex:layr-disc-kernel, and the total charge is 0. So $K'\psi = 0$, and the two normal derivatives are $\frac12 \cos\theta$ and $-\frac12 \cos\theta$.

In polar coordinates the harmonic function $\frac12 r \cos \theta$ has the same normal derivative from inside. So $S_0\psi - \frac12 r \cos\theta$ is constant for $r < 1$. At $r = 0$ it is $-\frac{1}{2\pi} \int \log 1 \cdot \psi \, ds = 0$. Outside, $\frac{\cos\theta}{2r}$ has the right normal derivative and tends to 0. So
$$ S_0\psi = \tfrac12 \, r \cos \theta \quad (r \le 1) , \qquad S_0\psi = \frac{\cos \theta}{2r} \quad (r \ge 1) . $$
On the circle $S_0 \cos\theta = \frac12 \cos\theta$. The energy is $\int_0^{2\pi} \frac12 \cos^2\theta \, d\theta = \frac\pi2$ by @eq:layr-energy-single, one half of it inside and one half outside.
:::

::: check chk:layr-single
1. Let $\Gamma$ be the unit circle and $\psi = 1$. Then $S_0\psi = 0$ inside and $S_0\psi = - \log|x|$ outside. Check the two formulas for the normal derivative.
2. The function $v(x) = \log|x|$ is harmonic outside the unit circle, and it is 0 on the circle. Compute both sides of the first formula in @eq:layr-energy-outside. Why is this no contradiction?
3. Two different densities $\psi$ and $\chi$ have potentials $S_0\psi$ and $S_0\chi$ that are equal in $\Omega$ and in $\Omega'$. Is this possible?
:::
