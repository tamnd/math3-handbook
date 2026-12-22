---
title: "Hilbert's question answered"
---

## From a bounded matrix to a smooth function

We return to @sec:edg-opening. The energy density $G$ is smooth and satisfies @eq:edg-convex. By the mean value theorem $|\nabla G(p)| \le |\nabla G(0)| + a_1 |p|$. So for $u \in H^1(U)$ on a bounded $U$ the field $\nabla G(\nabla u)$ is in $L^2(U)$, and @eq:edg-euler has a weak sense: $\int_U \nabla G(\nabla u) \cdot \nabla \varphi \, dx = 0$ for all $\varphi \in H_0^1(U)$.

::: theorem thm:edg-smooth (Weak solutions of variational problems are smooth)
Let $U \subset \mathbb{R}^n$ be open and bounded, and let $G \in C^\infty(\mathbb{R}^n)$ satisfy @eq:edg-convex. If $u \in H^1(U)$ is a weak solution of $\operatorname{div} \nabla G(\nabla u) = 0$ in $U$, then $u \in C^\infty(U)$.
:::

::: proof
*Plan.* We may not differentiate the equation yet. So we take difference quotients. They solve linear equations with the constants $a_0$ and $a_1$, and @thm:edg-holder makes them Hölder continuous with constants that do not depend on the step $h$. In the limit $\nabla u$ is Hölder continuous. Then @eq:edg-linearized is an equation with Hölder continuous coefficients, and Chapter 6 does the rest.

*The equation of a difference quotient.* Let $B_{4\rho} \Subset U$ be a ball, let $h \ne 0$ be small and $v_h = D_k^h u$. For almost all $x \in B_{4\rho}$ let
$$ A_h(x) = \int_0^1 D^2 G \big( (1 - s) \nabla u(x) + s \nabla u(x + h e_k) \big) \, ds . $$
By the fundamental theorem of calculus $\nabla G(\nabla u(x + h e_k)) - \nabla G(\nabla u(x)) = h \, A_h(x) \nabla v_h(x)$. The function $u(\cdot + h e_k)$ solves the same equation as $u$. We subtract the two equations and divide by $h$:
$$ \operatorname{div} (A_h \nabla v_h) = 0 \quad \text{in } B_{4\rho} . $$ {#eq:edg-quotient-equation}
The matrix $A_h$ is symmetric and measurable, and it satisfies @eq:ewk-elliptic with $a_0$ and $a_1$ for each $h$.

*Hölder continuity.* By @prop:edq-quotients $\lVert v_h \rVert_{L^2(B_{4\rho})} \le \lVert \nabla u \rVert$. So @thm:edg-bounded and @thm:edg-holder give a bound for $|v_h|$ and for its Hölder seminorm with the exponent $\gamma$ in $B_{2\rho}$, and neither depends on $h$. By @thm:asc-arzela-ascoli a sequence $v_{h_j}$ with $h_j \to 0$ converges uniformly in $B_\rho$. For $\varphi \in C_c^\infty(B_\rho)$ we have $\int v_h \varphi \, dx = - \int u \, D_k^{-h} \varphi \, dx \to - \int u \, \partial_k \varphi \, dx$. So the limit is $\partial_k u$, and $\nabla u \in C^{0,\gamma}(\bar B_\rho)$.

*The linear equation.* By @prop:edq-caccioppoli for @eq:edg-quotient-equation the gradients $\nabla v_h$ are bounded in $L^2(B_\rho)$. So $v = \partial_k u$ is in $H^1(B_\rho)$, and for a subsequence $\nabla v_h \rightharpoonup \nabla v$ weakly in $L^2(B_\rho)$. The function $\nabla u$ is continuous, so $A_h \to A = D^2 G(\nabla u)$ uniformly in $B_\rho$. The limit of @eq:edg-quotient-equation is $\operatorname{div} (A \nabla v) = 0$ in $B_\rho$.

*Higher derivatives.* The matrix $A = D^2 G(\nabla u)$ is Hölder continuous, because $D^2 G$ is smooth and $\nabla u$ is bounded and Hölder continuous in $B_\rho$. By @thm:esc-divergence, scaled to $B_\rho$, $v \in C^{1,\gamma}(\bar B_{\rho/2})$. This holds for each $k$ and each ball, so $u \in C^2(U)$, and near each point $D^2 u$ is Hölder continuous. We can now differentiate in @eq:edg-euler:
$$ \sum_{i,j=1}^n \partial_{ij} G(\nabla u) \, \partial_{ij} u = 0 \quad \text{in } U . $$ {#eq:edg-nondivergence}
Let $m \ge 1$, and suppose that $\nabla u$ is in $C^{m,\gamma}(\bar V)$ for each open $V \Subset U$. For $m = 1$ we know this. Then the coefficients in @eq:edg-nondivergence have the same property. @thm:esc-higher with $k = m$ gives $u \in C^{m+2,\gamma}(\bar V)$, so $\nabla u$ is in $C^{m+1,\gamma}(\bar V)$. By induction $u \in C^\infty(U)$.
:::

Hilbert asked for analytic solutions. If $G$ is analytic, then $u$ is analytic too. Bernstein proved this in 1904 for solutions in the plane that have three continuous derivatives [@bernstein1904]. Later work extended this step to all dimensions and lowered the assumption, and in the end a Hölder continuous gradient was enough. The gap between $\nabla u \in L^2$ and $\nabla u \in C^{0,\gamma}$ was the last one. Morrey closed it in the plane [@morrey1938], and De Giorgi and Nash in all dimensions.

::: example ex:edg-material (A conductor that saturates)
Let $G(p) = \frac12 |p|^2 + \frac12 \sqrt{1 + |p|^2}$. The flux for the temperature gradient $p$ is
$$ \nabla G(p) = \Big( 1 + \frac{1}{2 \sqrt{1 + |p|^2}} \Big) \, p . $$
The conductivity falls from $1.5$ to $1$ when the gradient grows. The matrix $D^2 G(p)$ has the eigenvalue $1 + \frac12 (1 + |p|^2)^{-3/2}$ in the direction $p$ and $1 + \frac12 (1 + |p|^2)^{-1/2}$ in the orthogonal directions. So @eq:edg-convex holds with $a_0 = 1$ and $a_1 = \frac32$, and each weak solution is smooth.
:::

::: example ex:edg-area (The area)
Let $G(p) = \sqrt{1 + |p|^2}$, so that $\int_U G(\nabla u) \, dx$ is the area of the graph of $u$. The eigenvalues of $D^2 G(p)$ are $(1 + |p|^2)^{-3/2}$ and $(1 + |p|^2)^{-1/2}$. They have no positive lower bound, and @thm:edg-smooth does not apply. Suppose that we know $|\nabla u| \le M$. We change $G$ for $|p| > M$ only. Let $\tilde G(p) = h(|p|)$, where $h(0) = 1$, $h'(0) = 0$, and $h''(r) = (1 + r^2)^{-3/2}$ for $r \le M$. For $r \ge M$ continue $h''$ as a smooth function with values between two positive constants. The eigenvalues of $D^2 \tilde G$ are $h''(r)$ and $\frac{h'(r)}{r}$, which is a mean of $h''$. So $\tilde G$ satisfies @eq:edg-convex, and $u$ solves the equation for $\tilde G$. A Lipschitz solution of the minimal surface equation is smooth. Chapter 11 finds the bound $M$.
:::

One equation is essential here. For a system of equations with several unknown functions the analog of @thm:edg-holder is false for $n \ge 3$. Chapter 12 has an example, which De Giorgi found himself.

::: check chk:edg-hilbert
1. Why does the proof of @thm:edg-smooth not use $\partial_k u$ from the start?
2. At which place would @thm:edg-smooth fail if $A_h$ had constants of ellipticity that depend on $h$?
3. Is $u = |x|$ in $B_1$ a weak solution of @eq:edg-euler for some $G$ that satisfies @eq:edg-convex?
4. Let $G \in C^{2}$ only. What does the proof still give?
:::

## Minimizers without an equation {#sec:edg-n17-link link=N17}

This optional section links the chapter to N17 on the calculus of variations. The rest of the book does not depend on it.

N17 starts from an energy $\int_U G(x, u, \nabla u) \, dx$ and asks for functions that minimize it. The existence of a minimizer in $W^{1,p}(U)$ follows from weak compactness, if $G$ is convex in its last variable. The minimizer is a function in a Sobolev space, and @thm:edg-smooth is the bridge from it to a function that one can differentiate.

De Giorgi's method can do more than the proof above shows. Our proofs of @thm:edg-bounded and @thm:edg-holder used only the level inequalities for $u$ and $-u$. A minimizer satisfies them directly. Compare the energy of $u$ with that of $u - \eta (u - k)_+$, for a function $\eta$ with $\eta = 1$ on $B_\rho$ and $\eta = 0$ outside $B_r$. If $a_0 |p|^2 \le G \le a_1 |p|^2$, then the comparison gives
$$ \int_{B_\rho} |\nabla (u - k)_+|^2 \, dx \le C \int_{B_r \setminus B_\rho} |\nabla (u - k)_+|^2 \, dx + \frac{C}{(r - \rho)^2} \int_{B_r} (u - k)_+^2 \, dx , $$ {#eq:edg-minimizer}
and filling the hole as in @exr:edq-hole gives an inequality of the kind @eq:edg-levels. So a minimizer is Hölder continuous even if $G$ is not differentiable, so that there is no equation. N17 also treats energies with $|p|^m$ in place of $|p|^2$, for which the equation degenerates where $\nabla u = 0$.
