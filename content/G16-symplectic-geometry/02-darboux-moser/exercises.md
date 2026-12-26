---
title: Exercises
---

::: exercise exr:darb-sphere-products {level=1}
Which of the closed manifolds $S^2$, $S^4$, $S^1 \times S^1$, $S^1 \times S^3$, $S^2 \times S^2$ and $S^2 \times S^4$ carry a symplectic form? Use that $H^2(S^2 \times S^4)$ has the dimension $1$.
:::

::: exercise exr:darb-shears {level=1}
Let $f$ be a smooth function on $\mathbb{R}^n$. Show that $(q, p) \mapsto (q, p + \nabla f(q))$ is a symplectomorphism of $(\mathbb{R}^{2n}, \omega_0)$. Use this for a map of $\mathbb{R}^2$ that keeps the area and sends the line $p = 0$ to a parabola.
:::

::: exercise exr:darb-exponential-chart {level=1}
Find two Darboux charts for $\omega = e^q\,dq \wedge dp$ that are defined on all of $\mathbb{R}^2$, one with $P = p$ and one with $Q = q$. What are their images?
:::

::: exercise exr:darb-line-area {level=1}
1. In the affine chart of $\mathbb{C}P^1$, for which $R$ does the disc $|w| < R$ have a third of the total area for $\omega_{\mathrm{FS}}$?
2. Which disc of the ball does $\Psi$ send to it? Compare the areas.
:::

::: exercise exr:darb-surface-square {level=2}
Let $\Sigma$ be a closed connected oriented surface with an area form $\omega$ of total area $A$.

1. Show that the diagonal of $\Sigma \times \Sigma$ is a symplectic submanifold for $\omega \oplus \omega$, and find its area. What is the restriction of $\omega \oplus -\omega$ to the diagonal?
2. Show that $b_2(\Sigma \times \Sigma) \ge 2$.
:::

::: exercise exr:darb-cotangent-sphere {level=2}
Let $N$ be $T^*S^2$ without the zero section, with the form $-d\lambda$ and the round metric.

1. Show that $N$ contains no closed symplectic submanifold of positive dimension.
2. Let $H(x, \xi) = |\xi|$ on $N$. Show that all orbits of $X_H$ are circles with the period $2\pi$. For the great circles, use the reflection in the plane through $0$ that contains $x$ and the direction of $\xi$.
3. Why does this action of the circle not extend to $T^*S^2$ as the flow of a smooth function $H$ with $H = |\xi|$ on $N$?
:::

::: exercise exr:darb-unitary-primitive {level=2}
Let $\alpha = \frac12\sum_i (q_i\,dp_i - p_i\,dq_i)$ on $\mathbb{R}^{2n}$. Show that $\alpha_z(v) = \frac12\omega_0(z, v)$ and $d\alpha = \omega_0$. Show that every linear symplectic map keeps $\alpha$, in particular every unitary map. Does the rotation of $\mathbb{R}^2$ by a right angle keep $-\lambda = -p\,dq$?
:::

::: exercise exr:darb-infinite-area {level=2}
On $\mathbb{R}^2$ let $\omega_1 = \frac{1}{\pi}(1 + q^2 + p^2)^{-2}\omega_0$.

1. Show that $\omega_0$ and $\omega_1$ are joined by a path of symplectic forms and that all these forms are exact. Show that no diffeomorphism of $\mathbb{R}^2$ takes one of the two to the other.
2. Moser's method with a primitive $g(r)\,d\theta$ gives a radial field $X_t$. Which points does its flow send to infinity as $t \to 1$?
:::

::: exercise exr:darb-boundary {level=2}
Let $M$ be a compact manifold with boundary, and let $\omega_t = \omega_0 + d\beta_t$, for $t$ in an open interval around $[0, 1]$, be a smooth path of symplectic forms. Suppose that $\beta_0 = 0$ and that all $\beta_t$ are $0$ on one neighborhood of $\partial M$.

1. Find an isotopy $\psi_t$ of $M$ that is the identity near $\partial M$ and satisfies $\psi_t^*\omega_t = \omega_0$.
2. Give two symplectic forms on the closed unit disc that agree near the boundary and differ by an exact form but are not related by any diffeomorphism.
:::

::: exercise exr:darb-six-sphere {level=2}
There is a smooth family $J$ of complex structures on the tangent spaces of $S^6$ (stated in [@cannasdasilva2001, Lecture 13]). Use $J$ and a metric to find a nondegenerate $2$-form on $S^6$. Show that no nondegenerate $2$-form on $S^6$ is closed.
:::

::: exercise exr:darb-volume-cpn {level=2}
Show that the volume of $\mathbb{C}P^n$ for the volume form $\omega_{\mathrm{FS}}^n/n!$ is $\pi^n/n!$. For the integral over the ball use the functions $s_j = |z_j|^2$.
:::

::: exercise exr:darb-s2xs2-areas {level=2}
In the notation of @ex:darb-s2xs2 let $\omega_{a,b} = \frac{1}{4\pi}(a\sigma \oplus b\sigma)$ with $a, b > 0$, and let $\psi$ be a diffeomorphism of $S^2 \times S^2$.

1. Show that $\psi^*A$ is one of the four classes $\pm A$, $\pm B$. For the factor use a degree.
2. Show that $\psi^*\omega_{a',b'} = \omega_{a,b}$ is possible only for $\{ a', b' \} = \{ a, b \}$.
3. Let $a \ne b$. Show that no diffeomorphism takes $\omega_{a,b}$ to a multiple of $\omega_{1,1}$.
:::

::: exercise exr:darb-square {level=3}
Let $f > 0$ be a smooth function on the square $K = [0, 1]^2$ that is $1$ near the boundary and satisfies $\int_K f = 1$. Show that there is a diffeomorphism $\psi$ of $K$ that is the identity near the boundary and has $\det d\psi = f$. For the primitive choose a smooth $\rho(x)$ with compact support in $(0, 1)$ and $\int \rho = 1$, and correct $\int_0^x (1 - f)$ with it.
:::

::: exercise exr:darb-torus-by-hand {level=3}
Let $\omega = f\,dx \wedge dy$ and $\omega'$ be two symplectic forms on $T^2$ with the same class. Find an isotopy $\psi_t$ with $\psi_1^*\omega' = \omega$ without a differential equation. First let $f > 0$ with the integral $1$ and $\omega' = dx \wedge dy$. Map $x$ to the area $F(x)$ of the part between $0$ and $x$, and find the second coordinate of the map in the same way.
:::

::: exercise exr:darb-trivial-normal {level=3}
Let $Q$ be a compact symplectic submanifold of $(M, \omega)$ of codimension $2$. Suppose that $N^\omega Q$ has two smooth sections that are independent at each point.

1. Show that $Q$ has a neighborhood that is symplectomorphic to $Q \times B^2(r)$ with the form $\omega|_Q \oplus \omega_0$, for some $r > 0$, such that $Q$ goes to $Q \times \{ 0 \}$.
2. Show that a complex line $Q$ in $\mathbb{C}P^2$ has no such neighborhood. So $N^\omega Q$ does not have such sections.
:::

::: exercise exr:darb-mapping-torus {level=4 source=mcduffsalamon2017}
Let $f$ be a symplectomorphism of a closed connected symplectic manifold $(M, \omega)$. Let $X$ be the quotient of $M \times \mathbb{R}^2$ by the group that is generated by $(m, s, t) \mapsto (f(m), s + 1, t)$ and $(m, s, t) \mapsto (m, s, t + 1)$. It is the product of the mapping torus of $f$ and a circle.

1. Show that $X$ is a closed manifold and that $\omega + dt \wedge ds$ gives a symplectic form on $X$.
2. Show that $b_1(X) = 2 + \dim \ker(f^* - 1)$, where $f^*$ acts on $H^1(M)$.
3. Which $M$ and $f$ give the Kodaira-Thurston manifold?
:::

::: exercise exr:darb-square-flow {level=2 compute=true}
On the unit square let $f(x, y) = 1 + \frac12\sin 2\pi x\,\sin 2\pi y$. Let $a(x, y) = -\frac{1}{8\pi}(1 - \cos 2\pi x)\sin 2\pi y$ and $b(x, y) = a(y, x)$.

1. Show that $a\,dy - b\,dx$ is a primitive of $(1 - f)\,dx \wedge dy$ and that $a = b = 0$ on the boundary.
2. Compute the image of $(\frac14, \frac14)$ under Moser's flow at the time $1$ to five digits. Check with difference quotients that the determinant is $\frac32$ there.
:::

::: exercise exr:darb-lean-primitive {level=2 lean=true}
Let $\omega$ be an alternating $2$-form on $\mathbb{R}^{2n}$ with constant coefficients. Prove that the $1$-form $z \mapsto \frac12\omega(z, \cdot)$ has the exterior derivative $\omega$.

```lean
example (n : ℕ) (ω : (Fin (2 * n) → ℝ) [⋀^Fin 2]→L[ℝ] ℝ) (x : Fin (2 * n) → ℝ) :
    extDeriv (fun z => (1 / 2 : ℝ) • ω.curryLeft z) x = ω := by
  sorry
```
:::
