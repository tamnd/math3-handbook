---
title: Solutions
---

## Check yourself

::: answer chk:layr-opening
1. The two parameters are 0 and $\pi$, and $\cos(t_i + t_j)$ is 1 for $i = j$ and $-1$ for $i \ne j$. So the system is $-\frac12 \varphi_0 - \frac12 \varphi_0 - \frac18 \varphi_1 = 1$ and the same with $\varphi_0$ and $\varphi_1$ exchanged. By symmetry $\varphi_0 = \varphi_1 = -\frac89$. For $x = 0$ and $y = (\pm 2, 0)$ the kernel times $|\gamma'|$ is $\frac{-2}{2\pi \cdot 4} = -\frac{1}{4\pi}$, and the weight is $\pi$. So $u(0) = 2 \cdot \big( -\frac14 \big) \cdot \big( -\frac89 \big) = \frac49$. The right value is 1.
2. The kernel of Poisson with $\rho = \frac13$ is $\frac{1 - \rho^2}{1 - 2\rho \cos\theta + \rho^2} = \frac{4}{5 - 3\cos\theta}$, and its integral over a period is $2\pi$. So the integral here is $\frac{2\pi}{4} = \frac\pi2$. For a constant $\varphi$ the equation is $-\frac12 \varphi - \frac1\pi \cdot \frac\pi2 \, \varphi = 1$, so $\varphi = -1$.
3. The sign is the sign of $(x - y) \cdot n(y)$. It is positive for all $x$ on the outer side of the tangent line at $y$. Inside the circle and at all other points of the circle the kernel is negative.
:::

::: answer chk:layr-green
1. On the unit circle $n(y) = y$, so $\partial_n u = y_1$ and $u = y_1$. At $x = 0$ we have $\Phi(-y) = 0$ and $\frac{\partial\Phi(x - y)}{\partial n(y)} = \frac{(0 - y) \cdot y}{2\pi} = -\frac{1}{2\pi}$. The left side is $\frac{1}{2\pi} \int_\Gamma y_1 \, ds = 0$, and $u(0) = 0$.
2. No. By @thm:layr-representation $\int_\Gamma \partial_n u \, ds = 0$. In words: if heat flows out through each point of the edge, then the region cannot keep its temperature.
3. The value is $-\frac{\alpha}{2\pi}$, because the curve is seen from $x$ under the angle $\alpha$.
:::

::: answer chk:layr-double
1. The jump is $\varphi = 3 - 1 = 2$, and $K\varphi$ is the mean $\frac{1 + 3}{2} = 2$.
2. The vector $x - y$ is orthogonal to $n(y)$, so $k(x, y) = 0$. On the diagonal the value is 0 too, since $\kappa = 0$.
3. For $x$ near $x_0$ the kernel is large at points $y$ near $x_0$. There $\varphi(y) - \varphi(x_0)$ is small, so the product stays under control. The difference $\varphi(y) - \varphi(y_0)$ is not small near $x_0$.
:::

::: answer chk:layr-single
1. Here $K'1 = -\frac12$. From inside $K'1 + \frac12 = 0$, the derivative of 0. From outside $K'1 - \frac12 = -1$, and the derivative of $-\log r$ at $r = 1$ is $-1$.
2. The left side is $\int_1^\infty \frac{1}{r^2} \, 2\pi r \, dr = \infty$. The right side is 0, because $v = 0$ on the circle. The lemma asks for $|v(x)| \le \frac{A}{|x|}$, and $\log|x|$ does not satisfy this. The integral over the large circle, $2\pi \log R$, does not tend to 0.
3. No. The difference of the two normal derivatives, from inside minus from outside, is $\psi$ for the first potential and $\chi$ for the second one. So $\psi = \chi$.
:::

::: answer chk:layr-dirichlet
1. Since $K1 = -\frac12$, the constant $\varphi = -c$ satisfies $(K - \frac12)\varphi = \frac12 c + \frac12 c = c$. Then $u = D\varphi = -c \cdot (-1) = c$ by Gauss's lemma.
2. The mean of $f$ is 0, so $\varphi = -2f = -2\cos 2\theta$.
3. The kernel $k$ is real. So the imaginary part of $\varphi$ is a solution of $(K - \frac12)\eta = 0$, and it is 0 by the theorem. In the same way the complex conjugate of $\varphi$ solves the same equation.
:::

::: answer chk:layr-neumann
1. On the unit circle $K' \cos\theta = 0$. So $\psi = 2\cos\theta$, and by @ex:layr-single-circle $S_0\psi = r\cos\theta = x_1$ inside. All solutions are $x_1 + c$.
2. The function $1 + \frac{\cos\theta}{r}$ is bounded and harmonic for $r > 1$ and has the boundary values $f$. Its limit is 1. This is the mean of $f$, because $\psi_0 = \frac{1}{2\pi}$ on the unit circle.
3. Since $K'1 = -\frac12$, the solution is $\psi = -1$. Outside $S_0\psi = \log|x|$, and its normal derivative is 1. It is not bounded, as $\int_\Gamma g \, ds = 2\pi \ne 0$.
:::

::: answer chk:layr-capacity
1. $c(\Gamma) = e^{-2\pi \cdot .1} = e^{-.6283} = .5335$. Since $V \ne 0$, there is no such density by part 4 of @thm:layr-equilibrium.
2. The limit is $\int_\Gamma f \psi_0 \, ds$, a mean of $f$ with a positive weight. So it is in $[1, 3]$. It is 1 only for $f = 1$ and 3 only for $f = 3$, since $\psi_0 > 0$ everywhere. All values between are possible, for example for constants.
3. For $c(\Gamma) \ne 1$ we have $V \ne 0$, and $\psi = \frac{\psi_0}{V}$ has the potential 1 on $\Gamma$. Its total charge is $\frac1V$.
:::

::: answer chk:layr-neumann-poincare
1. Here $q = \frac{3 - 1}{3 + 1} = \frac12$. The three eigenvalues are $-\frac12$, $-\frac14$ and $\frac14$. The error falls by the factor $q_\Gamma = 2 \cdot \frac14 = \frac12$.
2. Only the term with $j = 0$, since $K$ maps functions with the mean 0 to 0. So $\varphi = -m(f) - 2(f - m(f)) = -2f + m(f)$, as in @ex:layr-disc-poisson.
3. It uses it for the second formula of @eq:layr-energy-single. For a total charge that is not 0 the potential grows like $\log|x|$, the energy outside is infinite, and the formula is wrong. The function $\psi_0$ is such a case, with $\lambda = -\frac12$.
:::

::: answer chk:layr-surfaces
1. By symmetry we try a constant $\varphi$. Then $(K + \frac12)\varphi = 0$, and $\Phi(x) \int_\Gamma \varphi \, d\sigma = \frac{1}{4\pi} \cdot 4\pi\varphi = \varphi$ on the unit sphere. So $\varphi = 1$. Outside $D1 = 0$, and $u = \frac{1}{|x|}$.
2. Step 1, which shows that the total charge is 0. In space $S_0\psi$ tends to 0 at infinity for each $\psi$, so part 4 of @lem:layr-surface-tube can be used at once.
3. $K1 = -\frac{\alpha}{2\pi} = -\frac34$. By @eq:layr-corner-operator and the jumps there, $1 - \frac34 = \frac14$ of $\varphi$ is subtracted from inside, and $\frac34$ of $\varphi$ is added from outside. The jump is again $\varphi$.
:::

## Exercises

::: solution exr:layr-gauss-circle
**Part 1.** Here $n(y) = y$, so $(x - y) \cdot n(y) = \rho\cos\theta - 1$ and $|x - y|^2 = 1 - 2\rho\cos\theta + \rho^2$. The bracket on the right side of the claim is $\frac{2 - 2\rho\cos\theta}{1 - 2\rho\cos\theta + \rho^2}$. With the factor $-\frac{1}{4\pi}$ this is $\frac{\rho\cos\theta - 1}{2\pi |x - y|^2}$.

**Part 2.** Let $P_\rho(\theta) = \frac{1 - \rho^2}{1 - 2\rho\cos\theta + \rho^2}$. For $\rho < 1$ the mean of $P_\rho$ over a period is 1, so $\int_0^{2\pi} P_\rho \, d\theta = 2\pi$. The integral in the lemma is $-\frac{1}{4\pi} (2\pi + 2\pi) = -1$. For $\rho = 1$ the second term is 0 for $y \ne x$, and the integral is $-\frac{1}{4\pi} \cdot 2\pi = -\frac12$. For $\rho > 1$ we divide the numerator and the denominator by $\rho^2$. This gives $P_\rho = -P_{1/\rho}$, and the integral is $-\frac{1}{4\pi} (2\pi - 2\pi) = 0$. A rotation takes each point $x$ to a point $(\rho, 0)$, and neither the circle nor the integral changes.
:::

::: solution exr:layr-double-cosine
**Part 1.** The kernel of $K$ is the constant $-\frac{1}{4\pi}$, so $K\varphi = 0$. By @eq:layr-double-jump the boundary values of $D\varphi$ are $-\frac12\cos\theta$ from inside and $\frac12\cos\theta$ from outside. The function $-\frac12 r\cos\theta = -\frac{x_1}{2}$ is harmonic inside with the first boundary values, so it is $D\varphi$ there by @cor:harm-uniqueness. Outside $\frac{\cos\theta}{2r}$ is bounded and harmonic with the second boundary values, and $D\varphi$ is bounded too. By the uniqueness in @thm:layr-exterior
$$ D\varphi = -\tfrac12 \, r\cos\theta \quad (r < 1) , \qquad D\varphi = \frac{\cos\theta}{2r} \quad (r > 1) . $$

**Part 2.** The derivative in $r$ at $r = 1$ is $-\frac12\cos\theta$ from inside and $-\frac12\cos\theta$ from outside. The function jumps, and its normal derivative does not. For $S_0\psi$ it is the other way round.
:::

::: solution exr:layr-circle-kernel
**Part 1.** An arc of length $\ell$ has the angle $\frac{\ell}{r}$ at the center, and it is seen from each other point $x$ of the circle under the angle $\frac{\ell}{2r}$. By @eq:layr-angle the integral of $k(x, y)$ over the arc is $-\frac{1}{2\pi} \cdot \frac{\ell}{2r} = -\frac{\ell}{4\pi r}$. This is true for each arc that does not contain $x$. So the continuous function $k(x, \cdot)$ is the constant $-\frac{1}{4\pi r}$.

**Part 2.** The weights are $\frac{2\pi r}{N}$, so $a_{ij} = -\frac{1}{2N} - \frac12 \delta_{ij}$. Let $\bar\varphi$ and $\bar f$ be the means of the $N$ numbers. The system is $-\frac12\bar\varphi - \frac12\varphi_i = f_i$. The mean of all equations is $-\bar\varphi = \bar f$. So
$$ \varphi_i = -2f_i + \bar f . $$
This is the formula of @ex:layr-disc-poisson with a sum in place of the integral.
:::

::: solution exr:layr-single-constant
**Part 1.** Since $K1 = -\frac12$ and $K' = K$ on a circle, $\partial_n^{\mathrm{in}} S_0 1 = 0$. So $S_0 1$ is constant inside by @lem:layr-parallel. Its value at 0 is $2\pi r \cdot \frac{1}{2\pi} \log\frac1r = -r\log r$. Outside, $S_0 1$ does not change under rotations. A harmonic function that depends only on $|x|$ is $a + b\log|x|$. By @eq:layr-single-infinity $b = -\frac{1}{2\pi} \cdot 2\pi r = -r$ and $a = 0$. So
$$ S_0 1(x) = -r\log r \quad (|x| \le r) , \qquad S_0 1(x) = -r\log|x| \quad (|x| \ge r) . $$
The two formulas agree on $\Gamma$.

**Part 2.** Only for $r = 1$. This is the case $c(\Gamma) = 1$ of @pit:layr-capacity-one.

**Part 3.** The normal derivative is 0 from inside and $-r \cdot \frac1r = -1$ from outside. The jump is $-1 = -\psi$.
:::

::: solution exr:layr-graph
**Part 1.** The normal that points up, out of $\Omega$, is $n(y) = \frac{(-q'(t), 1)}{\sqrt{1 + q'(t)^2}}$. So
$$ (x - y) \cdot n(y) \, \sqrt{1 + q'(t)^2} = -q'(t)(s - t) + q(s) - q(t) . $$
We divide by $2\pi|x - y|^2 = 2\pi \big( (s - t)^2 + (q(s) - q(t))^2 \big)$.

**Part 2.** By Taylor's formula at $t$ the numerator is $\frac12 q''(t)(s - t)^2$ up to a term $o((s - t)^2)$. The sum in the denominator is $(1 + q'(t)^2)(s - t)^2$ up to such a term. So the limit is
$$ \frac{q''(t)}{4\pi \, (1 + q'(t)^2)} . $$
We divide by $\sqrt{1 + q'^2}$ and get $k(x, x) = \frac{q''}{4\pi(1 + q'^2)^{3/2}}$. The curvature of the graph has the modulus $\frac{|q''|}{(1 + q'^2)^{3/2}}$. For $q'' < 0$ the region below the graph is curved like a disc at its highest point, so $\kappa > 0$. Hence $\kappa = -\frac{q''}{(1 + q'^2)^{3/2}}$, and the limit agrees with $-\frac{\kappa}{4\pi}$.

**Part 3.** The numerator is $s^2 - t^2 - 2t(s - t) = (s - t)^2$, and $q(s) - q(t) = (s - t)(s + t)$. The factor $(s - t)^2$ cancels, and the function is
$$ \frac{1}{2\pi \, \big( 1 + (s + t)^2 \big)} . $$
It is smooth for all $s$ and $t$. The curve $q$ is a parabola here. On an ellipse the kernel was a function of $s + t$ too.
:::

::: solution exr:layr-limit-infinity
**Part 1.** Let $\Gamma$ be the circle $|x| = R$ with $R > \rho$. The function $v$ is bounded, harmonic for $|x| > R$ and continuous for $|x| \ge R$. By @thm:layr-exterior there is only one such function with these values on $\Gamma$, so $v = D\varphi + c$ with a density $\varphi \in C(\Gamma)$ and $c = \int_\Gamma \varphi \, ds$. The two bounds are @eq:layr-double-decay.

**Part 2.** By @eq:layr-exterior-limit $c = \int_\Gamma v\psi_0 \, ds$, and $\psi_0 = \frac{1}{2\pi R}$ on the circle by @ex:layr-capacity-disc.

**Part 3.** The function $\log|x|$ is one. It has the limit $\infty$ and no finite limit, and $\frac{\log|x|}{|x|} \to 0$.
:::

::: solution exr:layr-total-charge
**Part 1.** Divide the first formula of @eq:layr-single-infinity by $\log|x|$. The term $O(\frac{1}{|x|})$ disappears in the limit.

**Part 2.** By @prop:green-flux-form for the region between two circles, the integral is the same for all $R$ such that $\Gamma$ is inside the circle, since $\operatorname{div} \nabla S_0\psi = 0$ outside $\Gamma$. By the second formula of @eq:layr-single-infinity $\nabla S_0\psi \cdot \frac xR = -\frac{Q}{2\pi R} + O(R^{-2})$ on the circle. So the integral is $-Q + O(R^{-1})$. As it does not depend on $R$, it is $-Q$.

**Part 3.** Let $|y| \le \rho$ on $\Gamma$ and $|x| \ge 2\rho$. Taylor's formula in $y$ gives $\Phi(x - y) = \Phi(x) - y \cdot \nabla\Phi(x) + \eta$. Here $\eta$ is at most $\frac12|y|^2$ times the maximum of the second derivatives of $\Phi$ on the segment from $x$ to $x - y$. They are at most $\frac{1}{2\pi|z|^2}$ at $z$, and $|z| \ge \frac12|x|$. So $|\eta| \le \frac{\rho^2}{\pi|x|^2}$. Multiply by $\psi(y)$ and integrate. The first term is $\Phi(x) Q = 0$. The second one is $-p \cdot \nabla\Phi(x) = \frac{p \cdot x}{2\pi|x|^2}$.

For $\psi = \cos\theta$ on the unit circle $p = \int_0^{2\pi} (\cos\theta, \sin\theta)\cos\theta \, d\theta = (\pi, 0)$. The main term is $\frac{x_1}{2|x|^2} = \frac{\cos\theta}{2r}$. By @ex:layr-single-circle this is the exact potential.
:::

::: solution exr:layr-circle-fourier
**Part 1.** The kernel of $K$ is $-\frac{1}{4\pi r}$. So $K1 = -\frac12$ and $Ke^{in\theta} = 0$ for $n \ne 0$. Let $d_n$ be the Fourier coefficients of $\varphi$. The coefficients of $(K - \frac12)\varphi$ are $-d_0$ for $n = 0$ and $-\frac12 d_n$ for $n \ne 0$. So $d_0 = -c_0$ and $d_n = -2c_n$. The series $\sum |d_n|$ converges, and the solution is $\varphi = -c_0 - 2\sum_{n \ne 0} c_n e^{in\theta} = c_0 - 2f$.

**Part 2.** From inside the boundary values of $De^{in\theta}$ are $Ke^{in\theta} - \frac12 e^{in\theta} = -\frac12 e^{in\theta}$. The function $\rho^{|n|}e^{in\theta}$ is $z^n$ or $\bar z^{|n|}$ for $z = \rho e^{i\theta}$, so it is harmonic. The claim follows by @cor:harm-uniqueness. The series for $\varphi$ converges uniformly on $\Gamma$, so we can apply $D$ to each term at a fixed point $x$. With $D1 = -1$ we get
$$ u = D\varphi = \sum_{n \in \mathbb{Z}} c_n \Big( \frac\rho r \Big)^{|n|} e^{in\theta} . $$

**Part 3.** On a circle $K' = K$. The equation $(K' + \frac12)\psi = f$ gives $\frac12 d_n = c_n$ for $n \ne 0$, and $d_0$ is free. We take $d_0 = 0$, so $\psi = 2f$. For $n \ne 0$ the function $\frac{r}{2|n|} \big( \frac\rho r \big)^{|n|} e^{in\theta}$ is harmonic, it is 0 at the center, and its normal derivative on $\Gamma$ is $\frac12 e^{in\theta}$. The function $S_0e^{in\theta}$ has the same normal derivative $K'e^{in\theta} + \frac12 e^{in\theta}$ from inside, so the two functions differ by a constant. The value of $S_0e^{in\theta}$ at the center is $\frac{1}{2\pi}\log\frac1r \int_\Gamma e^{in\theta} \, ds = 0$. So they are equal in $\Omega$. All solutions of the Neumann problem are
$$ u = \sum_{n \ne 0} \frac{r}{|n|} \, c_n \Big( \frac\rho r \Big)^{|n|} e^{in\theta} + c . $$
:::

::: solution exr:layr-outer-representation
**Part 1.** Let $G(y) = \Phi(x - y)\nabla u(y) - u(y)\nabla_y\Phi(x - y)$, as in the proof of @thm:layr-representation. Let $s > 0$ be small and $R$ large. We use @prop:green-flux-form for the region between $\Gamma_s$ and the circle $|y| = R$.

First let $x \in \Omega'$. We take a small disc around $x$ out of the region. The proof of @thm:layr-representation shows that the flux of $G$ out of this disc is $u(x)$. The divergence of $G$ is 0 in the rest. So the flux of $G$ out through $|y| = R$ is the flux through $\Gamma_s$ in the direction $n$, plus $u(x)$.

On the large circle $u = c + O(\frac1R)$ and $|\nabla u| = O(R^{-2})$. The first term of $G$ gives at most a constant times $R \cdot \log R \cdot R^{-2}$, which tends to 0. For the second one Gauss's lemma for the circle gives $\int_{|y| = R} \frac{\partial\Phi(x - y)}{\partial n(y)} \, ds(y) = -1$. The kernel is $O(\frac1R)$ there. So the second term gives $c + O(\frac1R)$. The limits $R \to \infty$ and $s \to 0$ give
$$ c = \int_\Gamma \Big( \Phi(x - y) \, \partial_n u(y) - u(y) \, \frac{\partial\Phi(x - y)}{\partial n(y)} \Big) \, ds(y) + u(x) . $$
This is the claim. For $x \in \Omega$ there is no disc to take out, and the term $u(x)$ is missing.

**Part 2.** Let $x \in \Omega$. By @thm:layr-representation $w(x) = \int_\Gamma \big( \Phi \, \partial_n^{\mathrm{in}} w - w \, \frac{\partial\Phi}{\partial n} \big) \, ds$. By part 1 with $c = 0$ we have $0 = \int_\Gamma \big( u \, \frac{\partial\Phi}{\partial n} - \Phi \, \partial_n^{\mathrm{ex}} u \big) \, ds$. We add the two formulas. Since $u = w$ on $\Gamma$, the terms with $\frac{\partial\Phi}{\partial n}$ cancel, and $w(x) = S_0\psi(x)$. For $x \in \Omega'$ the two formulas have the left sides 0 and $u(x)$, and the sum is $u(x) = S_0\psi(x)$. On $\Gamma$ the claim follows by continuity.
:::

::: solution exr:layr-ellipse-operator
**Part 1.** Let $z = \zeta + \frac q\zeta$. Then $P_1(z) = z$. From $\zeta^2 + \frac{q^2}{\zeta^2} = z^2 - 2q$ we get $P_2(z) = z^2 - 2q$. For $n \ge 1$, with $P_0 = 2$,
$$ z \Big( \zeta^n + \frac{q^n}{\zeta^n} \Big) = \zeta^{n+1} + \frac{q^{n+1}}{\zeta^{n+1}} + q \Big( \zeta^{n-1} + \frac{q^{n-1}}{\zeta^{n-1}} \Big) . $$
So $P_{n+1}(z) = zP_n(z) - qP_{n-1}(z)$, and all $P_n$ are polynomials by induction. For example $P_3(z) = z^3 - 3qz$.

**Part 2.** On $\Gamma$ we have $\zeta = e^{it}$, and $P_n = e^{int} + q^n e^{-int}$. So $\operatorname{Re} P_n = (1 + q^n)\cos nt$ and $\operatorname{Im} P_n = (1 - q^n)\sin nt$ on $\Gamma$. The half axes $a = 1 + q$ and $b = 1 - q$ satisfy $\frac{a - b}{a + b} = q$. By @prop:layr-ellipse the boundary values of $D\cos nt$ from inside are $K\cos nt - \frac12\cos nt = -\frac12(1 + q^n)\cos nt$, and those of $D\sin nt$ are $\frac12 q^n\sin nt - \frac12\sin nt = -\frac12(1 - q^n)\sin nt$. The functions $\operatorname{Re} P_n$ and $\operatorname{Im} P_n$ are harmonic, so the claim follows by @cor:harm-uniqueness.

**Part 3.** The points of this ellipse are $z = \frac32 \big( e^{it} + \frac13 e^{-it} \big) = \frac32 e^{it} + \frac12 e^{-it}$, and $f = \operatorname{Re} e^z$. The equilibrium density has $\psi_0 \, ds = \frac{dt}{2\pi}$, so $m(f)$ is the real part of the mean of
$$ e^z = \sum_{k, l \ge 0} \frac{(3/2)^k}{k!} \, \frac{(1/2)^l}{l!} \, e^{i(k - l)t} . $$
The series converges uniformly. Only the terms with $k = l$ have a mean that is not 0, and they give $\sum_k \frac{(3/4)^k}{(k!)^2}$. The first terms are $1 + .75 + .140625 + .011719 + .000549 + .000016 = 1.902909$, and the sum of the series is $m(f) = 1.9029099$. By @thm:layr-exterior this is the limit at infinity of the bounded solution outside for the same $f$. It is not $u(0) = 1$.
:::

::: solution exr:layr-dilation
**Part 1.** For the points $rx$ and $ry$ the normal is the same as at $x$ and $y$. So $k(rx, ry) = \frac{r(x - y) \cdot n(y)}{2\pi r^2|x - y|^2} = \frac1r k(x, y)$. The length element is $r \, ds$. The two factors cancel in the integral.

**Part 2.** The same is true for $K'$. So $\psi_0(\frac xr)$ is a solution of $K'\psi = -\frac12\psi$ on $r\Gamma$. Its integral is $r$, so the equilibrium density of $r\Gamma$ is $\frac1r \psi_0(\frac xr)$. The value of its potential is
$$ V_r = \int_\Gamma \frac{1}{2\pi}\log\frac{1}{r|x - y|} \, \psi_0(y) \, ds(y) = V - \frac{\log r}{2\pi} . $$
Hence $c(r\Gamma) = e^{-2\pi V_r} = r \, e^{-2\pi V} = r \, c(\Gamma)$.

**Part 3.** With a unit of $L$ meters all numbers are multiplied by $\frac1L$, so the capacity is $\frac{.5}{L}$. It is 1 for $L = .5$. So the equation has no solution if we measure in units of half a meter.
:::

::: solution exr:layr-two-circles
**Part 1.** The densities are $\frac{Q}{2\pi r}$ and $-\frac{Q}{2\pi R}$. By @exr:layr-single-constant the potential of a total charge $Q$ on the circle of radius $r$ is $\frac{Q}{2\pi}\log\frac1r$ for $|x| \le r$ and $\frac{Q}{2\pi}\log\frac{1}{|x|}$ for $|x| \ge r$. We add the same formula for $-Q$ and $R$:
$$ v(x) = \begin{cases} \frac{Q}{2\pi}\log\frac Rr & \text{for } |x| \le r , \\ \frac{Q}{2\pi}\log\frac{R}{|x|} & \text{for } r \le |x| \le R , \\ 0 & \text{for } |x| \ge R . \end{cases} $$

**Part 2.** Only the region between the circles counts, and $|\nabla v| = \frac{|Q|}{2\pi\rho}$ at the distance $\rho$ from 0. So the energy is
$$ \int_r^R \frac{Q^2}{4\pi^2\rho^2} \, 2\pi\rho \, d\rho = \frac{Q^2}{2\pi}\log\frac Rr . $$
On the inner circle $\int \psi v \, ds = Q \cdot \frac{Q}{2\pi}\log\frac Rr$, and on the outer one $v = 0$. The two results agree. Outside the cable there is no field at all.
:::

::: solution exr:layr-positive
**Part 1.** Let $a = \int_\Gamma \psi \, ds$ and $\chi = \psi - a\psi_0$. Then $\int_\Gamma \chi \, ds = 0$. On $\Gamma$ we have $S_0\psi_0 = V$. So $\int_\Gamma \chi \, \overline{S_0\psi_0} \, ds = V\int_\Gamma \chi \, ds = 0$. The kernel of $S_0$ is real and symmetric, so $\int_\Gamma \psi_0 \, \overline{S_0\chi} \, ds = \int_\Gamma S_0\psi_0 \, \bar\chi \, ds = 0$ too. Hence
$$ \int_\Gamma \psi \, \overline{S_0\psi} \, ds = |a|^2 V + E(\chi) , \qquad E(\chi) = \int_{\mathbb{R}^2} |\nabla S_0\chi|^2 \, dx , $$
by @eq:layr-energy. For $c(\Gamma) < 1$ we have $V > 0$. Both terms are nonnegative. If the sum is 0, then $a = 0$ and $E(\chi) = 0$. The second equation gives $\chi = 0$ by @thm:layr-symmetrization, so $\psi = 0$.

**Part 2.** For $c(\Gamma) = 1$ the integral is $E(\chi) \ge 0$, and it is 0 exactly for the multiples of $\psi_0$. For $c(\Gamma) > 1$ it is $V < 0$ for $\psi = \psi_0$. It is still positive for all $\psi \ne 0$ with the total charge 0.

**Part 3.** Let $c(\Gamma) < 1$. If $S_0\psi = \lambda\psi$ with $\lambda < 0$ and $\psi \ne 0$, then $\int_\Gamma \psi \, \overline{S_0\psi} \, ds = \lambda\int_\Gamma |\psi|^2 \, ds < 0$, against part 1. So there is no negative eigenvalue.

Let $c(\Gamma) > 1$. There is at least one negative eigenvalue: otherwise the integral would be nonnegative for all $\psi$ by the spectral theorem for compact self-adjoint operators, and it is negative for $\psi_0$. Suppose that there are two, counted with multiplicity. Then there are two orthonormal eigenfunctions $\psi_1$ and $\psi_2$ with the eigenvalues $\lambda_1, \lambda_2 < 0$. For $\psi = a_1\psi_1 + a_2\psi_2$ the integral is $\lambda_1|a_1|^2 + \lambda_2|a_2|^2$, and it is negative for $(a_1, a_2) \ne 0$. But we can choose $(a_1, a_2) \ne 0$ so that the total charge of $\psi$ is 0, and then the integral is positive. So there is exactly one negative eigenvalue, and it is simple.
:::

::: solution exr:layr-robin
**Part 1.** Let $v$ be the difference of two solutions. Then $\partial_n^{\mathrm{in}} v = -hv$. By @eq:layr-energy-inside
$$ \int_\Omega |\nabla v|^2 \, dx = -\int_\Gamma h|v|^2 \, ds . $$
The left side is nonnegative and the right side is at most 0. So both are 0, and $v = 0$ on $\Gamma$ because $h > 0$. By @cor:harm-uniqueness $v = 0$ in $\Omega$.

**Part 2.** By @eq:layr-single-jump the boundary condition for $u = S_0\psi$ is
$$ \big( K' + \tfrac12 \big) \psi + h \, S_0\psi = g . $$
We multiply by 2. This is an equation $\psi - L\psi = 2g$ whose kernel $-2k(y, x) - 2h(x)\Phi(x - y)$ has a weak singularity. By @thm:fdet-alternative it is enough to show uniqueness. Let $\psi$ be a solution for $g = 0$. Then $S_0\psi$ solves the problem of Robin with $g = 0$, so $S_0\psi = 0$ in $\Omega$ by part 1, and on $\Gamma$ by continuity. For $c(\Gamma) \ne 1$ this gives $\psi = 0$ by part 4 of @thm:layr-equilibrium.

**Part 3.** Now $u = S_0\psi + b$ with $b = \int_\Gamma \psi \, ds$. The equation is $(K' + \frac12)\psi + h\big( S_0\psi + \int_\Gamma \psi \, ds \big) = g$. Its kernel has one more term $-2h(x)$, which is continuous. Again we need uniqueness only. For $g = 0$ part 1 gives $S_0\psi + b = 0$ on $\Gamma$. So $S_0\psi$ is constant on $\Gamma$, and $\psi = a\psi_0$ by part 2 of @thm:layr-equilibrium. For $c(\Gamma) = 1$ we have $S_0\psi_0 = 0$, so $b = 0$. But $b = a\int_\Gamma \psi_0 \, ds = a$. So $a = 0$ and $\psi = 0$.
:::

::: solution exr:layr-hole
**Part 1.** The normal of $\Gamma_2$ that points out of the hole is $-n$. So Gauss's lemma for $\Gamma_2$ says that $D\varphi$ is $+1$ in the hole and 0 outside $\Gamma_2$. The limit from $\Omega$ is therefore 0 on $\Gamma_2$ and on $\Gamma_1$. On the other hand this limit is $K\varphi - \frac12\varphi$ by the jump relation. So $(K - \frac12)\varphi = 0$.

**Part 2.** The kernel $k$ is continuous on $\Gamma \times \Gamma$: for $x$ and $y$ on the same curve by @lem:layr-kernel, and for different curves because $x \ne y$. By @thm:fdet-alternative the two null spaces have the same dimension. It is at least 1 by part 1.

Let $(K' - \frac12)\psi = 0$ and $v = S_0\psi$. This says that the normal derivative of $v$ on $\Gamma$, from the side that is not $\Omega$, is 0. We use it on both curves.

1. In the hole $v$ is a constant $a$, by part 1 of @lem:layr-parallel for $\Gamma_2$.
2. Outside $\Gamma_1$ the flux of $\nabla v$ through a parallel curve close to $\Gamma_1$ tends to 0. By @prop:green-flux-form it is equal to the flux through a large circle, which is minus the total charge (@exr:layr-total-charge). So the total charge is 0, and $v$ and $\nabla v$ decrease as part 2 of @lem:layr-parallel asks for. This part of the lemma for $\Gamma_1$ gives $v = 0$ outside $\Gamma_1$.
3. In $\Omega$ the function $v$ is harmonic with the values 0 on $\Gamma_1$ and $a$ on $\Gamma_2$. If $a = 0$, then $v = 0$ in $\Omega$ by @thm:harm-maximum. Then $v = 0$ everywhere, and $\psi = 0$, because $\psi$ is the jump of the normal derivative.

So the linear map $\psi \mapsto a$ is one to one on the null space of $K' - \frac12$. The dimension is at most 1.

**Part 3.** The additional kernel is $\log|x - z|$ for $y \in \Gamma_2$ and 0 for $y \in \Gamma_1$. It is continuous on $\Gamma \times \Gamma$, because the two curves have a positive distance. By @thm:fdet-alternative it is enough to show uniqueness. Let $\varphi$ be a solution for $f = 0$ and $b = \int_{\Gamma_2} \varphi \, ds$. The function
$$ u = D\varphi + b\log|x - z| $$
is harmonic in $\Omega$ and continuous up to $\Gamma$ with the boundary values 0, so $u = 0$ in $\Omega$.

Let $\sigma$ be a parallel curve of $\Gamma_2$ in $\Omega$. For fixed $y$ not on $\sigma$ the flux of $\nabla\Phi(\cdot - y)$ out through $\sigma$ is $-1$ if $y$ is inside $\sigma$ and 0 if it is outside. As a function of $y$ it is constant near each point of $\Gamma$. So its derivative in the direction $n(y)$ is 0, which means that $\frac{\partial\Phi(x - y)}{\partial n(y)}$ has no flux through $\sigma$. We integrate over $y$ and find that $D\varphi$ has no flux through $\sigma$. The flux of $b\nabla\log|x - z|$ is $2\pi b$. Since $u = 0$, we get $b = 0$.

Now $(K - \frac12)\varphi = 0$. By parts 1 and 2 $\varphi$ is a constant $a$ on $\Gamma_2$ and 0 on $\Gamma_1$. So $0 = b = a|\Gamma_2|$, and $\varphi = 0$.

For general $f$ let $\varphi$ be the solution and $b = \int_{\Gamma_2} \varphi \, ds$. Then $u = D\varphi + b\log|x - z|$ is harmonic in $\Omega$ and has the boundary values $f$.
:::

::: solution exr:layr-circle-spectrum
**Part 1.** The kernel of $K$ and of $K'$ is $-\frac{1}{4\pi r}$, so $K\varphi = K'\varphi = -\frac{1}{4\pi r}\int_\Gamma \varphi \, ds$. This is a constant function. Let $K\varphi = \lambda\varphi$ with $\varphi \ne 0$. If $\lambda \ne 0$, then $\varphi$ is constant, and $\lambda = -\frac12$. If $\lambda = 0$, then $\int_\Gamma \varphi \, ds = 0$, and all these functions are eigenfunctions.

**Part 2.** Write $g(x) = x^* = \frac{r^2 x}{|x|^2}$. In complex numbers $g(z) = r^2/\bar z$. So $v \circ g$ is harmonic for $0 < |x| < r$. At 0 it is bounded, since $v \to 0$ at infinity, so by @exr:harm-harnack-removable it extends to a harmonic function in the disc. On $\Gamma$ we have $g(x) = x$. So $v \circ g$ and $v$ have the same boundary values, and $v \circ g = v$ in the disc by @cor:harm-uniqueness. The map $g$ is its own inverse, so $v \circ g = v$ also outside.

The function $\bar g$ is holomorphic for $z \ne 0$. So at each point the derivative of $g$ multiplies all lengths by the same number $\mu = \frac{r^2}{|z|^2}$. By the chain rule $|\nabla(v \circ g)|^2 = \mu^2 \, |\nabla v|^2 \circ g$, and $\mu^2$ is the modulus of the Jacobian determinant of $g$. The change of variables (@thm:cvar-change-of-variables) gives
$$ \int_{|x| > r} |\nabla v|^2 \, dx = \int_{|x| < r} \mu^2 \, |\nabla v|^2 \circ g \, dx = \int_{|x| < r} |\nabla(v \circ g)|^2 \, dx = \int_{|x| < r} |\nabla v|^2 \, dx . $$
We subtract the two formulas of @eq:layr-energy-single. This gives $2\int_\Gamma \bar v \, K'\psi \, ds = 0$, which is $\langle K'\psi, \psi \rangle = 0$ in the scalar product of @thm:layr-symmetrization, for all $\psi$ with the total charge 0. If $K'\psi = \lambda\psi$ with $\psi \ne 0$ and $\lambda \ne -\frac12$, then the total charge is 0, and $\lambda\langle\psi, \psi\rangle = 0$. So $\lambda = 0$.

**Part 3.** By @prop:layr-ellipse the ellipse has the eigenvalue $-\frac12 q$ with $q = \frac{a - b}{a + b}$. It is 0 only for $a = b$. For $0 < q < 1$ it is neither $-\frac12$ nor 0. So only the circles have this property among all ellipses.
:::

::: solution exr:layr-rank-one
The plan is to show that $k(x, y)$ does not depend on $x$, and to read off the curve from this for one point $y$.

*The kernel.* The range contains $K1 = -\frac12$. Since its dimension is 1, it consists of the constants. So for all $x, x' \in \Gamma$ and all $\varphi \in C(\Gamma)$
$$ \int_\Gamma \big( k(x, y) - k(x', y) \big) \, \varphi(y) \, ds(y) = 0 . $$
We take for $\varphi$ the complex conjugate of the bracket, which is continuous by @lem:layr-kernel. It follows that $k(x, y) = k(x', y)$ for all $y$. So there is a function $h$ on $\Gamma$ with $k(x, y) = h(y)$.

*The curve.* Fix one point $y \in \Gamma$ and put $\beta = 2\pi h(y)$ and $n = n(y)$. Then
$$ (x - y) \cdot n = \beta \, |x - y|^2 \qquad \text{for all } x \in \Gamma . $$
Let $\beta \ne 0$. The equation is $\big| x - y - \frac{n}{2\beta} \big|^2 = \frac{1}{4\beta^2}$. So $\Gamma$ is contained in the circle with the center $y + \frac{n}{2\beta}$ and the radius $\frac{1}{2|\beta|}$. If $\beta = 0$, then $\Gamma$ is contained in the tangent line at $y$.

*The whole circle.* The set $\Gamma$ is compact and connected. If it were a part of a line, then it would be a segment. If it were a part of a circle and not the whole circle, then it would be an arc. The complement of a segment or of an arc of a circle is connected. But the complement of $\Gamma$ is not connected by @thm:jordan-curve. So $\Gamma$ is the whole circle.
:::

::: solution exr:layr-star
**Part 1.** With the package `examples/N24/layers` the curve is `Star(.3, 5)`. The test `TestStar` checks the values of the table. The exact values are 1.5751 and 3.3201 at the two points, and 1 at $(0, 0)$.

| $N$ | error at $(.5, .3)$ | error at $(1.2, 0)$ | error at $(0, 0)$ |
| --- | --- | --- | --- |
| 16 | .33 | 1.1 | $5.0 \cdot 10^{-3}$ |
| 32 | .069 | .11 | $1.9 \cdot 10^{-3}$ |
| 64 | $1.7 \cdot 10^{-3}$ | $1.7 \cdot 10^{-3}$ | $2.1 \cdot 10^{-6}$ |
| 128 | $9.9 \cdot 10^{-7}$ | $5.0 \cdot 10^{-7}$ | $6.3 \cdot 10^{-11}$ |
| 256 | $2.9 \cdot 10^{-13}$ | $4.0 \cdot 10^{-14}$ | less than $10^{-15}$ |

**Part 2.** About 200 nodes, since $N = 200$ gives the error $1.2 \cdot 10^{-10}$. There are two reasons. The point $(.5, .3)$ has the distance $.13$ from this curve and $.66$ from the ellipse, so the peak of the kernel in the last sum is much higher here. And the curve bends more. Its curvature is between $-13.9$ and $5.2$, and on the ellipse it is between $.25$ and 2. So the kernel and the density $\varphi$ vary faster, and the rule needs more nodes for them.

**Part 3.** The distance of 0 from the curve is $.7$. So the kernel in the last sum has no peak, and what remains is mostly the error of the numbers $\varphi_j$.
:::

::: solution exr:layr-lean
For $z \ne 0$ we have $e^{i\arg z} = \frac{z}{|z|}$. The product of all quotients $\frac{w_{j+1}}{w_j}$ is $\frac{w_n}{w_0} = 1$, by induction on the number of factors. So $e^{i\alpha} = 1$ for the sum $\alpha$ of all angles, and $\alpha = 2\pi k$. For the triangle $0 < \alpha \le 3\pi$, since each angle is at most $\pi$. Then $k = 1$. The corners are the values of a function `w` on the natural numbers with `w n = w 0`.

```lean
import Mathlib.Analysis.SpecialFunctions.Complex.Log

open Complex Finset

theorem exp_arg {z : ℂ} (hz : z ≠ 0) : exp (arg z * I) = z / ‖z‖ := by
  have h : (‖z‖ : ℂ) ≠ 0 := by exact_mod_cast norm_ne_zero_iff.mpr hz
  rw [eq_div_iff h, mul_comm]
  exact norm_mul_exp_arg_mul_I z

theorem angle_sum (n : ℕ) (w : ℕ → ℂ) (h : ∀ j, w j ≠ 0) (hc : w n = w 0) :
    ∃ k : ℤ, ∑ j ∈ range n, arg (w (j + 1) / w j) = 2 * Real.pi * k := by
  have total : exp ((∑ j ∈ range n, arg (w (j + 1) / w j) : ℝ) * I) = 1 := by
    have h0 : ∀ m, ∏ j ∈ range m, w (j + 1) / w j = w m / w 0 := by
      intro m
      induction m with
      | zero => simp [h 0]
      | succ m ih => rw [prod_range_succ, ih, mul_comm, div_mul_div_cancel₀ (h m)]
    have h1 : ∏ j ∈ range n, w (j + 1) / w j = 1 := by
      rw [h0, hc, div_self (h 0)]
    push_cast
    rw [sum_mul, exp_sum, prod_congr rfl fun j _ => exp_arg (div_ne_zero (h (j + 1)) (h j)),
      prod_div_distrib, h1, ← ofReal_prod, ← norm_prod, h1]
    simp
  obtain ⟨k, hk⟩ := exp_eq_one_iff.mp total
  refine ⟨k, ?_⟩
  have h2 : ((∑ j ∈ range n, arg (w (j + 1) / w j) : ℝ) : ℂ) = (2 * Real.pi * k : ℝ) := by
    apply mul_right_cancel₀ I_ne_zero
    rw [hk]
    push_cast
    ring
  exact_mod_cast h2

theorem triangle (w : ℕ → ℂ) (h : ∀ j, w j ≠ 0) (hc : w 3 = w 0)
    (pos : ∀ j < 3, 0 < arg (w (j + 1) / w j)) :
    ∑ j ∈ range 3, arg (w (j + 1) / w j) = 2 * Real.pi := by
  obtain ⟨k, hk⟩ := angle_sum 3 w h hc
  have lower : 0 < ∑ j ∈ range 3, arg (w (j + 1) / w j) :=
    sum_pos (fun j hj => pos j (mem_range.mp hj)) ⟨0, by simp⟩
  have upper : ∑ j ∈ range 3, arg (w (j + 1) / w j) ≤ 3 * Real.pi := by
    have := sum_le_card_nsmul (range 3) (fun j => arg (w (j + 1) / w j)) Real.pi
      fun j _ => arg_le_pi _
    simpa using this
  rw [hk] at lower upper
  have hp := Real.pi_pos
  have h1 : (0 : ℝ) < k := by
    by_contra h0
    nlinarith
  have h2 : (k : ℝ) < 2 := by
    by_contra h0
    nlinarith
  have h3 : k = 1 := by
    have a : 0 < k := by exact_mod_cast h1
    have b : k < 2 := by exact_mod_cast h2
    omega
  rw [hk, h3]
  simp
```
:::
