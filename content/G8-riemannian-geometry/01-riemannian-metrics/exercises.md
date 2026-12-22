---
title: Exercises
---

::: exercise exr:rmet-sphere-matrix {level=1}
Compute the matrix $(g_{ij})$ of the round metric of $S^2$ in the spherical coordinates $(\theta, \varphi) \mapsto (\sin\theta\cos\varphi, \sin\theta\sin\varphi, \cos\theta)$. Then find the matrix in the stereographic coordinates $u + iv = \cot\frac{\theta}{2} \, e^{i\varphi}$ by @eq:rmet-change.
:::

::: exercise exr:rmet-three-circles {level=1}
Compute the length of the circle of the points at the distance $1$ from a point in $S^2$, in $\mathbb{R}^2$ and in $\mathbb{H}^2$.
:::

::: exercise exr:rmet-saddle {level=1}
The graph of $z = xy$ in $\mathbb{R}^3$ gives a metric on $\mathbb{R}^2$ by $(x, y) \mapsto (x, y, xy)$. Find $(g_{ij})$ and the density $\sqrt{\det(g_{ij})}$.
:::

::: exercise exr:rmet-double-sine {level=1}
Is the metric $dr^2 + \sin^2(2r) \, d\theta^2$, $0 < r < \frac{\pi}{2}$, smooth at $r = 0$? Which cone does it look like near $r = 0$?
:::

::: exercise exr:rmet-inversion {level=2}
Let $\iota(x) = \frac{x}{|x|^2}$ on $\mathbb{R}^n \setminus \{0\}$, and let $\bar{g}$ be the flat metric. Show that $\iota^*\bar{g} = |x|^{-4} \bar{g}$. Find a function $u$ on $\mathbb{R}^n \setminus \{ 0 \}$ such that $\iota$ is an isometry of $e^{2u}\bar{g}$.
:::

::: exercise exr:rmet-ball-volume {level=2}
Show that a ball of radius $r$ in $\mathbb{H}^3$ has the volume $\pi(\sinh 2r - 2r)$. Compare it with the ball in $\mathbb{R}^3$ for small $r$ and for $r = 2$.
:::

::: exercise exr:rmet-lens-volume {level=2}
Show that the lens space $L(p, q)$, with the metric of @sec:rmet-quotients, has the volume $\frac{2\pi^2}{p}$. Conclude that $L(p, q)$ and $L(p', q')$ are not isometric if $p \ne p'$.
:::

::: exercise exr:rmet-product-composition {level=2}
1. Let $\pi_i \colon M_i \to N_i$, $i = 1, 2$, be Riemannian submersions. Show that $\pi_1 \times \pi_2$ is one for the product metrics.
2. Let $\pi \colon M \to N$ and $\rho \colon N \to P$ be Riemannian submersions. Show that $\rho \circ \pi$ is one.
:::

::: exercise exr:rmet-hopf-volume {level=2}
On $S^3$ use the coordinates $(z_1, z_2) = (\cos\chi \, e^{i\alpha}, \sin\chi \, e^{i\beta})$ with $0 < \chi < \frac{\pi}{2}$ and $0 < \alpha, \beta < 2\pi$. Find the metric and the volume of $S^3$. Then compute the area of $\mathbb{C}P^1$ in the coordinates $\chi$ and $\alpha - \beta$, and check @prop:rmet-submersion-volume for the Hopf map.
:::

::: exercise exr:rmet-torus-isometries {level=3}
Let $\Lambda \subset \mathbb{R}^2$ be a lattice with a reduced basis $a, b$ (@eq:rmet-reduced) such that $0 < 2\langle a, b \rangle < |a|^2 < |b|^2$. Show that each isometry of $\mathbb{R}^2/\Lambda$ comes from a map $x \mapsto \pm x + c$. What changes for a rectangular lattice, with $\langle a, b \rangle = 0$, and for a rhombic one, with $2\langle a, b \rangle = |a|^2$ or $|a| = |b|$?
:::

::: exercise exr:rmet-sl2 {level=3}
Show that $SL(2, \mathbb{R})$ has no bi-invariant Riemannian metric.
:::

::: exercise exr:rmet-so3-invariant {level=3}
Let $g$ be a Riemannian metric on $S^2$ such that each rotation in $SO(3)$ is an isometry. Show that $g$ is a constant multiple of the round metric.
:::

::: exercise exr:rmet-berger {level=3}
Let $X_1 = \begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix}$, $X_2 = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ and $X_3 = \begin{pmatrix} 0 & i \\ i & 0 \end{pmatrix}$, a basis of the tangent space of $SU(2)$ at the unit element.

1. Show that each left-invariant metric on $SU(2)$ is isometric to a left-invariant metric for which $X_1, X_2, X_3$ are orthogonal. So up to isometry the metric is given by the three positive numbers $|X_1|, |X_2|, |X_3|$.
2. The Berger metrics are those with $|X_1| = \epsilon$ and $|X_2| = |X_3| = 1$. Show that the right translations by the diagonal matrices of $SU(2)$ are isometries, and that $\frac12 H$ is a Riemannian submersion onto $S^2(\frac12)$ for each $\epsilon$. Find the length of the fibres.
:::

::: exercise exr:rmet-cpn-isotropic {level=3}
Show that each matrix of $U(n + 1)$ gives an isometry of $\mathbb{C}P^n$ with the Fubini-Study metric. Show that these isometries are transitive on the unit tangent vectors, so that $\mathbb{C}P^n$ is homogeneous and isotropic.
:::

::: exercise exr:rmet-isothermal {level=4 source=gauss1825}
Let $g = E \, dx^2 + 2F \, dx \, dy + G \, dy^2$ be a metric with real analytic coefficients near $0 \in \mathbb{R}^2$, and let $W = \sqrt{EG - F^2}$. Show that there are coordinates $(u, v)$ near $0$ in which $g = \lambda(du^2 + dv^2)$ with a positive function $\lambda$. You may use that a differential equation $\frac{dx}{dy} = \varphi(x, y)$ with a complex analytic $\varphi$ has solutions near $0$ that depend analytically on $y$ and on the initial value.
:::

::: exercise exr:rmet-revolution {level=4 source=engman2004}
Let $g = dr^2 + f(r)^2 d\theta^2$, $0 < r < L$, be a metric that closes to a smooth metric on $S^2$, as in @sec:rmet-warped. For a smooth function $z$ on $(0, L)$ let $F(r, \theta) = (f(r)\cos\theta, f(r)\sin\theta, z(r))$.

1. Show that $F$ induces the metric $g$ exactly if $z'^2 = 1 - f'^2$. So $|f'| \le 1$ is necessary for such a surface.
2. Suppose that $K > 0$ at both centres. Show that there is an $F$ with $z' > 0$ that induces $g$ and whose image, together with the two centres, is a smooth compact surface, exactly if $|f'| < 1$ on $(0, L)$.
3. Show that $\int_{r < s} K \, dV_g = 2\pi(1 - f'(s))$. Give a metric $g$ for which there is no $F$.
:::

::: exercise exr:rmet-grid-error {level=2 compute=true}
Compute the distance from $(-1, 1)$ to $(1, 1)$ in the half-plane by @alg:rmet-length-grid with $m = 5$ on the square $[-1.25, 1.25] \times [0.5, 3]$ with $50$, $100$ and $200$ steps on a side. Compare with $\operatorname{arcosh} 3$. Then take $m = 10$ with $200$ steps. By which factor does the error become smaller?
:::

::: exercise exr:rmet-lean-speed {level=2 lean=true}
The curve $c(t) = \big( \frac{2t}{1 + t^2}, \frac{1 - t^2}{1 + t^2} \big)$ runs on the unit circle. Show by hand that its speed is $\frac{2}{1 + t^2}$. Then prove in Lean that the two coordinates have the derivatives that you found, and that the sum of the squares of these is $\big( \frac{2}{1 + t^2} \big)^2$.
:::

## Talk about it

- An animal lives on a flat torus, and it can measure lengths, angles and triangles only within one metre. Which measurements would tell it that its world is not a plane? How far must it walk?
- Which of the metrics in this chapter can you see as surfaces in the room around you? For which of them is a picture not possible, and what do you use in its place?
