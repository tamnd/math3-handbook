---
title: Exercises
---

::: exercise exr:cntc-first-form {level=1}
Show that $\alpha = dz + x \, dy$ is a contact form on $\mathbb{R}^3$. Find its Reeb field, and find a linear map that pulls $dz - p \, dq$ back to $\alpha$.
:::

::: exercise exr:cntc-torus-reeb {level=1}
Take the form $\alpha_1$ of @ex:cntc-torus. Find the least periods of the Reeb orbits on the tori $z = 0$, $z = \frac18$ and $z = \frac{1}{2\pi}$.
:::

::: exercise exr:cntc-constant-factor {level=1}
Let $f \ne 0$ be a constant. How do $\xi$, the Reeb field, the periods of its closed orbits and the form $\alpha \wedge (d\alpha)^n$ change when $\alpha$ is replaced by $f\alpha$?
:::

::: exercise exr:cntc-two-points {level=1}
Let two points of $(\mathbb{R}^3, dz - p \, dq)$ have different values of $q$. Join them by a Legendrian curve whose front is the graph of a polynomial of degree at most $3$. What can you do if the values of $q$ are equal?
:::

::: exercise exr:cntc-orientable {level=2}
Let $\xi$ be a field of hyperplanes on a manifold of dimension $4k + 3$ that is near each point the kernel of a contact form. The forms need not fit together. Show that the manifold is orientable.
:::

::: exercise exr:cntc-exact {level=2}
Show that a symplectization has no closed symplectic submanifold of positive dimension. Why does the form not go down to the quotient of $\mathbb{R} \times N$ by $s \mapsto s + 1$?
:::

::: exercise exr:cntc-jet {level=2}
Let $\beta$ be a 1-form and $u$ a function on $Q$. Show that $\{(x, \beta_x, u(x))\}$ is a Legendrian submanifold of $J^1Q = T^*Q \times \mathbb{R}$ if and only if $\beta = du$.
:::

::: exercise exr:cntc-sphere-field {level=2}
Let $S$ be the sphere $|z| = r$ in $\mathbb{C}^{n+1}$.

1. Find the Reeb field of $i_Z\omega_0$ on $S$ for $Z = \frac12z$, and its periods.
2. Show that $\sum_j p_j\partial_{p_j}$ is a Liouville field. Is it transversal to $S$?
:::

::: exercise exr:cntc-tube {level=2}
Let $0 < \rho < c$. Show that $S = \{(\pi|z_1|^2 - c)^2 + |z_2|^2 = \rho^2\}$ in $\mathbb{C}^2$ is diffeomorphic to $S^1 \times S^2$ and has contact type. Use the coordinates $J = \pi|z_1|^2 - c$ and the angle $\theta_1$ of $z_1$ in turns.
:::

::: exercise exr:cntc-friction {level=2}
Let $V$ be a function of $q$ and $c > 0$. Find the equations of motion for the contact Hamiltonian $h = -(\frac12p^2 + V(q) + cz)$ on $(\mathbb{R}^3, dz - p \, dq)$. Interpret them for the pendulum $V = -\cos q$. By which factors does the flow multiply $\alpha_0$ and $h$?
:::

::: exercise exr:cntc-stabilize {level=2}
Replace a small piece of a front without cusps by a zigzag with two cusps and no crossing. Show that $\operatorname{tb}$ falls by $1$ and that $\operatorname{rot}$ changes by $1$ or $-1$. Which zigzag has which sign?
:::

::: exercise exr:cntc-rot-one {level=2}
Describe the front of a Legendrian unknot with $\operatorname{rot} = 1$. Can such a knot have $\operatorname{tb} = -1$?
:::

::: exercise exr:cntc-no-contact-type {level=3}
On $T^4$ let $\omega = dx_1 \wedge dx_2 + dx_3 \wedge dx_4$, and let $S = \{x_4 = 0\}$. Show that all characteristics of $S$ are closed, and that $S$ does not have contact type.
:::

::: exercise exr:cntc-rational {level=3}
Show that each Reeb orbit on $\partial E(1, 2)$ is closed. One has the least period $1$, and all others have the least period $2$. Show that $z_1/z_2^2$ gives a bijection from the set of the others to $\mathbb{C}$. Why does @thm:cntc-boothby-wang not apply after a scaling?
:::

::: exercise exr:cntc-nondegenerate {level=3}
Let $\varphi_t$ be the Reeb flow. A closed orbit through $x$ with a period $T$ is *nondegenerate* if $d\varphi_T$ does not have the eigenvalue $1$ on $\xi_x$. Show that for the form of @ex:cntc-sphere on $S^3$ no closed orbit is nondegenerate. Then show that for each $\varepsilon > 0$ there is a function $f$ with $|f - 1| < \varepsilon$ such that all closed orbits of $f\alpha$, for all their periods, are nondegenerate.
:::

::: exercise exr:cntc-torus-covers {level=4 source=geiges2006}
Let $\alpha_k$ be the forms of @ex:cntc-torus.

1. Show that the lifts of all $\alpha_k$ to $\mathbb{R}^3$ are standard: there is a diffeomorphism of $\mathbb{R}^3$ that pulls $dz - p \, dq$ back to the lift.
2. Show that $\alpha_k$ is the pullback of $\alpha_1$ by a covering of $T^3$ with $k$ sheets.
3. Show that for $k \ne l$ no diffeomorphism of $T^3$ pulls $\alpha_l$ back to $\alpha_k$.
4. The structures $\ker\alpha_k$ and $\ker\alpha_l$ are not contactomorphic either, a theorem that we state only. Why does part 3 not prove it?
:::

::: exercise exr:cntc-closed-orbits {level=2 compute=true}
Run the search of @sec:cntc-weinstein for $\varepsilon = 0.1$ and $\varepsilon = 0.05$ from the circles $z_1 = z_2$ and $z_2 = iz_1$. Use $400$ steps of the Runge-Kutta method for one period, and stop when all six equations hold up to $10^{-10}$. By which factor does the difference between the period and $1 - \varepsilon m$ fall?
:::

::: exercise exr:cntc-lean {level=2 lean=true}
At a point with the coordinate $p$ let $a$ be the value of $\alpha = dz - p \, dq$ and $b$ that of $d\alpha$, on vectors with the coordinates $(q, p, z)$. Prove that $\alpha \wedge d\alpha$ is not $0$ on three independent vectors.

```lean
example (p : ℝ) (u v w : Fin 3 → ℝ)
    (h : (Matrix.of ![u, v, w]).det ≠ 0) :
    let a := fun x : Fin 3 → ℝ => x 2 - p * x 0
    let b := fun x y : Fin 3 → ℝ => x 0 * y 1 - x 1 * y 0
    a u * b v w - a v * b u w + a w * b u v ≠ 0 := by
  sorry
```
:::
