---
title: Solutions
---

## Check yourself

::: answer chk:genf-opening
1. The first shear moves $(x, y)$ by $(a\sin 2\pi y, 0)$. The integral of $\sin 2\pi y$ over a period is $0$, so the mean is $(0, 0)$. For the translation the mean is $(\frac13, 0)$.
2. A point is fixed exactly if $a\sin 2\pi y$ is an integer. For $a = \frac12$ this means $\sin 2\pi y = 0$, so the fixed points are the circles $y = 0$ and $y = \frac12$. For $a = 1$ the circles $y = \frac14$ and $y = \frac34$ are fixed too. On the first two circles the points do not move in the plane. On the other two they move by $\pm1$, so their paths in the plane are not closed.
3. We have $\partial_yV = a\sin 2\pi y$ and $\partial_{x'}V = b\sin 2\pi x'$. So $x_1 - x = \partial_yV(x_1, y)$ and $y_1 - y = -\partial_{x'}V(x_1, y)$ are the two equations of @eq:genf-two-shears.
:::

::: answer chk:genf-arnold
1. By @thm:cup-kunneth the Betti numbers are the coefficients of the product $(1 + t^2)(1 + t)^2$, and their sum is $2 \cdot 4 = 8$. The class of the sphere times the two classes of the circles is not zero, so the cup length is at least $3$. Four classes of positive degree with a product of degree at most $4$ would all have degree $1$. But the classes of degree $1$ come from $T^2$, where a product of three of them is zero. So the cup length is $3$. The form (a) asks for $4$ fixed points and (b) for $8$.
2. For the identity $d\varphi_z - 1 = 0$, so each fixed point is degenerate if $\dim M > 0$. The theorem needs nondegenerate fixed points.
3. Take the flow of $\frac1{2\pi}\sin 2\pi y$ at the time $1$, that is, $(x, y) \mapsto (x + \cos 2\pi y, y)$. The point $(0, 0)$ goes once around the torus and is fixed. Its orbit is not contractible, since its lift to the plane ends at $(1, 0)$.
:::

::: answer chk:genf-generating
1. Let $W = -V$. By @eq:genf-step we have $x - x' = \partial_yW(x', y)$ and $y - y' = -\partial_xW(x', y)$. The map $\Phi^{-1}$ takes $(x', y')$ to $(x, y)$. So for $\Phi^{-1}$ the variable $x'$ is the old position, and $y$ is the new momentum.
2. In part 1 the term $-\langle y_{j + 1}, x_{j + 1} \rangle$ for $j = N - 1$ is $-\langle y_0, x_0 \rangle$, which needs $z_N = z_0$. In part 4 the sum of all differences $x_{j + 1} - x_j$ is $0$. This gives $Q$, and it also makes $\mathcal{A}$ a function on $X_N$.
3. We get $\mathcal{A} = \langle y_0, x_1 - x_0 \rangle + \langle y_1, x_0 - x_1 \rangle = \langle y_0 - y_1, x_1 - x_0 \rangle$. The critical points are the paths with $z_1 = z_0$. They belong to the identity, for which each point is fixed.
:::

::: answer chk:genf-conley-zehnder
1. Here $r = 0$, so $w = 1$ in $H^0(X^b, X^a)$ with $X^a = \emptyset$ for $a < -1$. The set $X^b$ is empty for $b \le -1$ and not empty for $b > -1$. So $c(w) = -1$, the minimum. For $-1 < b \le 1$ the set $X^b$ contains no point with $u = 0$, so $\alpha$ is $0$ on it. For $b > 1$ it contains the circle $\xi = 0$, and $\alpha$ is not $0$. So $c(\alpha w) = 1$.
2. Then $k = 0$ and all points are critical with one value. The set $P$ must contain all of them, so it is not a union of balls, and the restriction of $\alpha$ to $P = X$ is not $0$.
3. The function $\xi$ is not the sum of a quadratic form without kernel and a bounded function. For $k = 1$ such a form is $c\xi^2$ with $c \ne 0$, and $\xi - c\xi^2$ is not bounded.
:::

::: answer chk:genf-morse
1. The second derivatives are $-4\pi^2\cos 2\pi x$ and $-4\pi^2\cos 2\pi y$. The index is $2$ at $(0, 0)$, $1$ at $(\frac12, 0)$ and $(0, \frac12)$, and $0$ at $(\frac12, \frac12)$. The bounds for $m = 2$ are $\binom20 = 1$, $\binom21 = 2$ and $\binom22 = 1$. The numbers are equal to them.
2. It is the interval $|v^-| < \rho$ with its two parts where $|v^-| > \sqrt\varepsilon$. In the sequence of the pair $H^0$ of the interval goes injectively into $H^0$ of the two parts, which has the dimension $2$. The cokernel has the dimension $1$, and it is $H^1$ of the pair. All other groups of the pair are $0$.
3. All its fixed points are degenerate.
:::

::: answer chk:genf-examples
1. Each of the three factors changes its sign under $(x, y) \mapsto (-x, -y)$. So this map exchanges the maximum and the minimum, and their values have opposite signs.
2. The map is $(x, y) \mapsto (x + c\cos 2\pi y, y)$. Such a point needs an integer $c\cos 2\pi y \ne 0$. It exists exactly if $c \ge 1$.
3. The sum and the alternating sum of integers differ by an even number. The index and the alternating sum are defined for nondegenerate points, and $(0, 0)$ is degenerate.
:::

::: answer chk:genf-zero-section
1. $\mathcal{A}_0 = -V(x_1, 0) + y_1(x_2 - x_1) - V(x_2, y_1)$ with the variables $x_1$, $x_2$ and $y_1$.
2. The image of $O$ is the circle $y = 1$. It does not meet $O$, and by @thm:genf-zero-section it would have to.
3. For $|y|$ in the region without the cutoff the flow is $x' = 0$, $y' = -\partial_xS$. So $\varphi(O)$ is the graph of $-dS$, and it meets $O$ at the critical points of $S$.
:::

::: answer chk:genf-next
1. The first row, with the space of loops in the place of the broken paths. A loop has no corners. Its action is defined by $H_t$ itself, so no generating functions of small steps are needed.
2. The tangent bundle of $T^{2n}$ is trivial, so its first Chern class is $0$. But $[\omega] \ne 0$, because the integral of $\omega^n$ is not $0$. So $[\omega]$ is not a multiple of the Chern class.
3. Let $P = T^{2n} \times T^{2n}$ and let $L$ be the diagonal. It is Lagrangian. We have $\pi_2(P) = 0$, and $\pi_1(L) \to \pi_1(P)$ is injective, so $\pi_2(P, L) = 0$ by the exact sequence of the pair. The map $\mathrm{id} \times \varphi$ is the flow of $-H_t$ on the second factor. The image of $L$ is the graph of $\varphi$, and it is transversal to $L$ exactly if $d\varphi_z - 1$ is invertible at each fixed point. So we get $4^n$ fixed points, as in @thm:genf-nondegenerate-torus. The theorem of this chapter says more, since it counts only contractible points and needs its hypothesis only for them.
:::

::: answer chk:genf-link-dynamics
1. We have $\mathcal{H}(x_0) = \frac{\kappa}{2\pi}\cos 2\pi x_0$. The critical points are $x_0 = 0$ and $x_0 = \frac12$ modulo $1$. By @eq:genf-twist $y = \frac1\tau(x' - x) = 0$. So the fixed points are $(0, 0)$ and $(\frac12, 0)$.
2. The map has the determinant $1$, and it keeps the lines $y = 0$ and $y = 1$. The lift $(x + y - \frac12, y)$ moves the first line by $-\frac12$ and the second one by $\frac12$. Its fixed points are all points with $y = \frac12$.
3. Each lift moves both lines by the same number $\frac13 + k$, so in the same direction.
:::

## Exercises

::: solution exr:genf-shear
In the plane the displacement is $(a\sin 2\pi y, 0)$. The contractible fixed points have the displacement $0$ (@prop:genf-lift), so they are the points of the circles $y = 0$ and $y = \frac12$. All fixed points are the points where $a\sin 2\pi y$ is an integer. For $a < 1$ these are the same two circles. For each integer $k$ with $0 < |k| < a$ there are two more circles, and for $|k| = a$ there is one.

The matrix $d\varphi - 1$ has at most one nonzero entry, $2\pi a\cos 2\pi y$ in the upper right corner. It is not invertible, so no fixed point is nondegenerate, and $\varphi$ is degenerate.
:::

::: solution exr:genf-circle
The circle is compact, so $f$ has a maximum and a minimum. If they are taken at different points, these are two critical points. If not, then $f$ is constant and all points are critical. The function $\cos 2\pi x$ has the derivative $-2\pi\sin 2\pi x$, which is $0$ exactly at $0$ and $\frac12$.
:::

::: solution exr:genf-cosines
The gradient is $-2\pi(\sin 2\pi x, \sin 2\pi y)$. It is $0$ exactly for $x, y \in \{ 0, \frac12 \}$. The matrix of the second derivatives is diagonal with the entries $-4\pi^2\cos 2\pi x$ and $-4\pi^2\cos 2\pi y$. So $(0, 0)$ has the index $2$ and the value $2$. The points $(\frac12, 0)$ and $(0, \frac12)$ have the index $1$ and the value $0$. The point $(\frac12, \frac12)$ has the index $0$ and the value $-2$. There are one, two and one of the indices $0$, $1$ and $2$.
:::

::: solution exr:genf-translations
Only the identity. Let $\tau_v(z) = z + v$. If $v \notin \mathbb{Z}^{2n}$, then $\tau_v$ has no fixed point on $T^{2n}$, so it is not in $\operatorname{Ham}(T^{2n})$ by @thm:genf-arnold-torus. If $v \in \mathbb{Z}^{2n}$, then $\tau_v$ is the identity, the flow of $H = 0$. This is a second proof of @thm:hflw-torus-translation.
:::

::: solution exr:genf-rotation
Let the axis be the third one, and let $h$ be the height and $\theta$ the angle. Away from the poles the area form is $\pm d\theta \wedge dh$, with the sign of the orientation. The field $2\pi\alpha\,\partial_\theta$ satisfies $i_X\omega = \pm2\pi\alpha\,dh$, and this holds at the poles by continuity. So it is the field of the smooth function $H = \pm2\pi\alpha h$ on $S^2$, and $\varphi = \varphi_H$.

The map $\varphi^k$ is the rotation by $2\pi k\alpha$. For $k \ge 1$ the number $k\alpha$ is not an integer, so only the poles are fixed by $\varphi^k$.
:::

::: solution exr:genf-linear
From $x' = Ax + By$ we get $x = A^{-1}(x' - By)$ and then $y' = CA^{-1}x' + (D - CA^{-1}B)y$. For a symplectic matrix $A^TC$ and $AB^T$ are symmetric and $A^TD - C^TB = 1$. So $CA^{-1}$ and $A^{-1}B$ are symmetric. From $D = (A^T)^{-1}(1 + C^TB)$ and $(A^T)^{-1}C^T = (CA^{-1})^T = CA^{-1}$ we get $D - CA^{-1}B = (A^T)^{-1}$. Let
$$ V(x', y) = \langle x' - A^{-1}x', y \rangle + \tfrac12\langle A^{-1}By, y \rangle - \tfrac12\langle CA^{-1}x', x' \rangle . $$
Then $\partial_yV = x' - A^{-1}x' + A^{-1}By = x' - x$. Also $\partial_xV = y - (A^T)^{-1}y - CA^{-1}x' = y - y'$. This is @eq:genf-step.

For $n = 1$ and $A = 0$ the determinant is $-BC = 1$. So the matrices have the rows $(0, b)$ and $(-\frac1b, d)$ with $b \ne 0$. Then $x' = by$, so $x'$ and $y$ are not independent, and there is no function of $(x', y)$.
:::

::: solution exr:genf-short-orbit
Let $z(t)$ be the lift to $\mathbb{R}^2$ of the orbit of a fixed point. The vector $z(1) - z(0)$ is in $\mathbb{Z}^2$, and its length is at most the length of the orbit, so it is less than $1$. The only such integer vector is $0$. So the lift is closed, and the orbit is contractible.

For the second part take $H = \frac1{2\pi}\sin 2\pi y$. The orbit of $(0, 0)$ is $(t, 0)$ for $0 \le t \le 1$. It has the length $1$, it is closed on the torus, and its lift is not closed.
:::

::: solution exr:genf-one-step
Here $x_1 = x_0$, so $\mathcal{A}(z_0) = \langle y_0, x_0 - x_0 \rangle - V(x_0, y_0) = -V(z_0)$ on $X_1 = T^{2n}$. By part 4 of @prop:genf-generating the critical points of $V$ are the fixed points of $\Phi$. By @ex:genf-four-numbers the cup length of $T^{2n}$ is $2n$. So by @rem:genf-compact the function $V$ on $T^{2n}$ has at least $2n + 1$ critical points.
:::

::: solution exr:genf-spheres
Let $\sigma_i$ be the pullback of the class $\ne 0$ in $H^{d_i}(S^{d_i}; \mathbb{F}_2)$. Then $\sigma_i^2 = 0$. By @thm:cup-kunneth, applied $l - 1$ times, the $2^l$ products $\sigma_I = \prod_{i \in I}\sigma_i$ for $I \subseteq \{ 1, \dots, l \}$ are a basis of the cohomology. So the sum of the dimensions is $2^l$.

The product $\sigma_1 \cdots \sigma_l$ is not $0$, so the cup length is at least $l$. Each class of positive degree is a sum of products $\sigma_I$ with $I \ne \emptyset$. In a product of $l + 1$ such classes each term contains at least $l + 1$ factors $\sigma_i$. So one $\sigma_i$ occurs twice, and the term is $0$. Hence the cup length is $l$.
:::

::: solution exr:genf-least
By @rem:genf-compact a function on $T^2$ has at least $2 + 1 = 3$ critical points, and @ex:genf-three has exactly three. By part 2 of @prop:genf-morse-inequality with $m = 2$ and $k = 0$ a Morse function has at least $4$ critical points. The function $\cos 2\pi x + \cos 2\pi y$ is a Morse function with exactly four (@exr:genf-cosines).
:::

::: solution exr:genf-inverse
Let $\varphi = \varphi_H$ and $K_t = -H_{1 - t}$. The curve $w(t) = \varphi_H^{1 - t}(\varphi^{-1}(z))$ starts at $z$ and has the velocity $-X_{H_{1 - t}}(w) = X_{K_t}(w)$. So $\varphi_K = \varphi^{-1}$, and the orbits of $K$ are the orbits of $H$ in the opposite direction. The lifted flow of $K$ ends in $\tilde\varphi^{-1}$. This map has the same fixed points as $\tilde\varphi$. So $\varphi$ and $\varphi^{-1}$ have the same contractible fixed points.

If the direction of an orbit changes, then the integral of $\langle y, dx \rangle$ changes its sign. The integral of $K_t$ along $w$ is minus the integral of $H_t$ along the orbit. So the action for $K$ is minus the action for $H$.
:::

::: solution exr:genf-no-fixed-point
Let $\varphi(x, y) = (x + \frac12 + \frac14\sin 2\pi y, y)$. It has the determinant $1$, and $(x + s(\frac12 + \frac14\sin 2\pi y), y)$ for $0 \le s \le 1$ is an isotopy from the identity through symplectomorphisms. The displacement in $x$ lies between $\frac14$ and $\frac34$, so it is never an integer and there is no fixed point. The map is not a translation. The mean of the displacement is $(\frac12, 0)$.
:::

::: solution exr:genf-arctan
Let $E(u, \xi) = \arctan\xi$. Its derivative in $\xi$ is $1/(1 + \xi^2) > 0$, so there is no critical point. All derivatives of $1/(1 + \xi^2)$ are bounded, and $|E| < \frac\pi2$.

Here $E = Q + g$ with $Q = 0$, and this form has a kernel. The first step that fails is part 1 of @lem:genf-flow. The gradient tends to $0$ for $|\xi| \to \infty$, so there is no bound $|\nabla E| \ge \kappa > 0$ on a strip without critical values. For $a < -\frac\pi2 < b$ the set $X^a$ is empty and $X^b$ is not, but $-\frac\pi2$ is not a critical value. So part 1 of @lem:genf-lusternik fails for the class $1$.
:::

::: solution exr:genf-periodic
The group $\operatorname{Ham}(T^{2n})$ contains $\varphi^k$ (@thm:hflw-ham-group). So @thm:genf-arnold-torus and @thm:genf-nondegenerate-torus apply to $\varphi^k$ and give the two bounds.

A point that is fixed by $\varphi^k$ can already be fixed by $\varphi^d$ for a divisor $d < k$ of $k$. For example let $\varphi$ be the flow of $\varepsilon(\cos 2\pi x + \cos 2\pi y)$ on $T^2$ at the time $1$, with $k\varepsilon < 1/\pi^2$. Then $\varphi^k$ is the flow of $k\varepsilon(\cos 2\pi x + \cos 2\pi y)$ at the time $1$. By @sec:hflw-opening it has exactly four fixed points, and $\varphi$ fixes all of them. So no point has the least period $k$ if $k \ge 2$.
:::

::: solution exr:genf-closed-form
Let $\chi \colon \mathbb{R}^n \to [0, 1]$ be a smooth function with compact support that is $1$ for $|y| \le R$. For a function $S$ on $T^n$ let $\psi_S$ be the flow of $-\chi(y)S(x)$ at the time $1$. As long as $|y| \le R$, the equations are $x' = 0$ and $y' = dS_x$. So $\psi_S(x, y) = (x, y + dS_x)$ for all points with $|y| + \max|dS| \le R$.

If $\alpha = dS$, take $R = \max|dS|$. Then $\psi_S(O) = \Gamma_\alpha$.

Conversely let $\Gamma_\alpha = \varphi(O)$ with $\varphi \in \operatorname{Ham}(T^*T^n)$. Subtract from $\alpha$ the constant form $c = \sum_jc_j\,dx_j$ with the same integrals over the $n$ coordinate loops. The difference has the integral $0$ over each closed curve, since each of them is homotopic to a product of coordinate loops. So by @lem:hflw-primitive $\alpha = c + dS$ with a function $S$. Take $R = |c| + 2\max|dS|$. The map $\psi_{-S}$ takes the point $(x, c + dS_x)$ to $(x, c)$. So $\psi_{-S} \circ \varphi$, an element of $\operatorname{Ham}(T^*T^n)$, takes $O$ to the graph of $c$. By @thm:genf-zero-section this graph meets $O$, so $c = 0$ and $\alpha = dS$.
:::

::: solution exr:genf-ergodic
*Periodic points.* The point mass at a pole is invariant, so $f$ fixes the pole. Suppose that $z$ is a periodic point with the least period $k$ that is not a pole. The measure with the mass $\frac1k$ at each point of the orbit of $z$ is invariant. It is ergodic, since an invariant set contains all points of the orbit or none of them. It is not the area, and it is not the point mass at a pole. So there would be a fourth ergodic measure, a contradiction. Hence the poles are the only periodic points, and both are fixed.

*The map is Hamiltonian.* We scale the area form $\omega$ to the area $1$. As in @exr:genf-rotation, $R_k \in \operatorname{Ham}(S^2)$. If $h_k$ keeps the orientation, then it is a symplectomorphism, and $g_k = h_k \circ R_k \circ h_k^{-1}$ is in $\operatorname{Ham}(S^2)$ by @thm:hflw-ham-group. If $h_k$ changes the orientation, then replace $h_k$ by $h_k \circ \rho$ and $R_k$ by $\rho^{-1} \circ R_k \circ \rho$ with the reflection $\rho$ in a plane through the axis. This does not change $g_k$, and $\rho^{-1} \circ R_k \circ \rho$ is again a rotation.

The maps $g_k$ converge to $f$ with all derivatives. So $f$ keeps $\omega$, and $\psi_k = g_k^{-1} \circ f$ converges to the identity in the $C^1$ sense. For large $k$ @thm:lagr-near-identity gives a small closed $1$-form $\alpha$ on $S^2$ that belongs to $\psi_k$. For $0 \le s \le 1$ the form $s\alpha$ belongs to a symplectomorphism $\psi^s$, with $\psi^0 = \mathrm{id}$ and $\psi^1 = \psi_k$, because we can take a ball in the $C^1$ norm for the set of allowed forms. By the proof of that theorem $\psi^s$ is made from $s\alpha$ by composition with fixed maps and inverses, so it is smooth in $s$. Let $X_s$ be its field. The form $i_{X_s}\omega$ is closed. Each closed curve in $S^2$ is contractible, so the form has the integral $0$ over it. By @lem:hflw-primitive there are functions $H_s$, smooth in $s$, with $dH_s = i_{X_s}\omega$. So $\psi_k \in \operatorname{Ham}(S^2)$, and $f = g_k \circ \psi_k$ is in $\operatorname{Ham}(S^2)$ too.

So the bound of two fixed points in the forms (a) and (b) for $S^2$ is reached by a map whose dynamics is far from a rotation.
:::

::: solution exr:genf-compute
The program finds four critical points. The table gives $z_0$, the value of $\mathcal{A}$ and the index.

| $z_0$ | $\mathcal{A}$ | index |
| --- | --- | --- |
| $(.2169, .3520)$ | $-.11479$ | $3$ |
| $(.4067, .9090)$ | $-.03147$ | $4$ |
| $(.8265, .5910)$ | $.03147$ | $4$ |
| $(.7478, .1480)$ | $.11479$ | $5$ |

Here $n(N - 1) = 3$. By @prop:genf-morse-inequality there are at least $1$, $2$ and $1$ points of the indices $3$, $4$ and $5$ if all critical points are nondegenerate. The program finds exactly these numbers. It does not prove that there are no others. The test in `examples/G16/fixedpoints` checks the table.
:::

::: solution exr:genf-lean
We compute the four derivatives of the action. Each of them is a linear expression in the corners and the derivatives of $V_0$ and $V_1$. Derivatives are unique, so the four conditions are four linear equations.

```lean
example (V₀ V₁ : ℝ → ℝ → ℝ) (x₀ y₀ x₁ y₁ a₀ b₀ a₁ b₁ : ℝ)
    (ha₀ : HasDerivAt (fun x => V₀ x y₀) a₀ x₁) (hb₀ : HasDerivAt (fun y => V₀ x₁ y) b₀ y₀)
    (ha₁ : HasDerivAt (fun x => V₁ x y₁) a₁ x₀) (hb₁ : HasDerivAt (fun y => V₁ x₀ y) b₁ y₁)
    (A : ℝ → ℝ → ℝ → ℝ → ℝ)
    (hA : A = fun x y x' y' => y * (x' - x) - V₀ x' y + (y' * (x - x') - V₁ x y')) :
    (HasDerivAt (fun x => A x y₀ x₁ y₁) 0 x₀ ∧ HasDerivAt (fun y => A x₀ y x₁ y₁) 0 y₀ ∧
      HasDerivAt (fun x => A x₀ y₀ x y₁) 0 x₁ ∧ HasDerivAt (fun y => A x₀ y₀ x₁ y) 0 y₁) ↔
    (x₁ = x₀ + b₀ ∧ y₁ = y₀ - a₀) ∧ (x₀ = x₁ + b₁ ∧ y₀ = y₁ - a₁) := by
  subst hA
  have h1 : HasDerivAt (fun x => y₀ * (x₁ - x) - V₀ x₁ y₀ + (y₁ * (x - x₁) - V₁ x y₁))
      (y₁ - y₀ - a₁) x₀ :=
    ((((hasDerivAt_id' x₀).const_sub x₁).const_mul y₀).sub_const (V₀ x₁ y₀)).add
      ((((hasDerivAt_id' x₀).sub_const x₁).const_mul y₁).sub ha₁) |>.congr_deriv (by ring)
  have h2 : HasDerivAt (fun y => y * (x₁ - x₀) - V₀ x₁ y + (y₁ * (x₀ - x₁) - V₁ x₀ y₁))
      (x₁ - x₀ - b₀) y₀ :=
    (((hasDerivAt_id' y₀).mul_const (x₁ - x₀)).sub hb₀).add_const
      (y₁ * (x₀ - x₁) - V₁ x₀ y₁) |>.congr_deriv (by ring)
  have h3 : HasDerivAt (fun x => y₀ * (x - x₀) - V₀ x y₀ + (y₁ * (x₀ - x) - V₁ x₀ y₁))
      (y₀ - y₁ - a₀) x₁ :=
    ((((hasDerivAt_id' x₁).sub_const x₀).const_mul y₀).sub ha₀).add
      ((((hasDerivAt_id' x₁).const_sub x₀).const_mul y₁).sub_const (V₁ x₀ y₁))
      |>.congr_deriv (by ring)
  have h4 : HasDerivAt (fun y => y₀ * (x₁ - x₀) - V₀ x₁ y₀ + (y * (x₀ - x₁) - V₁ x₀ y))
      (x₀ - x₁ - b₁) y₁ :=
    (((hasDerivAt_id' y₁).mul_const (x₀ - x₁)).sub hb₁).const_add
      (y₀ * (x₁ - x₀) - V₀ x₁ y₀) |>.congr_deriv (by ring)
  constructor
  · rintro ⟨k1, k2, k3, k4⟩
    have e1 := k1.unique h1
    have e2 := k2.unique h2
    have e3 := k3.unique h3
    have e4 := k4.unique h4
    exact ⟨⟨by linarith, by linarith⟩, by linarith, by linarith⟩
  · rintro ⟨⟨e1, e2⟩, e3, e4⟩
    exact ⟨h1.congr_deriv (by linarith), h2.congr_deriv (by linarith),
      h3.congr_deriv (by linarith), h4.congr_deriv (by linarith)⟩
```
:::
