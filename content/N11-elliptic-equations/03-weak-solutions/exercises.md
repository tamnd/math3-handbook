---
title: Exercises
---

$U$ is a nonempty open subset of $\mathbb{R}^n$, and $L$ is uniformly elliptic with bounded coefficients, if nothing else is said.

::: exercise exr:ewk-form {level=1}
Write the Dirichlet problem for $-\Delta u + x \cdot \nabla u + 2u = f$ in the ball $B_1 \subset \mathbb{R}^n$ in weak form. Compute $a(u, u)$, and show that the form is coercive on $H_0^1(B_1)$ for $n \le 4$.
:::

::: exercise exr:ewk-matrix {level=1}
Find the best $a_0$ and $a_1$ for $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$. Draw the ellipse $A \xi \cdot \xi = 1$. In which direction does a given slope $|\nabla u|$ make the largest flux?
:::

::: exercise exr:ewk-three-layers {level=1}
A wall consists of $0.1$ m of brick, $0.2$ m of foam and $0.1$ m of brick. The conductivities are $0.5$ and $0.04$ W/(m K). The faces have the temperatures $20$ and $0$ degrees. Find the flux and the temperatures at the joints. How thick is a wall of only brick with the same flux?
:::

::: exercise exr:ewk-neumann-line {level=1}
For which $k$ has $-u'' = x^2 + k$ on $(0, 1)$ a solution with $u'(0) = 0$ and $u'(1) = 1$? Use @eq:ewk-compatibility, and then find all solutions.
:::

::: exercise exr:ewk-classical {level=2}
Prove the converse of @prop:ewk-classical. Let $A$ be of class $C^1$, let $b$, $c$ and $f$ be continuous, and let $u \in H^1(U)$ be of class $C^2$. If $u$ is a weak solution of $Lu = f$, then the equation holds at each point of $U$.
:::

::: exercise exr:ewk-drift {level=2}
Let $U$ be bounded and $b$ of class $C^1$ on $\bar U$ with $\operatorname{div} b \le 2c$ in $U$. Show that $Lu = \ell$ has exactly one weak solution in $H_0^1(U)$ for each $\ell \in H^{-1}(U)$, however large $b$ is. Why is a field with $\operatorname{div} b = 0$ harmless in the energy?
:::

::: exercise exr:ewk-dual {level=2}
Let $U$ be bounded and $\ell \in H^{-1}(U)$.

1. Prove part 3 of @prop:ewk-dual: there is an $F \in L^2(U; \mathbb{R}^n)$ with $\ell(v) = \int_U F \cdot \nabla v \, dx$ for all $v \in H_0^1(U)$.
2. Show that among all such $F$ the field $\nabla w$, where $-\Delta w = \ell$ and $w \in H_0^1(U)$, has the least norm in $L^2$.
:::

::: exercise exr:ewk-disc {level=2}
Let $A = k I$ in the unit disc and $A = I$ in the rest of the plane, with $k > 0$. Find a weak solution of $\operatorname{div}(A \nabla u) = 0$ of the form $u = \gamma x_1$ in the disc and $u = x_1 + \beta \frac{x_1}{|x|^2}$ outside. By which factor is the flux in the disc larger than the flux far away? What happens for $k \to \infty$?
:::

::: exercise exr:ewk-compact-solution {level=2}
Let $U$ be bounded and $N = \{0\}$. Let $f_k \rightharpoonup f$ weakly in $L^2(U)$, and let $u_k, u \in H_0^1(U)$ be the weak solutions of $Lu_k = f_k$ and $Lu = f$. Show that $u_k \to u$ in the norm of $H^1(U)$.
:::

::: exercise exr:ewk-mixed {level=2}
Let $U$ be a connected Lipschitz domain, $A$ as in @eq:ewk-elliptic, and $\Gamma_0 \subset \partial U$ with positive surface measure. Let $V = \{ v \in H^1(U) : Tv = 0 \text{ almost everywhere on } \Gamma_0 \}$.

1. Show that there is a constant $C$ with $\lVert v \rVert \le C \lVert \nabla v \rVert$ for all $v \in V$. Assume the contrary and use compactness.
2. Show that for $f \in L^2(U)$ and $h \in L^2(\partial U)$ there is exactly one $u \in V$ with $\int_U A \nabla u \cdot \nabla v \, dx = \int_U f v \, dx + \int_{\partial U} h v \, dS$ for all $v \in V$. Which boundary conditions does it satisfy, if it is smooth?
:::

::: exercise exr:ewk-robin {level=3}
Let $U$ be a connected Lipschitz domain, $f \in L^2(U)$ and $h = 0$ in @eq:ewk-robin.

1. Show that @prop:ewk-robin holds for all $\kappa \in L^\infty(\partial U)$ with $\kappa \ge 0$ that are not $0$ almost everywhere.
2. For a constant $\kappa > 0$ let $u_\kappa$ be the solution. Show that for $\kappa \to \infty$ it converges in $H^1(U)$ to the solution of the Dirichlet problem.
:::

::: exercise exr:ewk-weak-coefficients {level=3}
Let $A_k(x) = 1 + \frac12 \sin(2\pi k x)$ on $(0, 1)$, and let $u_k \in H_0^1(0, 1)$ be the solution of $-(A_k u_k')' = f$ with $f \in L^2(0, 1)$.

1. Show that $A_k \rightharpoonup 1$ weakly in $L^2(0, 1)$, but $u_k$ converges uniformly to the solution of $-\frac{\sqrt 3}{2} u'' = f$.
2. Show that $u_k$ does not converge in the norm of $H^1(0, 1)$, unless $f = 0$.
:::

::: exercise exr:ewk-critical-potential {level=3}
Let $n \ge 3$, let $U$ be bounded, $b = 0$ and $c \in L^{n/2}(U)$, which need not be bounded.

1. Show that $\int_U |c u v| \, dx \le C \lVert c \rVert_{L^{n/2}(U)} \lVert \nabla u \rVert \, \lVert \nabla v \rVert$ for $u, v \in H_0^1(U)$.
2. Show that for each $\varepsilon > 0$ there is a $C_\varepsilon$ with $\int_U |c| u^2 \, dx \le \varepsilon \lVert \nabla u \rVert^2 + C_\varepsilon \lVert u \rVert^2$ for $u \in H_0^1(U)$. Conclude that @thm:ewk-fredholm holds for $L$.
3. Which powers $c(x) = -|x|^{-s}$ on $B_1$ are allowed?
:::

::: exercise exr:ewk-poisson-ratio {level=3}
Let $U \subset \mathbb{R}^2$ be bounded, $0 \le \sigma < 1$, and let $D^2 u : D^2 v = \sum_{i,j} \partial_{ij} u \, \partial_{ij} v$. The supported plate is the problem of finding $u \in V = H^2(U) \cap H_0^1(U)$ with
$$ \int_U \big( \sigma \, \Delta u \, \Delta v + (1 - \sigma) \, D^2 u : D^2 v \big) \, dx = \int_U f v \, dx \qquad \text{for all } v \in V . $$

1. Show that it has exactly one solution for each $f \in L^2(U)$.
2. Let $U$ be the unit disc and $f = 1$. Assume that $u$ is smooth on $\bar U$ and depends only on $r$. Show that the natural boundary condition is $u_{rr} + \sigma u_r = 0$, and find $u$.
3. Compare the deflection at the center for $\sigma = 0.3$ with the clamped plate.
:::

::: exercise exr:ewk-lax-milgram {level=4 source=laxmilgram1954}
Lax and Milgram used their theorem for parabolic equations. Let $L$ be as in @thm:ewk-existence, with $\beta$ from @lem:ewk-energy.

1. Let $h > 0$ with $h \beta < 1$. Show that for each $f \in L^2(U)$ there is exactly one $u \in H_0^1(U)$ with $u + h L u = f$, and that $\lVert u \rVert \le \frac{1}{1 - h\beta} \lVert f \rVert$. We write $u = (1 + hL)^{-1} f$.
2. The implicit Euler method for $u_t + L u = 0$ takes $m$ steps of the size $\frac tm$. Show that for $m > \beta t$ the result $u_m = (1 + \frac tm L)^{-m} u_0$ satisfies $\lVert u_m \rVert \le (1 - \frac{\beta t}{m})^{-m} \lVert u_0 \rVert$. What is the limit of the bound as $m \to \infty$?
3. Let $U$ be bounded and $L = -\Delta$. Use the eigenfunctions of @thm:psv-eigenfunctions to show that $\lVert u_m - e^{t\Delta} u_0 \rVert \le \frac 4m \lVert u_0 \rVert$ for all $m \ge 1$, $t > 0$ and $u_0 \in L^2(U)$. Here $e^{t \Delta} u_0 = \sum_k e^{-t\lambda_k} (u_0, w_k) \, w_k$ for an orthonormal basis of eigenfunctions $w_k$.
:::

::: exercise exr:ewk-garding {level=4 source=garding1953}
Gårding's inequality is @lem:ewk-energy for equations of any order. Let $U$ be bounded, $m \ge 1$, and let $a_{\alpha\gamma}$ be continuous on $\bar U$ for all multi-indices $\alpha, \gamma$ of the order $m$. Suppose that $\sum_{\alpha, \gamma} a_{\alpha\gamma}(x) \, \xi^{\alpha + \gamma} \ge a_0 |\xi|^{2m}$ for all $x \in \bar U$ and $\xi \in \mathbb{R}^n$, with $a_0 > 0$. Let
$$ a(u, v) = \sum_{\alpha, \gamma} \int_U a_{\alpha\gamma} \, \partial^\alpha u \, \partial^\gamma v \, dx , \qquad |u|_m^2 = \sum_{|\alpha| = m} \lVert \partial^\alpha u \rVert^2 . $$

1. Let the $a_{\alpha\gamma}$ be constant. Show $a(u, u) \ge a_0 |u|_m^2$ for $u \in C_c^\infty(U)$ by the Fourier transform.
2. Show that there is an $r > 0$ with $a(u, u) \ge \frac{a_0}{2} |u|_m^2$ for all $u \in C_c^\infty(U)$ with support in a ball of the radius $r$.
3. Show that for each $\varepsilon > 0$ there is a $C_\varepsilon$ with $\lVert u \rVert_{H^{m-1}(U)}^2 \le \varepsilon |u|_m^2 + C_\varepsilon \lVert u \rVert^2$ for $u \in C_c^\infty(U)$.
4. Prove that there is a constant $C$ with $a(u, u) \ge \frac{a_0}{4} |u|_m^2 - C \lVert u \rVert^2$ for all $u \in H_0^m(U)$. Take smooth $\eta_j$ with small supports and $\sum_j \eta_j^2 = 1$ on $\bar U$.
:::

::: exercise exr:ewk-fem-order {level=2 compute=true}
Compute the energies $E_m = \lVert \nabla u_\mathcal{T} \rVert^2$ of the finite element solutions of $-\Delta u = 1$ on meshes of the step $\frac1m$ with $m = 4, 8, 16, 32, 64$, first in the unit square and then in the L-shaped domain $(-1, 1)^2 \setminus \big( [0, 1) \times (-1, 0] \big)$. Look at the quotients of consecutive increments of $E_m$. Which quotient do you expect from part 2 of @thm:ewk-fem, if the error has exactly the order $h$? What do you conclude for the L-shaped domain?
:::

::: exercise exr:ewk-lean-energy {level=2 lean=true}
Prove in Lean the inequality @eq:ewk-young, and the step from it to @lem:ewk-energy: if $a_0 > 0$ and $a_0 G^2 - B G m \le a$ for real numbers, then $\frac{a_0}{2} G^2 \le a + \frac{B^2}{2 a_0} m^2$.
:::

## Talk about it

- A friend says: "A weak solution is only an approximate solution." What do you answer?
- Which boundary conditions belong into the space, and which come out of the equation? Find the rule with the beam and the wall.
- Why is it good news that uniqueness is enough for existence? Where does this fail for equations in infinitely many unknowns that are not of the form "identity plus compact"?
- Project: build a wall from sheets of two materials, for example wood and foam. Measure the temperature at the joints with a cheap sensor, and find the quotient of the conductivities.
