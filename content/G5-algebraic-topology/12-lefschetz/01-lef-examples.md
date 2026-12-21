---
title: Counting fixed points
---

A point $x$ is a fixed point of a map $f \colon X \to X$ if $f(x) = x$. Brouwer's theorem (@cor:exc-brouwer) says that each map of the disc $D^n$ has one. This section counts the fixed points of some maps of circles, spheres and tori, and compares the counts with traces on homology.

## Powers of the circle

Let $f_d \colon S^1 \to S^1$ be $f_d(z) = z^d$ for an integer $d$. A fixed point is a root of $z^d = z$, that is, $z = 0$ or $z^{d-1} = 1$ for $z \neq 0$. On the circle only the second case occurs. For $d \neq 1$ the equation $z^{d-1} = 1$ has the $|d - 1|$ roots of unity of order dividing $|d - 1|$. So
$$ \# \{ z \in S^1 : z^d = z \} = |d - 1| \qquad (d \neq 1) . $$
For $d = 1$ every point is fixed.

@fig:lef-opening shows the case $d = 3$ on angles. The graph of $t \mapsto 3 t$ modulo $1$ has three branches of slope $3$, and the diagonal crosses the first and the second. At each crossing the graph passes from below the diagonal to above it. Now look at homology. The map $f_d$ acts on $H_0(S^1) \cong \mathbb{Z}$ by $1$ and on $H_1(S^1) \cong \mathbb{Z}$ by $d$ (@def:cell-degree). The alternating sum of these two numbers is $1 - d$, and its absolute value is the count. For $d = 0$ the map is constant, with the one fixed point $1$, and $1 - 0 = 1$. For $d = -1$ the map is $z \mapsto \bar{z}$, with the fixed points $\pm 1$, and $1 - (-1) = 2$.

## Rotations and reflections of the sphere

Let $\rho \colon S^2 \to S^2$ be the rotation by an angle $\theta$ about the third axis, with $0 < \theta < 2 \pi$. A point $x$ is fixed when it lies on the axis, so $\rho$ has the two fixed points $(0, 0, \pm 1)$, the poles (@fig:lef-rotation). The rotation is homotopic to the identity, by the rotations by $s \theta$ for $0 \le s \le 1$. So it acts by $1$ on $H_0$ and on $H_2$, and the alternating sum is $1 + 1 = 2$.

::: figure fig:lef-rotation {fig=g5-lef-rotation width=0.8}
(a) A rotation $\rho$ of the sphere about the vertical axis. The circles of latitude turn into themselves, and only the poles $N$ and $S$ stay fixed. (b) The antipodal map $a$ sends each point to the opposite one and has no fixed point.
:::

The antipodal map $a(x) = -x$ has no fixed point at all. On $H_2(S^2)$ it acts by $\deg a = -1$ (@prop:cell-antipodal), so the alternating sum is $1 - 1 = 0$. The reflection $r(x_1, x_2, x_3) = (x_1, x_2, -x_3)$ fixes the equator, a whole circle, and it has degree $-1$ too. So a sum of $0$ does not mean that there is no fixed point. A sum that is not $0$ will force one.

## Translations of the torus

Let $T^2 = \mathbb{R}^2 / \mathbb{Z}^2$, and let $\tau(x) = x + c$ for a vector $c \notin \mathbb{Z}^2$. Then $\tau(x) = x$ would mean $c \in \mathbb{Z}^2$, so $\tau$ has no fixed point. It is homotopic to the identity by the translations by $s c$, so it acts as the identity on $H_0 \cong \mathbb{Z}$, $H_1 \cong \mathbb{Z}^2$ and $H_2 \cong \mathbb{Z}$. The alternating sum of the traces is $1 - 2 + 1 = 0$, the Euler characteristic of the torus.

## Traces

The examples use the trace $\operatorname{tr} A$ of a square matrix, the sum of its diagonal entries (@def:trace). Similar matrices have the same trace (@prop:similar-trace), so the trace of a linear map $\varphi \colon V \to V$ of a vector space of finite dimension is well defined. We use three more rules.

1. $\operatorname{tr}(A B) = \operatorname{tr}(B A)$ for an $m \times n$ matrix $A$ and an $n \times m$ matrix $B$ (@exr:trace-ab).
2. If $W \subseteq V$ is a subspace with $\varphi(W) \subseteq W$, and $\bar{\varphi}$ is the map induced on $V / W$, then $\operatorname{tr} \varphi = \operatorname{tr} \varphi|_W + \operatorname{tr} \bar{\varphi}$.
3. The trace of an integer matrix is an integer.

Rule 2 follows from a basis of $W$ extended to a basis of $V$. In it the matrix of $\varphi$ is block upper triangular, with the blocks of $\varphi|_W$ and $\bar{\varphi}$ on the diagonal.

::: check chk:lef-examples
1. Find the fixed points of $z \mapsto z^{-2}$ on $S^1$, and compare their number with $1 - d$.
2. Find a map $S^2 \to S^2$ homotopic to the identity with exactly one fixed point.
3. Let $\varphi$ be the linear map of $\mathbb{Q}^3$ that sends $e_1 \mapsto e_1 + e_2$, $e_2 \mapsto 2 e_2$, $e_3 \mapsto e_1 + e_3$. Compute $\operatorname{tr} \varphi$ with rule 2 for $W$ spanned by $e_1$ and $e_2$.
:::
