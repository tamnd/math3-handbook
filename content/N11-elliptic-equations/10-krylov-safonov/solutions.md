---
title: Solutions
---

## Answers to the checks

::: answer chk:eks-opening
1. For each $b > 0$. For $b = 1$ we get $\gamma = 1 - \frac12 = \frac12$ and $p < \frac{2}{3/2} = \frac43$.
2. The comparison principle is about functions of class $C^2$ in $U$, and the equation must hold at every point. At $0$ the function $|x|^\gamma$ is not differentiable. In $B_1 \setminus \{ 0 \}$ the principle applies, but there the boundary has the additional point $0$, where $u = -1$.
3. Only for $b = 0$. For $b \ne 0$ the limits of $A(x)$ along two axes are different.
:::

::: answer chk:eks-abp
1. For $|x|^2$ the set is empty: at a contact point the Hessian would be $\le 0$, but it is $2I$. For $x_1$ it is $B_1$, because the graph is itself a plane.
2. At the start: where $u > m \ge 0$, the term $cu$ is $\ge 0$, and we can omit it.
3. The function $-u$ satisfies $-A : D^2 (-u) + c(-u) \le -f \le f_-$. So
$$ \min_{\bar U} u \ge - \max_{\partial U} u_- - C_n \, \frac{d}{a_0} \, \lVert f_- \rVert_{L^n(U)} . $$
4. $\max u \le C_n \, \frac{d}{a_0} \, |E|^{1/n}$.
:::

::: answer chk:eks-strong
1. For all $p \ge 2$. For $p = 1.5$ the bound @eq:eks-uniform-sup fails, because the maximum principle needs $u \in W^{2,2}$ inside $U$. The estimate @eq:eks-uniform-global is still true.
2. Apply @prop:eks-abp-drift with $f = 0$ to $u$ and to $-u$. This gives $\max u \le \max_{\partial U} g_+$ and $\max (-u) \le \max_{\partial U} g_-$.
3. For $u \in W^{2,p}(U)$ and an $A$ that is only continuous, $\operatorname{div}(A \nabla u)$ need not be a function. So this operator does not map $X$ to $L^p(U)$.
:::

::: answer chk:eks-measure
1. Let $x_0 \le y$; the other case is symmetric. On $[-2, y]$ the graph lies above the segment from $(-2, 0)$ to $(y, u(y))$. So $1 \ge u(x_0) \ge \frac{x_0 + 2}{y + 2} \, u(y)$ and $u(y) \le \frac{y + 2}{x_0 + 2} \le \frac{3.5}{0.5} = 7$.
2. $\varphi$ is not bounded and not of class $C^2$ at $0$. There is no $M$, and $-A : D^2 \varphi \to -\infty$ at $0$ although $w = \varphi - u$ has its maximum $\infty$ there. So the maximum principle does not apply to $w$.
3. Yes. The proof gives $\frac12 \le C_* C_\varphi \, |\{ u < M \} \cap Q_1|^{1/p}$ with the new constant $C_*$. So $\varepsilon_0$ and $\mu$ are other positive numbers, and the norm of $f_-$ is the one of $L^p$. It is only important that the integral in the bound runs over the set where $w > 0$.
:::

::: answer chk:eks-covering
1. The dyadic intervals with $|E \cap Q| > \frac12 |Q|$ are $[0, \frac14]$ and all those inside of it. The interval $[0, \frac12]$ has exactly one half. The predecessors are $[0, \frac12]$ and smaller ones, so $G = [0, \frac12]$. Here $|E| = \frac12 |G|$.
2. The rescaled function $v$ solves an equation with the matrix $A(y_0 + 2^{-i} y)$. It is another matrix for each cube.
3. $N = 0$, so $|\{ u > t \} \cap Q_1| = 0$ for all $t > 0$. Since $u$ is continuous, $u = 0$ in $Q_1$.
:::

::: answer chk:eks-harnack
1. The decay is used for $v$, which is a multiple of $\nu h - u$ after a change of scale. This function satisfies the hypothesis of @thm:eks-weak-harnack only if we also know $-A : D^2 u \le f$.
2. $\theta = \max(\frac{8}{10}, \frac34) = 0.8$ and $\gamma = \log_2 1.25 = 0.322$.
3. For each $R$ we have $\sup_{B_R} u \le C \inf_{B_R} u \le C u(0) = 0$.
:::

::: answer chk:eks-nonlinear
1. The first with $a_0 = a_1 = 1$. The second with $a_0 = \frac12$ and $a_1 = \frac32$, because $F_{ij}(N) = (1 + \frac12 \cos(\operatorname{tr} N)) \, \delta_{ij}$. The third is not: at $N = 0$ all $F_{ij}$ are $0$ for $n \ge 2$.
2. $5 \cdot 3 + 1 \cdot (-1) = 14$.
3. By @eq:eks-difference $w = u - v$ satisfies $A : D^2 w = 0$ in $U$ with a measurable $A$ that has the bounds $a_0$ and $a_1$, and $w = 0$ on $\partial U$. By @cor:eks-uniqueness $w = 0$.
:::

::: answer chk:eks-computing
1. $a_{12} = -1$, so the weights are $1$, $2$, $0$ and $1$.
2. For all $\kappa \ge 1$: $a_{11} = a_{22} = \frac{\kappa + 1}{2}$ is larger than $a_{12} = \frac{\kappa - 1}{2}$.
3. It is $0$, because all fourth derivatives are $0$.
4. $E$ is the constant $\beta(0) = \max u$, where the maximum runs over all given points. The count is $1$ if the maximum over the inner points is larger than the maximum over the boundary points, and $0$ if it is not.
:::

## Solutions to the exercises

::: solution exr:eks-four-dimensions
$\gamma = 1 - \frac36 = \frac12$ and $p < \frac{4}{3/2} = \frac83$. In general the limit is $\frac{4(1 + b)}{4 + b}$. It is larger than $3$ if and only if $4 + 4b > 12 + 3b$, that is, $b > 8$.
:::

::: solution exr:eks-cosine
$u$ is even, so look at $y \ge 0$. For $y > \frac\pi2$ we have $u'' > 0$, and $y$ is no contact point. For $0 \le y \le \frac\pi2$ let $l$ be the tangent at $y$. On $[-\frac\pi2, \frac\pi2]$ the function is concave, so $u \le l$. On $[\frac\pi2, 3]$ it is convex, so $u - l$ is largest at an end. So on the right side everything depends on the end $3$. The condition is
$$ q(y) = \cos y - (3 - y) \sin y - \cos 3 \ge 0 . $$
On the left side $l \ge u(y) \ge 0 \ge u$ holds for $x \le -\frac\pi2$, since $l$ decreases. We have $q'(y) = -(3 - y) \cos y < 0$ for $y < \frac\pi2$, $q(0) > 0$ and $q(\frac\pi2) < 0$. So there is one zero $y_*$, and a calculator gives $q(0.87) = 0.007$ and $q(0.875) = -0.00004$. The contact set is $[-y_*, y_*]$ with $y_* = 0.87$.

The slopes $-\sin y$ at contact points fill $[-0.77, 0.77]$. Here $m = 0$, $M = 1$ and $d = 6$, so @eq:eks-slopes promises only $(-\frac16, \frac16)$.
:::

::: solution exr:eks-means
1. The eigenvalues $\lambda_i \ge 0$ of $M$ have the product $\det M$ and the sum $\operatorname{tr} M$. So this is the inequality of the means. The sides are equal if and only if all $\lambda_i$ are equal, that is, $M = \lambda I$.
2. $A = (\det M)^{1/n} M^{-1}$ has $\det A = 1$ and $\operatorname{tr}(AM) = n (\det M)^{1/n}$. For each $M > 0$ there is an $A$ with equality in @eq:eks-det-trace. So for $M > 0$ we have $n (\det M)^{1/n} = \min \{ \operatorname{tr}(AM) : A > 0, \ \det A = 1 \}$.
:::

::: solution exr:eks-classify
The equations 1 and 4 are linear in the second derivatives. They are not fully nonlinear.

Equation 2 is fully nonlinear. It is Bellman's operator with the matrices $I$ and $\operatorname{diag}(2, 1)$. It is not of class $C^1$, but the inequality for differences holds with $a_0 = 1$ and $a_1 = 2$.

Equation 3 is $\det D^2 u = 1$. It is fully nonlinear, and it is elliptic for convex $u$. There is no uniform bound: the matrix of the $F_{ij}$ at $N = \operatorname{diag}(s, \frac1s)$ is $\operatorname{diag}(\frac1s, s)$.
:::

::: solution exr:eks-nonuniqueness
1. We have $\gamma < 1$ since $1 + b > 0$, and $\gamma > 0$ if and only if $1 + b > n - 1$. With $e = \frac{x}{|x|}$ we get $A e = (1 + b) e$, and $A \xi = \xi$ for $\xi \perp e$.
2. $\nabla |x|^\gamma = \gamma |x|^{\gamma - 2} x$, and the second derivatives form the matrix $\gamma |x|^{\gamma - 2} \big( I + (\gamma - 2) \, e \otimes e \big)$. It has the eigenvalue $\gamma (\gamma - 1) |x|^{\gamma - 2}$ for $e$ and $\gamma |x|^{\gamma - 2}$ for $\xi \perp e$. The trace with $A$ is $(1 + b)$ times the first one plus $n - 1$ times the second one.
3. Let $(2 - \gamma) p < n$. Then also $(1 - \gamma) p < n$, and @prop:esb-powers with $a = -\gamma$ gives $|x|^\gamma \in W^{1,p}(B_1)$ with the gradient above. Let $v = \gamma |x|^{\gamma - 2} x_i$. Away from $0$ it is smooth, $|v| \le |x|^{\gamma - 1}$ and $|\nabla v| \le C |x|^{\gamma - 2}$, and the last function is in $L^p(B_1)$. For $\chi \in C_c^\infty(B_1)$ integrate by parts in $B_1 \setminus B_r$. The boundary term is at most $C r^{n-1} r^{\gamma - 1}$, which tends to $0$, because $n - 2 + \gamma > 0$. So the derivatives away from $0$ are the weak derivatives of $v$ in $B_1$. Conversely, a weak second derivative agrees with the classical one away from $0$. The matrix has the norm $\ge c \, |x|^{\gamma - 2}$ with $c = \gamma (1 - \gamma) > 0$, and this is not in $L^p(B_1)$ for $(2 - \gamma) p \ge n$.
:::

::: solution exr:eks-one-dimension
1. Let $M = \max u - m > 0$ and $u(x_0) = m + M$. Let $(\alpha, \beta)$ be the largest interval about $x_0$ in which $u > m$. Then $u(\alpha) = u(\beta) = m$. By the mean value theorem there are $\xi_1 \in (\alpha, x_0)$ and $\xi_2 \in (x_0, \beta)$ with $u'(\xi_1) = \frac{M}{x_0 - \alpha}$ and $u'(\xi_2) = -\frac{M}{\beta - x_0}$. So
$$ \frac{4M}{d} \le \frac{M}{x_0 - \alpha} + \frac{M}{\beta - x_0} = \int_{\xi_1}^{\xi_2} (-u'') \, dx \le \frac{1}{a_0} \int_{\{ u > m \}} f_+ \, dx . $$
The first inequality holds because $\frac1s + \frac1t \ge \frac{4}{s + t}$ and $\beta - \alpha \le d$. In the last one we used that $-u'' \le \frac{f}{a} \le \frac{f_+}{a_0}$.
2. Let $a = a_0$. Take a hat with the height $1$ over $\frac d2$ and the slopes $\pm \frac2d$, and round the top in an interval of length $\varepsilon$, so that $u'$ is continuous and piecewise linear. Then $\int (-a_0 u'') \, dx = \frac{4 a_0}{d}$ and $\max u \ge 1 - \frac{\varepsilon}{d}$. With $\varepsilon \to 0$ no smaller constant is possible.
3. $C_1 \frac{d}{a_0} = \frac{d}{2 a_0}$, twice as much.
:::

::: solution exr:eks-small-volume
The equation gives almost everywhere
$$ -A : D^2 u + b \cdot \nabla u + c_+ u = Lu + c_- u \le c_- u_+ . $$
The operator on the left has a zeroth coefficient $\ge 0$. @prop:eks-abp-drift with $m = 0$ gives
$$ \max_{\bar U} u_+ \le C d \, \lVert c_- u_+ \rVert_{L^n(U)} \le \Big( C d \, |U|^{1/n} \sup_U c_- \Big) \max_{\bar U} u_+ . $$
The number in the bracket is smaller than $1$. So $\max u_+ = 0$.
:::

::: solution exr:eks-approximation
1. $D^2 v = -2 \kappa I$ and $\operatorname{tr} A = n + b$. So $\kappa = \frac{1}{2(n + b)}$.
2. $A_k$ is smooth, with eigenvalues between $1$ and $1 + b$. So $u_k$ exists by @thm:eks-solvability, for example in $W^{2,2n}(B_1)$. The difference $w = u_k - v$ satisfies
$$ -A_k : D^2 w = 1 - \frac{\operatorname{tr} A_k}{n + b} = \frac{b \, (1 - \psi(k |x|))}{n + b} . $$
This is between $0$ and $1$, and it is $0$ for $|x| \ge \frac1k$. By @thm:eks-abp, for $w$ and $-w$, with $d = 2$ and $a_0 = 1$
$$ \max |u_k - v| \le 2 \, C_n \, |B_{1/k}|^{1/n} = 2 \, C_n \, \omega_n^{1/n} \, \frac1k = \frac{2}{nk} . $$
3. It chooses $t = 0$, the only one in $W^{2,n}(B_1)$. The error in the equation is of size $1$ on a set of small measure. It is small in $L^n$, and this norm controls the solution with a constant that is the same for all $k$. For $|x|^\gamma$ the error in the equation is not small in $L^n$, as @ex:eks-power-holder shows.
:::

::: solution exr:eks-line
1. $|E| = \frac38 \le \frac12$. The interval $[0, \frac12]$ contains the part $\frac12$ of $E$, $[\frac12, 1]$ the part $\frac14$, and $[\frac12, \frac34]$ the part $\frac12$. None of them is more than one half full. The largest full ones are $[0, \frac14]$ and $[\frac12, \frac58]$, with the predecessors $[0, \frac12]$ and $[\frac12, \frac34]$. Smaller dyadic intervals in $E$ have predecessors in these sets. So $G = [0, \frac34]$, and $|E| = \frac38 = \frac12 |G|$. There is equality.
2. Let $E = G = [0, 1]$. The condition on the predecessors holds, because $G$ is everything, but $|E| = 1 > \frac12 |G|$.
:::

::: solution exr:eks-liouville
1. Fix $x$ and $y$, and let $R > |x| + |y|$. By @thm:eks-holder with $x_0 = 0$ and $f = 0$
$$ |u(x) - u(y)| \le C \, \Big( \frac{|x - y|}{R} \Big)^\gamma K \, (1 + 2R)^\beta \to 0 \qquad (R \to \infty) . $$
2. Let $m = \inf u$. The function $u - m$ is a solution $\ge 0$. By @thm:eks-harnack
$$ \sup_{B_R} (u - m) \le C \inf_{B_R} (u - m) . $$
The right side tends to $0$ for $R \to \infty$, and the left side increases with $R$. So $u = m$.
:::

::: solution exr:eks-flat-boundary
1. Let $v \in W^{1,n}(B_2^+)$. For $\chi \in C_c^\infty(B_2)$ let $\chi_\pm = \chi \pm \chi \circ S$ in $B_2^+$. We need two facts.

   *Even extension.* For $\tilde v = v \circ S$ below the plane $\int_{B_2} \tilde v \, \partial_n \chi \, dx = \int_{B_2^+} v \, \partial_n \chi_- \, dx$. Since $\chi_- = 0$ on the flat side, we can integrate by parts without a boundary term. For $i < n$ we have $\int_{B_2} \tilde v \, \partial_i \chi \, dx = \int_{B_2^+} v \, \partial_i \chi_+ \, dx$, and $\partial_i$ is tangential, so there is no boundary term. So $\tilde v \in W^{1,n}(B_2)$.

   *Odd extension.* If $v$ has the trace $0$ on the flat side, the same works for $\tilde v = -v \circ S$ below the plane, because the boundary terms contain $v$.

   Now $u$ has the trace $0$. So $\tilde u \in W^{1,n}(B_2)$, where $\partial_i \tilde u$ for $i < n$ is the odd extension of $\partial_i u$, and $\partial_n \tilde u$ is the even extension of $\partial_n u$. For $i < n$ also $\partial_i u$ has the trace $0$. Indeed, for $\chi \in C_c^\infty(B_2)$
$$ \int_{B_2^+} \partial_i u \, \partial_n \chi \, dx = -\int_{B_2^+} u \, \partial_{in} \chi \, dx = \int_{B_2^+} \partial_n u \, \partial_i \chi \, dx = -\int_{B_2^+} \partial_{in} u \, \chi \, dx , $$
and by @cor:esb-green the first and the last integral differ by the integral of $\partial_i u \, \chi$ over the flat side. So all first derivatives of $\tilde u$ are in $W^{1,n}(B_2)$.
2. Below the plane $D^2 \tilde u(x) = -S \, D^2 u(Sx) \, S$. So $-\tilde A : D^2 \tilde u = \tilde f$ with $\tilde A(x) = S A(Sx) S$ and $\tilde f(x) = -f(Sx)$ for $x_n < 0$. $S$ is orthogonal, so $\tilde A(x)$ has the eigenvalues of $A(Sx)$.
3. @thm:eks-holder holds for $\tilde u$ in $B_2$. We have $\sup_{B_2} |\tilde u| = \sup_{B_2^+} |u|$ and $\lVert \tilde f \rVert_{L^n(B_2)} \le 2 \lVert f \rVert_{L^n(B_2^+)}$.
4. In general no. The entries $a_{in}$ with $i < n$ change their sign at the plane. They are continuous there only if they are $0$ on it. The Schauder estimates need Hölder continuous coefficients, so there the reflection is good only for special matrices such as $I$. In this chapter a jump of the coefficients does no harm.
:::

::: solution exr:eks-drift
1. At a contact point $-D^2 u \ge 0$, so $-A : D^2 u \ge 0$. Since $cu \ge 0$ where $u > m$, we have $-A : D^2 u \le f_+ + |b| \, |\nabla u|$. With $(s + t)^n \le 2^{n-1} (s^n + t^n)$
$$ (-A : D^2 u)^n \le 2^{n-1} \Big( \frac{f_+^n}{\mu^n} \, \mu^n + |b|^n \, |\nabla u|^n \Big) , $$
and we replace $\mu^n$ and $|\nabla u|^n$ by their sum.
2. Let $E$ be the set of these points. By @eq:eks-slopes, @eq:eks-area, @eq:eks-det-trace and part 1
$$ \int_{B_{M/d}} g(p) \, dp \le \int_E g(\nabla u) \, \Big( \frac{-A : D^2 u}{n a_0} \Big)^n dx \le \frac{2^{n-1}}{(n a_0)^n} \int_U \Big( \frac{f_+^n}{\mu^n} + |b|^n \Big) dx \le K . $$
In polar coordinates with $R = \frac Md$ the left side is
$$ n \omega_n \int_0^R \frac{r^{n-1}}{r^n + \mu^n} \, dr = \omega_n \log \Big( 1 + \frac{R^n}{\mu^n} \Big) . $$
Solve for $M$. If $f_+ \ne 0$, take $\mu = \lVert f_+ \rVert_{L^n(U)}$. If $f_+ = 0$, let $\mu \to 0$.
3. Take $\delta$, $K$, $V$ and $u_\varepsilon$ from the proof of @thm:eks-abp. On the set $E_\varepsilon$
$$ -A : D^2 u_\varepsilon + b \cdot \nabla u_\varepsilon \le f_+ + h_\varepsilon , \qquad h_\varepsilon = \sqrt n \, a_1 \, |D^2 u - D^2 u_\varepsilon| + |b| \, |\nabla u - \nabla u_\varepsilon| . $$
Parts 1 and 2 hold for $u_\varepsilon$ in $V$ with $f_+ + h_\varepsilon$ in the place of $f_+$. So
$$ M - 3 \delta \le C d \, \big( \lVert f_+ \rVert_{L^n(U)} + \lVert h_\varepsilon \rVert_{L^n(V)} \big) , $$
with a $C$ that depends only on $n$, $a_0$ and $\lVert b \rVert_{L^n(U)}$. Because $b$ is bounded and $u_\varepsilon \to u$ in $W^{2,n}(V)$, the last norm tends to $0$. For this step we need the bound of $b$. The constant does not contain it.
:::

::: solution exr:eks-c1-proof
1. Let $\rho_0 = \frac{t - s}{4}$, so that $B_{2 \rho_0}(z) \subset B_{t'}$ for $z \in B_s$. For small $|h|$ the function $w_h$ is of class $C^2$ on $\bar B_{t'}$. By @eq:eks-difference it solves $A_h : D^2 w_h = 0$ with bounds $a_0$ and $a_1$. @thm:eks-holder in $B_{2 \rho_0}(z)$ gives
$$ |w_h(z) - w_h(y)| \le C \, \Big( \frac{|z - y|}{\rho_0} \Big)^\gamma \sup_{B_{t'}} |w_h| \qquad \text{for } y \in B_{\rho_0}(z) . $$
For $y, z \in B_s$ with $|y - z| \ge \rho_0$ the same is true with $C = 2$. Let $h \to 0$. Then $w_h \to \nabla u \cdot e$ uniformly on $\bar B_{t'}$, because $u \in C^2(B_1)$. For given $y$ and $z$ take for $e$ the direction of $\nabla u(z) - \nabla u(y)$.
2. Let $e$ be the direction of $\nabla u(y)$. By the mean value theorem there is a point $\xi$ on the segment from $y$ to $y + \rho e$ with $\nabla u(\xi) \cdot e = \frac1\rho (u(y + \rho e) - u(y)) \le \frac2\rho S$. Both points are in $B_t$. So $|\nabla u(y)| = \nabla u(y) \cdot e \le \nabla u(\xi) \cdot e + \rho^\gamma [\nabla u]_t$.
3. Together, with $\rho = \eta (t - s)$ and $\eta \le \frac14$,
$$ [\nabla u]_s \le C \eta^\gamma \, [\nabla u]_t + \frac{2C}{\eta} \, (t - s)^{-1-\gamma} \, S . $$
Choose $\eta$ with $C \eta^\gamma \le \frac12$. The function $s \mapsto [\nabla u]_s$ is bounded on $[\frac12, \frac34]$, because $\nabla u$ is Lipschitz continuous on $\bar B_{3/4}$. @lem:esc-absorb with the exponent $1 + \gamma$ gives $[\nabla u]_{1/2} \le C S$.
4. Let $y \in B_{1/2}$, and let $e$ be as in part 2. On the segment from $0$ to $\frac14 e$ there is a $\xi$ with $\nabla u(\xi) \cdot e = 4 \, (u(\frac14 e) - u(0)) \le 8S$. Since $|y - \xi| < 1$, we have $|\nabla u(y)| \le 8S + [\nabla u]_{1/2}$.
:::

::: solution exr:eks-plane
1. $\Delta w - \theta A : D^2 w = (I - \theta A) : D^2 w$, and by Cauchy-Schwarz it is at most $|I - \theta A| \, |D^2 w|$. With the eigenvalues $\lambda$ and $\kappa$ of $A$
$$ |I - \theta A|^2 = 2 - 2 \theta \operatorname{tr} A + \theta^2 |A|^2 = 2 - \frac{(\operatorname{tr} A)^2}{|A|^2} = \frac{(\lambda - \kappa)^2}{\lambda^2 + \kappa^2} = 1 - \frac{2}{\frac\lambda\kappa + \frac\kappa\lambda} . $$
This is largest for the largest quotient, $\frac{a_1}{a_0}$, and there it is $q^2$.
2. By @eq:edq-convex, for the function $w$ with $f = -\Delta w$,
$$ \lVert D^2 w \rVert \le \lVert \Delta w \rVert \le \lVert \theta A : D^2 w \rVert + q \, \lVert D^2 w \rVert . $$
3. Let $X = H^2(U) \cap H_0^1(U)$. By the same theorem and the Poincaré inequality $\lVert D^2 w \rVert$ is a norm on $X$ that is equivalent to the norm of $H^2(U)$, so $X$ is complete with it. For $w \in X$ let $Tw = u \in X$ be the solution of $-\Delta u = \theta f + \theta A : D^2 w - \Delta w$. The right side is in $L^2(U)$, since $\theta$ is bounded. For $w_1, w_2 \in X$
$$ \lVert D^2 (Tw_1 - Tw_2) \rVert \le \lVert (\theta A - I) : D^2 (w_1 - w_2) \rVert \le q \, \lVert D^2 (w_1 - w_2) \rVert . $$
So $T$ is a contraction and has exactly one fixed point. The equation $Tu = u$ says $\theta f + \theta A : D^2 u = 0$, and $\theta > 0$.
4. Here $\operatorname{tr} A = 3 + b$ and $|A|^2 = 2 + (1 + b)^2$. The condition is $(3 + b)^2 > 2 \, \big( 2 + (1 + b)^2 \big)$, that is, $b^2 - 2b - 3 < 0$, or $b < 3$. The function is in $W^{2,2}(B_1)$ if $2 < \frac{3(1 + b)}{3 + b}$, that is, $b > 3$. So in this family the condition of Cordes is sharp: below $b = 3$ there is uniqueness in $H^2 \cap H_0^1$, and above it there is none.
:::

::: solution exr:eks-hitting
1. Suppose that $w(x_0) < \frac1M$ for some $x_0 \in Q_3$. Then $x_0 \notin F$. Let $W = \varphi - M w$ in the open set $B \setminus F$, with $\varphi$ from @lem:eks-barrier. On $\partial B$ we have $W = \varphi \le 0$, and on $F$ we have $W = \varphi - M \le 0$. But $W(x_0) > 2 - 1 = 1$. As in the proof of @lem:eks-measure, @thm:eks-abp gives
$$ 1 \le C_* C_\varphi \, |Q_1 \setminus F|^{1/n} . $$
So $|Q_1 \setminus F| \ge (C_* C_\varphi)^{-n} \ge \mu$, and $|F| \le 1 - \mu$.
2. Part 1 has a more general form. Let $v \ge 0$ be continuous on $Q_{4 \sqrt n}$, let $F'$ be closed, $v \ge M$ on $F'$, and let $v$ solve an equation $A' : D^2 v = 0$ outside of $F'$, with the bounds $a_0$ and $a_1$. If $\min_{Q_3} v \le 1$, then $|\{ v < M \} \cap Q_1| \ge \mu$. The proof is the one of the lemma for $W = \varphi - v$ in $B \setminus F'$: where $W > 0$, we have $v < \varphi \le M$.

   The cube $Q_{4 \sqrt n}$ lies in $\bar B_{2n}$. Let $\lambda \ge 1$ with $\lambda \min_{Q_3} w \le 1$. We show $|\{ \lambda w > M^k \} \cap Q_1| \le (1 - \mu)^k$ for all $k \ge 1$ with $M^k \le \lambda$. The proof of @eq:eks-induction works without change: the function $v(y) = M^{-(k-1)} \lambda w(y_0 + 2^{-i} y)$ is equal to $M^{-(k-1)} \lambda \ge M$ at the points that belong to $F$. If $M^k < \lambda$, then $F$ is a part of $\{ \lambda w > M^k \}$, and so $\eta \le (1 - \mu)^k$.

   This bounds $k$, so it bounds $\lambda$. In particular $\min_{Q_3} w > 0$, because for $w(x) = 0$ every $\lambda$ would be allowed. If $\min_{Q_3} w = 1$, there is nothing to show. If not, take $\lambda = (\min_{Q_3} w)^{-1}$ and the largest $k \ge 0$ with $M^k < \lambda$. Then $\lambda \le M^{k+1}$ and $k \le \frac{\log \eta}{\log(1 - \mu)}$. With $\varepsilon$ from the proof of @thm:eks-weak-harnack
$$ \min_{Q_3} w \ge \frac{1}{M^{k+1}} \ge \frac{1}{M} \, \eta^{1/\varepsilon} = c . $$
3. One of the sets $\{ u \ge \frac12 \}$ and $\{ u \le \frac12 \}$ has at least the measure $\frac12$ in $Q_1$. In the first case @eq:eks-decay for $R = 1$, $f = 0$ and each $t < \frac12$ gives $\frac12 \le C \, (N / t)^\varepsilon$ with $N = \min_{Q_3} u$. For $t \to \frac12$ this is $u \ge c = \frac12 (2C)^{-1/\varepsilon}$ on $Q_3$. In the second case use $1 - u$, and get $u \le 1 - c$ on $Q_3$. So in both cases the oscillation on $Q_3$ is at most $1 - c$. This is @eq:eks-osc without Harnack's inequality, and it needs only a lower bound for sets of positive measure. In the words of paths: from each point of $Q_3$ a set that fills half of $Q_1$ is hit with a probability that is not small.
:::

::: solution exr:eks-two-limits
1. By @thm:eks-abp $|u_k| \le \max_{\partial U} |g| + C_n \frac{d}{a_0} \lVert f \rVert_{L^n(U)}$ for all $k$. By @thm:eks-holder the $u_k$ have a common Hölder bound on each compact subset. The theorem of Arzelà and Ascoli and a diagonal sequence give the claim.
2. We have $-A_k : D^2 (u - u_k) = (A - A_k) : D^2 u$ almost everywhere. The right side tends to $0$ almost everywhere, and it is at most $2 \sqrt n \, a_1 |D^2 u| \in L^n(U)$. By dominated convergence it tends to $0$ in $L^n(U)$. The function $u - u_k$ is continuous on $\bar U$ and $0$ on $\partial U$. So @thm:eks-abp gives
$$ \max_{\bar U} |u - u_k| \le C_n \, \frac{d}{a_0} \, \lVert (A - A_k) : D^2 u \rVert_{L^n(U)} \to 0 . $$
3. For this $A$ and these data there is no solution in $W^{2,n}(U)$. If there were one, both limits would be equal to it. So the theorem on uniqueness is not touched, but existence fails in $W^{2,n}(U)$. For a convex $U$ in the plane part 3 of @exr:eks-plane gives a solution $v \in W^{2,2}(U) \cap H_0^1(U)$ of $-A : D^2 v = f + A : D^2 g$ for each $A$, and $u = v + g$. By part 2 all limits agree.
:::

::: solution exr:eks-compute
The matrices come from the function `Field`, and `Oscillation` takes the largest and the smallest value in a disc:

```go file=examples/N11/nondivergence/nondivergence.go region=field
// Field returns a matrix for each point: the eigenvalues are lo and hi, and the
// direction of hi is random.
func Field(n int, lo, hi float64, seed int64) func(i, j int) Matrix {
    r := rand.New(rand.NewSource(seed))
    m := make([]Matrix, (n+1)*(n+1))
    for k := range m {
        s, c := math.Sincos(math.Pi * r.Float64())
        m[k] = Matrix{hi*c*c + lo*s*s, (hi - lo) * s * c, hi*s*s + lo*c*c}
    }
    return func(i, j int) Matrix { return m[i*(n+1)+j] }
}

// Oscillation returns the largest minus the smallest value of u at the points
// at distance at most r from the point (i0, j0), in units of the grid.
func Oscillation(u [][]float64, i0, j0, r int) float64 {
    low, high := math.Inf(1), math.Inf(-1)
    for i := i0 - r; i <= i0+r; i++ {
        for j := j0 - r; j <= j0+r; j++ {
            if (i-i0)*(i-i0)+(j-j0)*(j-j0) <= r*r {
                low, high = math.Min(low, u[i][j]), math.Max(high, u[i][j])
            }
        }
    }
    return high - low
}
```

With the tolerance $10^{-8}$ and four random fields the oscillations in the four discs are

| Field | $2h$ | $4h$ | $8h$ | $16h$ |
| --- | --- | --- | --- | --- |
| 1 | $0.0741$ | $0.1477$ | $0.2914$ | $0.5585$ |
| 2 | $0.0738$ | $0.1471$ | $0.2903$ | $0.5544$ |
| 3 | $0.0736$ | $0.1468$ | $0.2896$ | $0.5538$ |
| 4 | $0.0733$ | $0.1462$ | $0.2888$ | $0.5545$ |

The logarithms to the base $2$ of the quotients are about $1.00$, $0.98$ and $0.94$, with the mean $0.97$. So one reads off an exponent close to $1$, much better than the small $\gamma$ of @thm:eks-holder. There are two reasons. In the plane solutions have Hölder continuous first derivatives for all $A$ [@nirenberg1953b]. And a field that is random and independent at each point averages out: on a large scale the random walk with these weights looks like one with a constant matrix. The theorem is about the worst field, and a random field is far from the worst one.
:::

::: solution exr:eks-lean-means
Put $(1, 0)$ and $(0, 1)$ into the quadratic form to get $a, c \ge 0$. With $(-b, a)$ and $(c, -b)$ we get $a (ac - b^2) \ge 0$ and $c (ac - b^2) \ge 0$. If $a + c > 0$, this gives $ac - b^2 \ge 0$. If $a = c = 0$, the vector $(1, -b)$ gives $-2b^2 \ge 0$. The second claim follows from $(a + c)^2 - 4 (ac - b^2) = (a - c)^2 + 4b^2$.

```lean
import Mathlib

/-- A symmetric 2 x 2 matrix with a quadratic form that is nowhere negative has a determinant
`≥ 0`, and twice the square root of the determinant is at most the trace. -/
theorem det_trace_two (a b c : ℝ) (h : ∀ x y : ℝ, 0 ≤ a * x ^ 2 + 2 * b * x * y + c * y ^ 2) :
    0 ≤ a * c - b ^ 2 ∧ 2 * Real.sqrt (a * c - b ^ 2) ≤ a + c := by
  have ha : 0 ≤ a := by linarith [h 1 0]
  have hc : 0 ≤ c := by linarith [h 0 1]
  have h1 : 0 ≤ (a + c) * (a * c - b ^ 2) := by linarith [h (-b) a, h c (-b)]
  have hd : 0 ≤ a * c - b ^ 2 := by
    rcases (add_nonneg ha hc).eq_or_lt with h0 | h0
    · have ha0 : a = 0 := by linarith
      have hc0 : c = 0 := by linarith
      subst ha0
      subst hc0
      linarith [h 1 (-b)]
    · exact nonneg_of_mul_nonneg_right h1 h0
  refine ⟨hd, ?_⟩
  have h2 : Real.sqrt (a * c - b ^ 2) ≤ (a + c) / 2 :=
    Real.sqrt_le_iff.mpr ⟨by linarith, by linarith [sq_nonneg (a - c), sq_nonneg b]⟩
  linarith
```
:::
