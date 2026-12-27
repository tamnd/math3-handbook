---
title: Exercises
---

::: exercise exr:cano-quarter-turn {level=1}
Show that $(q, p) \mapsto (p, -q)$ is a canonical map of $\mathbb{R}^{2n}$. Which map do you get if you apply it twice?
:::

::: exercise exr:cano-squares {level=1}
Compute $\{q^2, p^2\}$ for $n = 1$ from @eq:cano-bracket-coordinates, and check @eq:cano-square-bracket.
:::

::: exercise exr:cano-scaling {level=1}
Let $c \ne 0$. Show that $(q, p) \mapsto (cq, p/c)$ is canonical. For which $a, b$ is $(q, p) \mapsto (aq, bp)$ canonical?
:::

::: exercise exr:cano-bracket-rules {level=2}
Prove @prop:cano-bracket-rules from @eq:cano-bracket-derivative.
:::

::: exercise exr:cano-angular {level=2}
Prove @prop:cano-angular-brackets. First show that $\{\mathbf{a} \cdot \mathbf{M}, \mathbf{b} \cdot \mathbf{q}\} = (\mathbf{a} \times \mathbf{b}) \cdot \mathbf{q}$ for constant vectors $\mathbf{a}$ and $\mathbf{b}$.
:::

::: exercise exr:cano-linear {level=2}
Prove @prop:cano-linear.
:::

::: exercise exr:cano-euler-canonical {level=2}
Prove @prop:cano-euler-canonical.
:::

::: exercise exr:cano-verlet-composition {level=2}
Write the step $S_h$ of @eq:cano-verlet as a composition of three canonical maps, and prove @prop:cano-verlet-canonical.
:::

::: exercise exr:cano-log-map {level=2}
On $q > 0$, $0 < p < \pi$ let $Q = \ln(\sin p/q)$ and $P = q\cot p$. Show that $(q, p) \mapsto (Q, P)$ is canonical and injective.
:::

::: exercise exr:cano-polar-lift {level=2}
Let $h(x, y) = (r, \theta)$ be polar coordinates on the plane without the half-line $y = 0$, $x \le 0$. Show that the cotangent lift gives $p_r = (xp_x + yp_y)/r$ and $p_\theta = xp_y - yp_x$. Write $\frac12(p_x^2 + p_y^2)$ in the new coordinates.
:::

::: exercise exr:cano-jacobi {level=3}
Prove @thm:cano-jacobi-identity in two ways.

1. Apply @eq:cano-bracket-fields to a function $h$.
2. Work in canonical coordinates, without @eq:cano-bracket-fields. Show that each term of the sum contains exactly one second derivative. Then show that no second derivative of $f$ is left, and use the symmetry of the sum.
:::

::: exercise exr:cano-characterization {level=3}
Prove @thm:cano-characterization. For the step from brackets to forms, use @prop:cano-fields.
:::

::: exercise exr:cano-darboux-planar {level=3}
Prove @prop:cano-darboux-planar. Show with an example that $dX \wedge dY = \sigma$ can fail to give a chart if $f$ has a zero.
:::

::: exercise exr:cano-kepler-algebra {level=3}
Prove @prop:cano-kepler-algebra. Write $m\mathbf{A} = \mathbf{W} - mk\,\mathbf{u}$ with $\mathbf{W} = \lvert\mathbf{p}\rvert^2\mathbf{q} - (\mathbf{q} \cdot \mathbf{p})\mathbf{p}$ and $\mathbf{u} = \mathbf{q}/\lvert\mathbf{q}\rvert$. For the last claim, use the matrices
$$ R(\mathbf{a}, \mathbf{b}) = \begin{pmatrix} \hat{\mathbf{a}} & \mathbf{b} \\ -\mathbf{b}^{\mathsf T} & 0 \end{pmatrix} , \qquad \hat{\mathbf{a}}\mathbf{x} = \mathbf{a} \times \mathbf{x} . $$
:::

::: exercise exr:cano-moser {level=4 source=moser1965}
Moser joins two forms by a path and moves along it.

1. Let $M$ be a compact connected oriented manifold without boundary of dimension $n \ge 1$, and let $\mu_0$, $\mu_1$ be positive volume forms with $\int_M\mu_0 = \int_M\mu_1$. Put $\mu_t = \mu_0 + t(\mu_1 - \mu_0)$. Show that there are a form $\alpha$ and fields $Z_t$ with $\mu_1 - \mu_0 = d\alpha$ and $i_{Z_t}\mu_t = -\alpha$.
2. Let $\psi_t$ be the maps with $\frac{d}{dt}\psi_t = Z_t \circ \psi_t$ and $\psi_0 = \mathrm{id}$. Show that $\psi_1$ is a diffeomorphism of $M$ with $\psi_1^*\mu_1 = \mu_0$.
3. Change the argument so that it proves @thm:cano-darboux.
:::

::: exercise exr:cano-modified-hamiltonian {level=4 source=hairer2006}
Let $S_h$ be the step of Störmer-Verlet for $T = \frac12p^2$ and a smooth $U(q)$ on $\mathbb{R}$. For functions $G$ let $\mathsf{A}G = \{G, T\}$ and $\mathsf{B}G = \{G, U\}$.

1. Show that the Taylor series of $G \circ S_h$ in $h$ is the formal product $e^{\frac h2\mathsf{B}}e^{h\mathsf{A}}e^{\frac h2\mathsf{B}}G$.
2. Find $H_2$ such that $\tilde{H}_h = H + h^2H_2$ satisfies $\tilde{H}_h \circ S_h - \tilde{H}_h = O(h^5)$ on compact sets. Check @eq:cano-modified-verlet.
3. Suppose that the points $S_h^k(z_0)$ stay in a compact set for $kh \le t$. Show that $\lvert H(S_h^kz_0) - H(z_0) \rvert \le C(h^2 + th^4)$ with $C$ independent of $h \le 1$, $k$ and $t$.
4. For the pendulum with the start $(1, 0)$, find the largest energy error to the order $h^2$. Compare it with @ex:cano-pendulum-energy.
:::

::: exercise exr:cano-compute {level=2 compute=true}
Run the four methods of @ex:cano-pendulum-energy with $h = 0.1$ and $h = 0.2$, and tabulate the largest energy errors up to $t = 10$, $10^3$ and $10^4$. Which errors grow with $t$? By what factor does each error change when $h$ is halved?
:::

::: exercise exr:cano-lean {level=2 lean=true}
Prove $J^2 = -I$ and $J^{\mathsf T} = -J$ in Lean. Mathlib's `Matrix.J` is $-J$ in our notation, and the two facts do not depend on this sign.

```lean
open Matrix in
example : Matrix.J (Fin 2) ℝ * Matrix.J (Fin 2) ℝ = -1 := by
  sorry

open Matrix in
example : (Matrix.J (Fin 2) ℝ)ᵀ = -Matrix.J (Fin 2) ℝ := by
  sorry
```
:::

::: lean exr:cano-lean
:::
