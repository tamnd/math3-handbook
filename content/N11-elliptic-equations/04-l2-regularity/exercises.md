---
title: Exercises
---

$U$ is a nonempty open subset of $\mathbb{R}^n$, and $D_k^h$ is the difference quotient @eq:edq-quotient.

::: exercise exr:edq-square-root {level=1}
Compute the difference quotient $D^h u$ of $u(x) = x |x|$ on $\mathbb{R}$ for $h > 0$. Show that it converges to $2 |x|$ uniformly. Which second derivative does $u$ have in the weak sense?
:::

::: exercise exr:edq-angles {level=1}
Let $s$ be the corner function @eq:edq-corner. For which angles $\omega$ is $\nabla s$ continuous on the closure of $S_\omega$? For which angles is $s \in H^3(S_\omega)$? Do not forget the angles for which $s$ is a polynomial.
:::

::: exercise exr:edq-saddle {level=1}
Compute both sides of @eq:edq-caccioppoli for $u = x_1^2 - x_2^2$, $A = I$, $f = 0$, $m = 0$, $\rho = r$ and $R = 2r$ in the plane. By which factor is the right side larger?
:::

::: exercise exr:edq-line {level=1}
Let $f \in L^2(0, 1)$, and let $u \in H_0^1(0, 1)$ be the weak solution of $-u'' = f$. Show directly from the definition of the weak derivative that $u' \in H^1(0, 1)$. Then find $u$ for $f(x) = x^{-1/4}$, and decide if $u \in C^2[0, 1]$.
:::

::: exercise exr:edq-fourier {level=2}
Prove part 2 of @prop:edq-quotients for $U = \mathbb{R}^n$ and $p = 2$ by the Fourier transform. Assume the bound only for one sequence $h_j \to 0$. Show also that $\lVert D_k^h u \rVert \to \lVert \partial_k u \rVert$ as $h \to 0$ if $\partial_k u \in L^2(\mathbb{R}^n)$.
:::

::: exercise exr:edq-rectangle {level=2}
Let $U = (0, a) \times (0, b)$. Prove $\int_U |D^2 u|^2 \, dx = \int_U (\Delta u)^2 \, dx$ for all $u \in H^2(U) \cap H_0^1(U)$. First take a finite sum of products of sines.
:::

::: exercise exr:edq-liouville {level=2}
Let $u$ be a bounded harmonic function on $\mathbb{R}^n$. Use Caccioppoli's inequality for $u$ and for its derivatives to show that $u$ is constant.
:::

::: exercise exr:edq-lipschitz-wall {level=2}
Solve $-(a u')' = 0$ on $(0, 1)$ with $u(0) = 0$, $u(1) = 1$ and $a(x) = 1 + |x - \frac12|$. Show that $u \in H^2(0, 1)$, that $u$ is not of class $C^2$, and that $u \notin H^3(0, 1)$. Which theorem of this chapter does this example complete?
:::

::: exercise exr:edq-neumann {level=2}
Let $U = \{ x_n > 0 \}$ and $f \in L^2(U)$, and let $u \in H^1(U)$ satisfy $\int_U (\nabla u \cdot \nabla v + uv) \, dx = \int_U f v \, dx$ for all $v \in H^1(U)$.

1. Test with $v = -D_l^{-h} D_l^h u$ for $l < n$, and show $\lVert \partial_l \nabla u \rVert \le \lVert f \rVert$.
2. Show that $u \in H^2(U)$ and that $\partial_n u = 0$ on $\partial U$ in the sense of traces.
:::

::: exercise exr:edq-hole {level=3}
Let $n \ge 2$, let $A$ satisfy @eq:ewk-elliptic on $B_R$, and let $u \in H^1(B_R)$ be a weak solution of $-\operatorname{div}(A \nabla u) = 0$. The matrix $A$ is only measurable.

1. Show that there is a constant $C_1$, which depends only on $n$, $a_0$ and $a_1$, with $\int_{B_\rho} |\nabla u|^2 \, dx \le C_1 \int_{B_{2\rho} \setminus B_\rho} |\nabla u|^2 \, dx$ for $2\rho \le R$.
2. Add $C_1 \int_{B_\rho} |\nabla u|^2 \, dx$ to both sides ("fill the hole"). Conclude that there are $C$ and $\alpha > 0$ with
$$ \int_{B_r} |\nabla u|^2 \, dx \le C \Big( \frac rR \Big)^{2\alpha} \int_{B_R} |\nabla u|^2 \, dx \qquad (0 < r \le R) . $$
:::

::: exercise exr:edq-curvature-neumann {level=3}
Let $U \subset \mathbb{R}^2$ be bounded with a boundary of class $C^2$, and let $v$ be of class $C^3$ on $\bar U$ with $\partial_\nu v = 0$ on $\partial U$. Show that @eq:edq-curvature holds with the tangential derivative $\partial_\tau v$ in place of $\partial_\nu v$. What follows for the Neumann problem in convex domains?
:::

::: exercise exr:edq-mixed {level=3}
At the corner of a sector $S_\omega$ let $u = 0$ on the side $\theta = 0$ and $\partial_\nu u = 0$ on the side $\theta = \omega$. Find the harmonic function $r^\beta g(\theta)$ with these conditions and the smallest $\beta > 0$. For which $\omega$ is it in $H^2(S_\omega)$? What happens on a straight side ($\omega = \pi$) where the condition changes from one kind to the other?
:::

::: exercise exr:edq-drift {level=3}
Let $b$ be measurable with $|b| \le M$ in the ball $B_R$, and let $u \in H^1(B_R)$ be a weak solution of $-\Delta u + b \cdot \nabla u = 0$. Show that
$$ \int_{B_{R/2}} |D^2 u|^2 \, dx \le C \Big( M^2 + \frac{1}{R^2} \Big) \int_{B_R} |\nabla u|^2 \, dx $$
with a constant $C$ that depends only on $n$. Use @thm:edq-interior only for the fact that the second derivatives exist, and @lem:ewk-hessian for the bound. Then give an example in dimension $1$ with $u \notin H^3$ in the inner ball.
:::

::: exercise exr:edq-plate {level=3}
Let $U$ be bounded, $f \in L^2(U)$, and let $u \in H_0^2(U)$ be the weak solution of $\Delta^2 u = f$ for the clamped plate (@prop:ewk-plate). Show that $u \in H^4(V)$ for each $V \Subset U$. First consider $w = \Delta u$, which is only in $L^2(U)$, and mollify it.
:::

::: exercise exr:edq-nirenberg {level=4 source=nirenberg1955}
Nirenberg used difference quotients for equations of any even order $2m$. Let $W$ be bounded and open, and let $a_{\alpha\gamma}$ be bounded and Lipschitz on $\mathbb{R}^n$ for $|\alpha| = |\gamma| = m$. Put $a(u, v) = \sum_{\alpha, \gamma} \int a_{\alpha\gamma} \, \partial^\alpha u \, \partial^\gamma v \, dx$, and assume Gårding's inequality $a(v, v) \ge c_0 \lVert v \rVert_{H^m}^2 - C_0 \lVert v \rVert^2$ for all $v \in H_0^m(W)$, with $c_0 > 0$. Let $f \in L^2(W)$, and let $u \in H^m(W)$ satisfy $a(u, v) = \int_W f v \, dx$ for all $v \in H_0^m(W)$.

1. Let $\zeta \in C_c^\infty(W)$ and $w = \zeta u$. Show $|a(w, v)| \le K \lVert v \rVert_{H^{m-1}}$ for all $v \in H_0^m(W)$, where $K = C ( \lVert u \rVert_{H^m(W)} + \lVert f \rVert_{L^2(W)} )$.
2. Test with $v = D_k^{-h} D_k^h w$, and bound $\lVert D_k^h w \rVert_{H^m}$ by a constant that does not depend on $h$.
3. Conclude that $u \in H^{m+1}(V)$ for each $V \Subset W$.
:::

::: exercise exr:edq-polygon {level=4 source=grisvard1985}
This is the first step of the theory of Grisvard for polygons. Let $\pi < \omega < 2\pi$ and $\alpha = \frac\pi\omega$. Let $f \in L^2(S_\omega)$, and let $u \in H_0^1(S_\omega)$ be the weak solution of $-\Delta u = f$. Suppose that $u = 0$ for $r > \frac12$. Show that there is a number $c$ with $u - c \, s \in H^2(S_\omega)$.

1. Let $\beta_j = j\alpha$, and expand $u = \sum_j u_j(r) \sin \beta_j \theta$, and $f$ in the same way. Put $r = e^t$, $u_j = r y_j$ and $g_j = r f_j$. Show $\big( (\partial_t + 1)^2 - \beta_j^2 \big) y_j = -g_j$.
2. Use the Fourier transform in $t$ to find a solution $\tilde y_j \in L^2(\mathbb{R})$, with bounds for $\beta_j^2 \tilde y_j$, $\beta_j \tilde y_j'$ and $\tilde y_j''$ in $L^2(\mathbb{R})$ that do not depend on $j$.
3. Show $\tilde y_j = y_j$ for $j \ge 2$. What is different for $j = 1$?
:::

::: exercise exr:edq-grading {level=2 compute=true}
1. Find the exponent $\alpha$ at the corner of the L-shaped domain from the energy errors of the uniform meshes in @ex:edq-rates.
2. Which order in the energy norm do you expect from @eq:edq-graded for $1 < g < \frac32$? Compute the errors for $g = 1.25$ and $g = 1.5$ with the functions of `examples/N11/regularity`, and compare.
:::

::: exercise exr:edq-lean-parts {level=2 lean=true}
Prove in Lean the rule @eq:edq-parts on the integers with the step $1$. If $v \colon \mathbb{Z} \to \mathbb{R}$ is $0$ outside a finite set, then $\sum_x u(x) ( v(x + 1) - v(x) ) = \sum_x v(x) ( u(x - 1) - u(x) )$ for every $u \colon \mathbb{Z} \to \mathbb{R}$. Use `finsum`.
:::

## Talk about it

- Why is one number at each point, the Laplacian, enough to control all second derivatives, but only on average?
- Which steps of the proof of @thm:edq-interior fail for the wave equation, and which fail for the heat equation?
- An engineer says: "I refine the mesh everywhere until the error is small enough." When is this a waste, and how can one see it from the computed numbers?
- Project: cut an L from a sheet of rubber or cloth, and pull at its two ends. Where do the first folds or cracks appear? Repeat it with a rounded inner corner.
