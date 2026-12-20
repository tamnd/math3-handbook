---
title: The dual of $C(K)$
---

N3, Chapter 14 promised that N7 describes the dual of $C(K)$ by measures. N6 has done the work. For a compact Hausdorff space $K$, each continuous function vanishes at infinity, so $C(K) = C_0(K)$, and @thm:rmk-dual gives the dual.

Each $f \in C(K)^*$ is $f = \Lambda_\nu$ for exactly one signed Radon measure $\nu$ on $K$, where
$$ \Lambda_\nu(u) = \int_K u \, d\nu , \qquad \lVert \Lambda_\nu \rVert = |\nu|(K) . $$
Here $|\nu|$ is the total variation of $\nu$ (@def:radn-total-variation). The signed Radon measures on $K$ form a vector space, and $|\nu|(K)$ is a norm on it. So the theorem says that $\nu \mapsto \Lambda_\nu$ is a linear bijection onto $C(K)^*$ that keeps norms. As for $c_0$, we say that the dual of $C(K)$ is the space of signed Radon measures on $K$ with the total variation norm.

The letter $K$ in this section is a compact space, not the operator of the string.

## Point masses and densities

Two kinds of measures give most examples. A point mass $\delta_c$ gives the evaluation $u \mapsto u(c)$, of norm $1$. A density $w \in L^1(K, \mu)$ against a positive measure $\mu$ gives $u \mapsto \int u \, w \, d\mu$, of norm $\int |w| \, d\mu$ (@prop:radn-density-parts). A sum of the two kinds adds the norms, when the point masses sit at points of $\mu$-measure $0$, since then the measures are mutually singular.

::: example ex:bop-two-points (The difference of two values)
On $C[0, 1]$, let $f(u) = u(0) - u(1)$. Then $f = \Lambda_\nu$ with $\nu = \delta_0 - \delta_1$, and $|\nu| = \delta_0 + \delta_1$. So $\lVert f \rVert = 2$. The norm is attained: $u(x) = 1 - 2x$ has $\lVert u \rVert_\infty = 1$ and $f(u) = 2$.
:::

Positive functionals are simpler still. If $f(u) \ge 0$ for each $u \ge 0$, then its measure is positive, and $\lVert f \rVert = \nu(K) = f(1)$. The constant $1$ attains the norm.

## Functions of bounded variation

On $[a, b]$ there is an older form of the same theorem. Riesz proved in 1909 that each $f \in C[a, b]^*$ is a Riemann-Stieltjes integral $f(u) = \int_a^b u \, d\alpha$ for some $\alpha$ of bounded variation, with $V_a^b(\alpha) = \lVert f \rVert$ (@thm:bv-riesz, [@riesz1909]). The measure and the function are linked by $\alpha(x) = \nu([a, x])$ for $x > a$ and $\alpha(a) = 0$. So $\alpha$ is continuous from the right inside $(a, b)$. A jump of $\alpha$ is a point mass of $\nu$, and a part where $\alpha$ is smooth is a density $\alpha'$.

::: example ex:bop-variation (A jump and a slope)
On $C[0, 1]$, let $f(u) = \int_0^1 u(x) \, dx - u(\frac12)$. Its measure is $\nu = m - \delta_{1/2}$, where $m$ is Lebesgue measure, and its function is
$$ \alpha(x) = x \ \text{ for } 0 \le x < \tfrac12 , \qquad \alpha(x) = x - 1 \ \text{ for } \tfrac12 \le x \le 1 . $$
@fig:bop-variation shows $\alpha$. Its variation is $\frac12 + 1 + \frac12 = 2$, so $\lVert f \rVert = 2$. This norm is not attained. If $|u| \le 1$ and $f(u) = 2$, then $u = 1$ almost everywhere and $u(\frac12) = -1$, which no continuous $u$ does. A continuous $u$ that is $1$ except on a short interval around $\frac12$, where it dips to $-1$, gives values of $f(u)$ close to $2$.
:::

::: figure fig:bop-variation {fig=n7-bop-variation width=0.7}
The function $\alpha$ of the functional $u \mapsto \int_0^1 u - u(\frac12)$ on $[0, 1]$. It rises with slope $1$, the density of Lebesgue measure, and it jumps down by $1$ at $x = \frac12$, the point mass $-\delta_{1/2}$. Its total variation is $2$, the norm of the functional.
:::

A functional $u \mapsto \int u \, w \, dm$ with $w \in L^1[0, 1]$ attains its norm exactly when a continuous $u$ with $|u| \le 1$ equals the sign of $w$ almost everywhere on the set where $w \ne 0$. For $w = \mathbb{1}_{[0, 1/2]} - \mathbb{1}_{(1/2, 1]}$ the norm is $1$, and a continuous $u$ with $|u| \le 1$ would have to jump from $1$ to $-1$ at $\frac12$.

The dual of $C[0, 1]$ is much larger than $C[0, 1]$ itself. It contains $L^1[0, 1]$ as the measures with a density, and it contains every point mass. Two different point masses have the distance $\lVert \delta_s - \delta_t \rVert = 2$. So the dual has an uncountable set of points at the distance $2$ from each other, and it is not separable, although $C[0, 1]$ is. Chapter 7 studies the weak* topology on this dual, in which $\delta_t \to \delta_s$ as $t \to s$.

::: check chk:bop-measures
1. Find the norm of $u \mapsto u(0) + u(\frac12) + u(1)$ on $C[0, 1]$, and a $u$ that attains it.
2. Find the norm of $u \mapsto \int_0^1 x \, u(x) \, dx - u(1)$ on $C[0, 1]$. Is it attained?
3. Let $f$ be positive on $C[0, 1]$. Why is $\lVert f \rVert = f(1)$?
:::
