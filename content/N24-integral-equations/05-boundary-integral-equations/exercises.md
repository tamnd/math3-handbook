---
title: Exercises
---

::: exercise exr:layr-gauss-circle {level=1}
Let $\Gamma$ be the unit circle, $x = (\rho, 0)$ with $\rho \ge 0$, and $y = (\cos\theta, \sin\theta)$.

1. Show that for $y \ne x$
$$ \frac{\partial \Phi(x - y)}{\partial n(y)} = - \frac{1}{4\pi} \Big( 1 + \frac{1 - \rho^2}{1 - 2\rho\cos\theta + \rho^2} \Big) . $$
2. Prove @lem:layr-gauss for this curve. Use that the kernel of Poisson for the unit disc has the integral 1.
:::

::: exercise exr:layr-double-cosine {level=1}
Let $\Gamma$ be the unit circle and $\varphi = \cos\theta$.

1. Find $D\varphi$ inside and outside.
2. Compute the normal derivative of $D\varphi$ on $\Gamma$ from inside and from outside. What do you notice?
:::

::: exercise exr:layr-circle-kernel {level=1}
Let $\Gamma$ be a circle of radius $r$.

1. From each point of a circle that is not on the arc, an arc of length $\ell$ is seen under the same angle, one half of the angle at the center. Find $k(x, y)$ from this fact and @eq:layr-angle without another computation.
2. Write down the matrix of @alg:layr-dirichlet with $N$ nodes for this circle, and solve the system for all data $f_0, \dots, f_{N-1}$.
:::

::: exercise exr:layr-single-constant {level=1}
Let $\Gamma$ be the circle of radius $r$ around 0 and $\psi = 1$.

1. Find $S_0\psi$ in the whole plane. Use the total charge and the value at the center.
2. For which $r$ is $S_0\psi = 0$ on $\Gamma$?
3. Check the jump of the normal derivative.
:::

::: exercise exr:layr-graph {level=2}
A part of $\Gamma$ is the graph $y_2 = q(y_1)$ of a function $q$ of class $C^2$, and $\Omega$ is below the graph.

1. Let $x = (s, q(s))$ and $y = (t, q(t))$. Show that
$$ k(x, y) \, \sqrt{1 + q'(t)^2} = \frac{q(s) - q(t) - q'(t)(s - t)}{2\pi \, \big( (s - t)^2 + (q(s) - q(t))^2 \big)} , \qquad s \ne t . $$
2. Find the limit for $s \to t$ from this formula. Compare it with $-\frac{\kappa}{4\pi}$.
3. Compute the function of part 1 for $q(t) = t^2$.
:::

::: exercise exr:layr-limit-infinity {level=2}
Let $v$ be a bounded harmonic function for $|x| > \rho$.

1. Show that $v$ has a limit $c$ at infinity, and that $|v(x) - c| \le \frac{A}{|x|}$ and $|\nabla v(x)| \le \frac{A}{|x|^2}$ for large $|x|$. Use @thm:layr-exterior for a circle.
2. Show that $c$ is the mean of $v$ over the circle $|x| = R$ for each $R > \rho$.
3. Give a harmonic function $v$ for $|x| > 1$ that has no limit at infinity but satisfies $\frac{v(x)}{|x|} \to 0$.
:::

::: exercise exr:layr-total-charge {level=2}
Let $\psi \in C(\Gamma)$ and $Q = \int_\Gamma \psi \, ds$.

1. Show that $Q = - \lim_{|x| \to \infty} \frac{2\pi \, S_0\psi(x)}{\log|x|}$.
2. Show that $Q = - \int_{|x| = R} \nabla S_0\psi \cdot \frac xR \, ds$ for each $R$ such that $\Gamma$ is inside the circle. There is no limit in this formula.
3. Let $Q = 0$ and $p = \int_\Gamma y \, \psi(y) \, ds(y) \in \mathbb{C}^2$. Show that $S_0\psi(x) = \frac{p \cdot x}{2\pi |x|^2} + O(|x|^{-2})$ as $|x| \to \infty$. Check this for $\psi = \cos\theta$ on the unit circle.
:::

::: exercise exr:layr-circle-fourier {level=2}
Let $\Gamma$ be the circle of radius $r$ around 0, and let $f(\theta) = \sum_{n \in \mathbb{Z}} c_n e^{in\theta}$ with $\sum |c_n| < \infty$.

1. Solve $(K - \frac12)\varphi = f$ by comparing the Fourier coefficients.
2. Show that the function $D\varphi$ for $\varphi = e^{in\theta}$, $n \ne 0$, is $-\frac12 \big( \frac{\rho}{r} \big)^{|n|} e^{in\theta}$ at the point with the polar coordinates $\rho < r$ and $\theta$. Write the solution of the Dirichlet problem as a series.
3. Let $c_0 = 0$. Solve the Neumann problem with $\partial_n^{\mathrm{in}} u = f$ in the same way.
:::

::: exercise exr:layr-outer-representation {level=2}
Let $u$ be harmonic and bounded in $\Omega'$ with a normal derivative $\partial_n u = \partial_n^{\mathrm{ex}} u$ from outside, and let $c$ be its limit at infinity (@exr:layr-limit-infinity).

1. Show that
$$ \int_\Gamma \Big( u(y) \, \frac{\partial \Phi(x - y)}{\partial n(y)} - \Phi(x - y) \, \partial_n u(y) \Big) \, ds(y) = \begin{cases} u(x) - c & \text{for } x \in \Omega' , \\ -c & \text{for } x \in \Omega . \end{cases} $$
2. Let $c = 0$, and let $w$ be harmonic in $\Omega$ with a normal derivative from inside and with $w = u$ on $\Gamma$. Show that $S_0\psi$ with $\psi = \partial_n^{\mathrm{in}} w - \partial_n^{\mathrm{ex}} u$ is $w$ in $\Omega$ and $u$ in $\Omega'$.
:::

::: exercise exr:layr-ellipse-operator {level=2}
Let $0 \le q < 1$, and let $\Gamma$ be the ellipse with the points $e^{it} + q e^{-it}$ in the complex plane. Its half axes are $1 + q$ and $1 - q$.

1. Let $P_n(z)$, $n \ge 1$, be the polynomial with $P_n \big( \zeta + \frac q\zeta \big) = \zeta^n + \big( \frac q\zeta \big)^n$ for $\zeta \ne 0$. Find $P_1$, $P_2$ and $P_3$. Why does $P_n$ exist for all $n$?
2. Show that $D \cos nt = -\frac12 \operatorname{Re} P_n$ and $D \sin nt = - \frac12 \operatorname{Im} P_n$ in $\Omega$.
3. Now let $\Gamma$ be the ellipse with the half axes 2 and 1, and let $f = e^{x_1} \cos x_2$. Show that $m(f) = \sum_{k \ge 0} \frac{(3/4)^k}{(k!)^2}$ and compute this number.
:::

::: exercise exr:layr-dilation {level=2}
Let $r > 0$ and $r\Gamma = \{ rx : x \in \Gamma \}$.

1. Show that $r\Gamma$ and $\Gamma$ have the same operator $K$, if we compare the density $\varphi(x)$ on $\Gamma$ with the density $\varphi(x/r)$ on $r\Gamma$.
2. Find the equilibrium density of $r\Gamma$, and show that $c(r\Gamma) = r \, c(\Gamma)$.
3. A curve has the capacity $.5$ if lengths are measured in meters. For which unit of length does the equation $S_0\psi = 1$ have no solution on this curve?
:::

::: exercise exr:layr-two-circles {level=2}
A cable has an inner conductor with the boundary $|x| = r$ and an outer conductor with the boundary $|x| = R$, where $r < R$. The charge $Q$ is on the first circle, and the charge $-Q$ on the second one, both with a constant density.

1. Find the potential $v$, the sum of the two single layer potentials, in the whole plane.
2. Compute the energy $\int_{\mathbb{R}^2} |\nabla v|^2 \, dx$ directly and as $\int \psi v \, ds$ over both circles.
:::

::: exercise exr:layr-positive {level=3}
1. Let $c(\Gamma) < 1$. Show that $\int_\Gamma \psi \, \overline{S_0\psi} \, ds > 0$ for each $\psi \in C(\Gamma)$ with $\psi \ne 0$. Write $\psi = a\psi_0 + \chi$ with $\int_\Gamma \chi \, ds = 0$.
2. What remains true for $c(\Gamma) = 1$ and for $c(\Gamma) > 1$?
3. $S_0$ is a compact self-adjoint operator on $L^2(\Gamma)$, and its eigenfunctions with eigenvalues that are not 0 are continuous by @lem:fdet-regularity. How many negative eigenvalues does it have for $c(\Gamma) < 1$ and for $c(\Gamma) > 1$?
:::

::: exercise exr:layr-robin {level=3}
A body loses heat through its boundary, and the loss is proportional to the temperature there. This gives the problem of Robin: $\Delta u = 0$ in $\Omega$ and $\partial_n^{\mathrm{in}} u + hu = g$ on $\Gamma$, where $g, h \in C(\Gamma)$ and $h > 0$.

1. Show that there is at most one solution $u$.
2. Let $c(\Gamma) \ne 1$. Put $u = S_0\psi$, find an equation for $\psi$, and show that it has exactly one solution for each $g$.
3. Let $c(\Gamma) = 1$. Show that $u = S_0\psi + \int_\Gamma \psi \, ds$ gives an equation with exactly one solution.
:::

::: exercise exr:layr-hole {level=3}
Let $\Gamma_1$ and $\Gamma_2$ be two closed curves of class $C^2$, with $\Gamma_2$ inside $\Gamma_1$. Let $\Omega$ be the region between them, $\Gamma = \Gamma_1 \cup \Gamma_2$, and let $n$ be the normal that points out of $\Omega$. So on $\Gamma_2$ it points into the hole. The jump relations hold on $\Gamma$ with the same signs, because the potential of one curve is smooth near the other one.

1. Let $\varphi = 1$ on $\Gamma_2$ and $\varphi = 0$ on $\Gamma_1$. Show that $(K - \frac12)\varphi = 0$.
2. Show that the null spaces of $K - \frac12$ and $K' - \frac12$ have the dimension 1. Look at the values of $S_0\psi$ in the hole.
3. Let $z$ be a point in the hole. Show that the equation
$$ \big( K - \tfrac12 \big) \varphi + \Big( \int_{\Gamma_2} \varphi \, ds \Big) \log|x - z| = f(x) , \qquad x \in \Gamma , $$
has exactly one solution for each $f \in C(\Gamma)$, and use it to solve the Dirichlet problem in $\Omega$. For the uniqueness compute the flux through a curve around the hole.
:::

::: exercise exr:layr-circle-spectrum {level=3}
Let $\Gamma$ be the circle of radius $r$ around 0.

1. Show with the kernel that $-\frac12$ and 0 are the only eigenvalues of $K$ and $K'$, and find the eigenspaces.
2. Give a second proof with energies. Let $\int_\Gamma \psi \, ds = 0$ and $v = S_0\psi$. Show that $v(x^*) = v(x)$ for $x^* = \frac{r^2 x}{|x|^2}$, $x \neq 0$, and deduce that the energy of $v$ inside is equal to the energy outside.
3. Among all ellipses, which ones have only these two eigenvalues?
:::

::: exercise exr:layr-rank-one {level=4}
Let $\Gamma$ be a closed curve of class $C^2$, and suppose that the range of $K$ on $C(\Gamma)$ has the dimension 1. Prove that $\Gamma$ is a circle.
:::

::: exercise exr:layr-star {level=2 compute=true}
Let $\Gamma$ be the curve $\gamma(\theta) = (1 + .3 \cos 5\theta) \, (\cos\theta, \sin\theta)$, and let $f = e^{x_1} \cos x_2$.

1. Make the table of @sec:layr-opening for this curve, with the points $(.5, .3)$ and $(1.2, 0)$ and with $N = 16, 32, 64, 128, 256$.
2. At $(.5, .3)$ the ellipse needed 64 nodes for an error of $10^{-10}$. How many nodes are needed here? What is different on this curve?
3. Compute the errors at $(0, 0)$ too. Why are they smaller?
:::

::: exercise exr:layr-lean {level=2 lean=true}
A polygon with the corners $z_0, z_1, \dots, z_{n-1}$ in $\mathbb{C}$ is seen from a point $x$ that is not on it. Put $w_j = z_j - x$ and $w_n = w_0$. The side from $z_j$ to $z_{j+1}$ is seen under the angle $\arg \frac{w_{j+1}}{w_j} \in (-\pi, \pi)$. Prove in Lean:

1. If all $w_j \ne 0$, then $\sum_{j=0}^{n-1} \arg \frac{w_{j+1}}{w_j} = 2\pi k$ with an integer $k$.
2. If $n = 3$ and the three angles are positive, then their sum is $2\pi$.

The point $x$ is then inside the triangle, and part 2 is the first case of @lem:layr-gauss.
:::

## Talk about it

1. A program with a grid inside the region finds the temperature at all points of the grid. The method of this chapter finds a density on the edge first. In which situation would you use which program?
2. The proof for the problem inside looks at a function outside. Tell the story of this proof to a friend, with charges and without formulas.
3. The capacity of a segment is one quarter of its length, and it is positive although the segment has no area. Which other sets without area could still have a positive capacity?
