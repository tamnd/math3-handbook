---
title: Exercises
---

$S$ is the unit circle and $D$ the closed unit disc in $\mathbb{R}^2$, both with the usual orientation.

::: exercise exr:curr-triple-segment {level=1}
Let $|p - q| = 2$ and $T = 3 [\![p, q]\!]$. Find $\partial T$, $\mathbf{M}(T)$ and $\mathbf{M}(\partial T)$. Give another integral current with the same boundary and compare the masses.
:::

::: exercise exr:curr-boundary-twice {level=1}
Show that $\partial \partial T = 0$ and $\operatorname{supp} \partial T \subset \operatorname{supp} T$ for every current $T$.
:::

::: exercise exr:curr-half-discs {level=1}
Let $D^+$ and $D^-$ be the upper and the lower half of $D$, and $T^\pm = \partial [\![D^\pm]\!]$. Compute the masses of $T^+$, $T^-$, $T^+ + T^-$ and $T^+ - T^-$.
:::

::: exercise exr:curr-comass-one-form {level=1}
Compute the comass of $\omega = x \, dy - y \, dx$ at each point of $\mathbb{R}^2$. Conclude that a closed curve in $D$ of length $\ell$ satisfies $\big| \int \omega \big| \le \ell$. When does equality hold for a curve that is run once?
:::

::: exercise exr:curr-comass-four {level=2}
Let $\varphi = \lambda \, dx^1 \wedge dx^2 + \mu \, dx^3 \wedge dx^4$ with $\lambda \ge \mu > 0$. Show with coordinates that $\varphi$ has the comass $\lambda$. Find all planes on which the value $\lambda$ is taken, for $\lambda > \mu$ and for $\lambda = \mu$.
:::

::: exercise exr:curr-infinite-mass {level=2}
Let $T(g \, dx) = g'(0)$ on $\mathbb{R}$.

1. Show that $T \in \mathcal{D}_1(\mathbb{R})$ has infinite mass. Find $\partial T$.
2. Find currents $T_j \to T$ of finite mass. What does @eq:curr-lsc say about $\mathbf{M}(T_j)$?
:::

::: exercise exr:curr-semicontinuity {level=2}
Let $T_j \to T$ in $\mathcal{D}_m(U)$, all of finite mass.

1. Show that $\lVert T \rVert(V) \le \liminf_j \lVert T_j \rVert(V)$ for every open $V \subset U$. Give an example with $T_j \ne 0$ and a strict inequality.
2. Let $\mathbf{M}(T_j) \to \mathbf{M}(T)$. Show that $\lVert T_j \rVert \to \lVert T \rVert$ weak-star.
:::

::: exercise exr:curr-constant-map {level=2}
Let $T \in \mathcal{D}_m(\mathbb{R}^n)$ have compact support, and let $f \colon \mathbb{R}^n \to \mathbb{R}^p$.

1. Find $f_\# T$ for a constant map $f = c$.
2. Show that $f_\# T = 0$ if $f$ is smooth and $Df$ has a rank below $m$ at every point.
3. Let $m \ge 1$, let $T$ be normal, and let $f$ be Lipschitz with $\mathcal{H}^m(f(\operatorname{supp} T)) = 0$. Show that $f_\# T = 0$.
:::

::: exercise exr:curr-cone-circle {level=2}
Let $T = [\![S]\!]$ in the plane $x_3 = 0$ of $\mathbb{R}^3$. Compute $C_a(T)$ and its mass for $a = 0$, for $a = (0, 0, h)$ and for $a = (\frac12, 0, 0)$. Compare with @cor:curr-cone.
:::

::: exercise exr:curr-circle-constancy {level=2}
Let $T \in \mathcal{D}_1(\mathbb{R}^2)$ have finite mass, support in $S$ and $\partial T = 0$.

1. Show that $T(g \eta) = 0$ for every $1$-form $\eta$ and $T(\varphi \, dg) = 0$ for every function $\varphi$, with $g(x) = |x|^2 - 1$.
2. Show that $T = c \, [\![S]\!]$ for a real number $c$.
3. Show that part 2 is false without finite mass. Look at $\partial R$ for $R(\varphi \, dx \wedge dy) = \int_S \varphi \, d\mathcal{H}^1$.
:::

::: exercise exr:curr-two-points {level=2}
Let $p, q \in \mathbb{R}^n$ with $|p - q| = d > 0$. Show that $\mathbf{F}([\![q]\!] - [\![p]\!]) = \min(2, d)$.
:::

::: exercise exr:curr-segment-slices {level=2}
Let $T = [\![(-2, 1), (2, 1)]\!]$ in $\mathbb{R}^2$ and $f(x) = |x|$. Compute $\langle T, f, r \rangle$ for $r \ne 1, \sqrt5$ and $\int \mathbf{M}(\langle T, f, r \rangle) \, dr$. Compare with both formulas of @sec:curr-slicing.
:::

::: exercise exr:curr-not-rectifiable {level=2}
Let $X \in C_c^\infty(\mathbb{R}^2; \mathbb{R}^2)$ and $T(\omega) = \int \langle \omega, X \rangle \, dx$. Compute $\mathbf{M}(T)$, $\partial T$ and $\mathbf{M}(\partial T)$. Show that $T$ is rectifiable only for $X = 0$. Find a field $X \ne 0$ with $\partial T = 0$.
:::

::: exercise exr:curr-grid-loops {level=2 compute=true}
Let $N = 1$ in @eq:curr-grid-price, and let $T$ be the boundary of a square of side $s \in \{1, 2, \dots\}$ that consists of squares of the grid.

1. Show that the minimum is $\min(s^2, 4s)$.
2. Remove from a square of side $6$ the square of side $2$ in its center. Use the program to find the minimum for the boundary of this ring. Explain the chain $B$.
:::

::: exercise exr:curr-zigzag {level=2}
Let $\gamma_k$ be the graph of the function on $[0, 1]$ with $k$ equal teeth, slopes $\pm 1$ and the value $0$ at the ends of each tooth. Let $T_k = [\![\gamma_k]\!]$, run from left to right. Find the limit $T$, a bound for $\mathbf{F}(T_k - T)$, and the weak-star limit of $\lVert T_k \rVert$. Compare it with $\lVert T \rVert$.
:::

::: exercise exr:curr-product-mass {level=3}
Let $T \in \mathcal{D}_m(\mathbb{R}^n)$ have finite mass. Show that $\mathbf{M}([\![0, 1]\!] \times T) = \mathbf{M}(T)$. Show first that $\lVert \partial_t \wedge \xi \rVert = \lVert \xi \rVert$ for the mass norms of $\xi \in \Lambda_m \mathbb{R}^n$ and of $\partial_t \wedge \xi \in \Lambda_{m+1}(\mathbb{R} \times \mathbb{R}^n)$.
:::

::: exercise exr:curr-lean {level=3 lean=true}
Work in Lean with Mathlib. For a linear functional `T` on the `(k+1)`-forms on a real normed space, define `boundary T` by `ω ↦ T (extDeriv ω)`. Prove that `boundary (boundary T) ω = 0` for each `k`-form `ω` of class `C^2`, and that `boundary T` is additive on differentiable forms.
:::

::: exercise exr:curr-flat-duality {level=4 source=federer1969}
Let $T \in \mathcal{D}_m(\mathbb{R}^n)$ have finite mass and compact support. Show that
$$ \mathbf{F}(T) = \sup \{ T(\omega) : \omega \in \mathcal{D}^m(\mathbb{R}^n), \ \sup \lVert \omega \rVert \le 1, \ \sup \lVert d\omega \rVert \le 1 \} . $$
Extend the functional $(\omega, d\omega) \mapsto T(\omega)$ to all pairs of continuous forms that vanish at infinity. Then make the supports compact.
:::

## Talk about it

1. A road map shows only where roads are. A current also shows directions and lanes. What does the boundary of a current say about traffic?
2. Which of the three numbers $\mathbf{M}(T)$, $\mathbf{M}(\partial T)$ and $\mathbf{F}(T)$ can jump in a limit, and in which direction?
3. When is it good that opposite sheets cancel, and when does it lose what you want to see?

Project: draw two closed curves on squared paper as chains on the grid. Compute the flat norm of their difference with the program for several sizes of the grid. Which parts are filled, and which are kept?
