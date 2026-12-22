---
title: Homogeneous kernels
---

Let $\Omega$ be a function on the sphere $S^{n-1}$, and let $K(x) = \Omega(x / |x|) \, |x|^{-n}$. Then $K(rx) = r^{-n} K(x)$ for $r > 0$. By polar coordinates
$$ \int_{r < |x| < R} K(x) \, dx = \log \frac Rr \int_{S^{n-1}} \Omega \, d\sigma . $$
So @eq:hcz-cancel holds only if $\Omega$ has mean $0$, and then the integral is $0$ for all $r$ and $R$. If moreover $\Omega$ is continuously differentiable, then $\nabla K(rx) = r^{-n-1} \nabla K(x)$. So $|\nabla K(x)| \le A |x|^{-n-1}$, and @thm:hcz-main applies with the limit $L = 0$. For these kernels we can compute the multiplier of $T$. It is called the symbol of $T$.

::: proposition prop:hcz-symbol (The symbol of a homogeneous kernel) {lean="none: new; Mathlib has multipliers of tempered distributions, but no symbol of a singular kernel"}
Let $\Omega$ be a bounded Borel function on $S^{n-1}$ with $\int \Omega \, d\sigma = 0$. For $\xi \ne 0$ and $\omega = \xi / |\xi|$ let
$$ m(\xi) = \int_{S^{n-1}} \Omega(\theta) \Big( \log \frac{1}{|\omega \cdot \theta|} - \frac{i \pi}{2} \operatorname{sgn}(\omega \cdot \theta) \Big) d\sigma(\theta) . $$ {#eq:hcz-symbol}
The integrals $\int_{\varepsilon < |x| < R} K(x) e^{-2\pi i x \cdot \xi} dx$ are at most $C_n \sup |\Omega|$ in absolute value, and they tend to $m(\xi)$ for $\varepsilon \to 0$ and $R \to \infty$. For $f \in L^2(\mathbb{R}^n)$ the truncations $T_{\varepsilon,R} f$ and $T_\varepsilon f$ converge in $L^2$ to the operator with the multiplier $m$.
:::

::: proof
Let $s = \omega \cdot \theta$, $a = 2\pi \varepsilon |\xi|$ and $b = 2\pi R |\xi|$. In polar coordinates with $t = 2\pi r |\xi|$ the integral is
$$ \int_{S^{n-1}} \Omega(\theta) \int_a^b e^{-its} \, \frac{dt}{t} \, d\sigma(\theta) = \int_{S^{n-1}} \Omega(\theta) \int_a^b \big( e^{-its} - \cos t \big) \, \frac{dt}{t} \, d\sigma(\theta) , $$
because $\Omega$ has mean $0$. The set where $s = 0$ has measure $0$ on the sphere. Let $s \ne 0$. The real part of the inner integral is
$$ \int_{a|s|}^{b|s|} \frac{\cos u}{u} \, du - \int_a^b \frac{\cos u}{u} \, du = \int_{a|s|}^a \frac{\cos u}{u} \, du - \int_{b|s|}^b \frac{\cos u}{u} \, du . $$
Both integrals on the right are at most $\log \frac{1}{|s|}$. For $a \to 0$ the first tends to $\log \frac{1}{|s|}$, since $\cos u \to 1$. For $b \to \infty$ the second tends to $0$ by integration by parts. The imaginary part is $-\operatorname{sgn}(s) \int_{a|s|}^{b|s|} \frac{\sin u}{u} \, du$. By @prop:res-dirichlet-integral it is bounded by a constant $C$ and tends to $-\frac\pi2 \operatorname{sgn}(s)$.

So the inner integral is at most $2 \log \frac{1}{|s|} + C$. This is integrable on the sphere. By the rotation invariance of $\sigma$ we may take $\omega = e_1$, and
$$ \frac1n \int_{S^{n-1}} \log \frac{1}{|\theta_1|} \, d\sigma(\theta) \le \int_{|x| < 1} \log \frac{1}{|x_1|} \, dx \le 2^{n-1} \int_{-1}^1 \log \frac{1}{|t|} \, dt = 2^n , $$
where the first step uses $\log \frac{1}{r |\theta_1|} \ge \log \frac{1}{|\theta_1|}$ for $r < 1$. Dominated convergence gives the bound and the limit. By Plancherel's theorem and dominated convergence $T_{\varepsilon,R} f$ converges in $L^2$. Since $T_{\varepsilon,R} f \to T_\varepsilon f$ at each point for $R \to \infty$, Fatou's lemma gives the same limit for $T_\varepsilon f$.
:::

The symbol is constant on rays, $m(r\xi) = m(\xi)$. An even $\Omega$ sees only the logarithm, and an odd $\Omega$ sees only the sign.

::: example ex:hcz-symbol (The symbol of $(x_1^2 - x_2^2) / |x|^4$)
In the plane let $\theta = (\cos \varphi, \sin \varphi)$ and $\Omega(\theta) = \cos 2\varphi$, so $K(x) = \frac{x_1^2 - x_2^2}{|x|^4}$. Let $\omega = (\cos \psi, \sin \psi)$ and $t = \varphi - \psi$. Then $\omega \cdot \theta = \cos t$ and $\cos 2\varphi = \cos 2t \cos 2\psi - \sin 2t \sin 2\psi$. The term with $\sin 2t$ is odd in $t$, so it gives $0$. Integration by parts gives
$$ m(\xi) = -\cos 2\psi \int_{-\pi}^\pi \cos 2t \, \log |\cos t| \, dt = -\cos 2\psi \int_{-\pi}^\pi \sin^2 t \, dt = -\pi \, \frac{\xi_1^2 - \xi_2^2}{|\xi|^2} . $$ {#eq:hcz-symbol-example}
If a kernel is turned, its symbol turns with it. A turn by $45$ degrees changes $x_1^2 - x_2^2$ to $2 x_1 x_2$, so $\frac{x_1 x_2}{|x|^4}$ has the symbol $-\pi \frac{\xi_1 \xi_2}{|\xi|^2}$. This proves that $T_{12}$ has the kernel of @eq:hcz-mixed-kernel. Also $\frac{\xi_1^2}{|\xi|^2} = \frac12 + \frac12 \cdot \frac{\xi_1^2 - \xi_2^2}{|\xi|^2}$, so $T_{11}$ is $\frac12 I$ plus the singular integral with the kernel $-\frac{1}{2\pi} K$.
:::

In $\mathbb{R}^n$, $n \ge 2$, let $M(\omega)$ be the matrix with the entries $\int \theta_i \theta_j \log \frac{1}{|\omega \cdot \theta|} \, d\sigma$. It commutes with each orthogonal map that fixes $\omega$, so $M(\omega) = a I + b \, \omega \omega^{\mathsf T}$. So for $i \ne j$ the kernel $x_i x_j |x|^{-n-2}$ has the symbol $b \, \xi_i \xi_j / |\xi|^2$. For $\omega = e_1$ we get $b = M_{11} - M_{22}$. We exchange $\theta_1$ and $\theta_2$ and take the mean of both forms:
$$ b = \int \big( \theta_1^2 - \theta_2^2 \big) \log \frac{1}{|\theta_1|} \, d\sigma = \frac12 \int \big( \theta_1^2 - \theta_2^2 \big) \log \frac{|\theta_2|}{|\theta_1|} \, d\sigma < 0 . $$
So the kernel of $T_{ij}$ is a multiple of $x_i x_j |x|^{-n-2}$, as Section 4.1 said.

## Odd kernels

For an odd $\Omega$ there is a proof of the bound on $L^p$ that uses no smoothness at all. In polar coordinates the integral over the ray in the direction $\theta$ and the one over the ray in the direction $-\theta$ make together a Hilbert transform on a line. @fig:hcz-rotations shows how the lines of one direction fill the plane.

::: figure fig:hcz-rotations {fig=n13-hcz-rotations width=0.95}
Left: the line through $x$ in the direction $\theta$. The points $x - t\theta$ with $|t| < \varepsilon$ are cut out. Right: for a fixed $\theta$ the plane is the union of parallel lines, one for each $x'$ that is orthogonal to $\theta$. On each line $H_{\theta,\varepsilon}$ is the truncated Hilbert transform in the variable $s$ of $x = x' + s\theta$.
:::

::: theorem thm:hcz-rotations (Method of rotations) {lean="none: new; Mathlib has no singular integrals"}
Let $\Omega \in L^1(S^{n-1})$ be odd, $\Omega(-\theta) = -\Omega(\theta)$, let $K(x) = \Omega(x / |x|) |x|^{-n}$ and $1 < p < \infty$. For $f \in L^p(\mathbb{R}^n)$ and $\varepsilon > 0$ the integral $T_\varepsilon f(x)$ converges absolutely for almost every $x$, and $T_\varepsilon f$ converges in $L^p$ for $\varepsilon \to 0$. The limit $Tf$ satisfies
$$ \lVert Tf \rVert_p \le \frac\pi2 \, \lVert H \rVert_p \int_{S^{n-1}} |\Omega| \, d\sigma \ \lVert f \rVert_p , $$ {#eq:hcz-rotations}
where $\lVert H \rVert_p$ is the norm of the Hilbert transform on $L^p(\mathbb{R})$.
:::

::: proof
*One direction.* For a unit vector $\theta$ let
$$ H_{\theta,\varepsilon} f(x) = \frac1\pi \int_{|t| > \varepsilon} f(x - t\theta) \, \frac{dt}{t} . $$
Write $x = x' + s\theta$ with $x' \cdot \theta = 0$, and $f_{x'}(s) = f(x' + s\theta)$. By Tonelli's theorem $f_{x'} \in L^p(\mathbb{R})$ for almost every $x'$, and $H_{\theta,\varepsilon} f(x) = (H_\varepsilon f_{x'})(s)$. We integrate the $p$-th power of @eq:hcz-hilbert over $x'$. This gives $\lVert H_{\theta,\varepsilon} f \rVert_p \le h_p \lVert f \rVert_p$. By dominated convergence in $x'$, with the bound $(2 h_p)^p \lVert f_{x'} \rVert_p^p$,
$$ \lVert H_{\theta,\varepsilon} f - H_{\theta,\varepsilon'} f \rVert_p \to 0 , \qquad \lim_{\varepsilon \to 0} \lVert H_{\theta,\varepsilon} f \rVert_p = \Big( \int \lVert H f_{x'} \rVert_p^p \, dx' \Big)^{1/p} \le \lVert H \rVert_p \lVert f \rVert_p . $$ {#eq:hcz-direction}

*Minkowski's integral inequality.* Let $G$ be a Borel function of $x$ and $\theta$, and let $\mu$ be a finite measure on the sphere. Then
$$ \Big\lVert \int |G(\cdot, \theta)| \, d\mu(\theta) \Big\rVert_p \le \int \lVert G(\cdot, \theta) \rVert_p \, d\mu(\theta) . $$ {#eq:hcz-minkowski}
Let the right side be finite. For $h \ge 0$ with $\lVert h \rVert_{p'} \le 1$ Tonelli's theorem and Hölder's inequality bound the integral of $h \int |G| \, d\mu$ by the right side. Now use @lem:hip-converse.

*All directions.* The function $\frac{1}{|t|} 1_{\{|t| > \varepsilon\}}$ is in $L^{p'}(\mathbb{R})$. So $\int_{|t| > \varepsilon} |f(x - t\theta)| \frac{dt}{|t|} \le C \lVert f_{x'} \rVert_p$ by Hölder's inequality, and the norm of this function of $x$ in $L^p$ of a ball of radius $\rho$ is at most $C (2\rho)^{1/p} \lVert f \rVert_p$. By @eq:hcz-minkowski with $d\mu = |\Omega| d\sigma$, the integral of $|\Omega(\theta)| \, |f(x - t\theta)| \frac{1}{|t|}$ over $\theta$ and $|t| > \varepsilon$ is finite for almost every $x$. So polar coordinates and Fubini's theorem give, first with $\theta$ and then with $-\theta$ as the variable,
$$ T_\varepsilon f(x) = \int_{S^{n-1}} \Omega(\theta) \int_\varepsilon^\infty f(x - r\theta) \, \frac{dr}{r} \, d\sigma = - \int_{S^{n-1}} \Omega(\theta) \int_\varepsilon^\infty f(x + r\theta) \, \frac{dr}{r} \, d\sigma . $$
The mean of the two forms is
$$ T_\varepsilon f(x) = \frac\pi2 \int_{S^{n-1}} \Omega(\theta) \, H_{\theta,\varepsilon} f(x) \, d\sigma(\theta) . $$ {#eq:hcz-rotation-formula}
By @eq:hcz-minkowski, $\lVert T_\varepsilon f - T_{\varepsilon'} f \rVert_p \le \frac\pi2 \int |\Omega| \, \lVert H_{\theta,\varepsilon} f - H_{\theta,\varepsilon'} f \rVert_p \, d\sigma$. This tends to $0$ by dominated convergence, so the limit $Tf$ exists. In the same way $\lVert T_\varepsilon f \rVert_p \le \frac\pi2 \int |\Omega| \, \lVert H_{\theta,\varepsilon} f \rVert_p \, d\sigma$, and @eq:hcz-direction gives @eq:hcz-rotations in the limit.
:::

This is the **method of rotations**. The operator is a mean of Hilbert transforms, so its constant does not grow with the dimension if $\int |\Omega| \, d\sigma$ does not. For an even $\Omega$ the two rays would give the kernel $\frac{1}{|t|}$ on a line, which has no bound. The way out is to write an even operator with two odd ones, as the next section does for $T_{ij}$ and @exr:hcz-llogl does for rough kernels.

::: check chk:hcz-homogeneous
1. Compute @eq:hcz-symbol for $n = 1$ and $\Omega(\pm 1) = \pm \frac1\pi$.
2. Show that the symbol $m$ in @eq:hcz-symbol has mean $0$ over the sphere. So which operator has the symbol $1$?
3. Where does the proof of @thm:hcz-rotations use that $\Omega$ is odd?
:::
