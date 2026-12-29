---
title: The case of equality
---

The ball reaches the bound of @thm:plbd-blaschke-santalo, and by part 5 of @thm:plbd-santalo-point each ellipsoid reaches it too. In this section we prove that no other body reaches it. Here is a small case first.

::: example ex:plbd-lp-balls (The unit balls of the p-norms)
For $1 \le p < \infty$ let $B_p = \{ x \in \mathbb{R}^2 : |x_1|^p + |x_2|^p \le 1 \}$, and let $B_\infty = [-1, 1]^2$. By the inequality of Hölder, the polar of $B_p$ is $B_q$ with $1/p + 1/q = 1$, so $\mathcal{P}(B_p) = \mathcal{P}(B_q)$. A program that integrates the areas gives these values.

| $p$ | $1$ | $1.5$ | $2$ | $3$ | $4$ | $10$ |
| --- | --- | --- | --- | --- | --- | --- |
| $\mathcal{P}(B_p)$ | $8$ | $9.673597$ | $9.869604$ | $9.673597$ | $9.424778$ | $8.701945$ |

Only the disc $B_2$ reaches $\pi^2 = 9.869604$. The value for $p = 4$ is exactly $3\pi$.
:::

The proof of the case of equality has four parts.

- If $\mathcal{P}(K) = \kappa_n^2$, then each step of @prop:plbd-steiner-step keeps $M$. The cases of equality in @lem:plbd-one-dimensional and in the inequality of Brunn and Minkowski make $K$ symmetric and make the sections of $K^\circ$ centrally symmetric.
- In the plane this gives no information, since each section is a segment. A variation of $K$ gives a differential equation for $h_K$ instead, and its solutions are ellipses.
- For $n \ge 3$, a symmetric body with centrally symmetric sections has a linear reflection for each direction.
- These reflections keep the John ellipsoid of the body, and this makes the body an ellipsoid.

## Symmetry

::: proposition prop:plbd-equality-symmetric (Equality gives symmetry) {lean="none: Mathlib has no volume product"}
Let $n \ge 2$, and let $K \subseteq \mathbb{R}^n$ be a convex body with interior points, $s(K) = 0$ and $\mathcal{P}(K) = \kappa_n^2$. Let $L = K^\circ$. Then $K = -K$, $L = -L$, and each section of $L$ by a hyperplane that meets $\operatorname{int} L$ is centrally symmetric.
:::

::: proof
Fix a unit vector $u$, and use the notation of the proof of @prop:plbd-steiner-step. That proof gives $M(\operatorname{St}_u K) \ge \Phi_K(z) \ge M(K)$. By @thm:plbd-blaschke-santalo for $\operatorname{St}_u K$ and part 2 of @prop:isym-steiner,
$$ M(\operatorname{St}_u K) \le \frac{\kappa_n^2}{\operatorname{vol}(\operatorname{St}_u K)} = \frac{\kappa_n^2}{\operatorname{vol}(K)} = M(K) . $$
So $\Phi_K(z) = M(K)$, and $z = s(K) = 0$ by part 3 of @thm:plbd-santalo-point. Thus $L = K^\circ$ is the body of Step 3 of that proof, and $\int_0^\infty F = \frac12 \operatorname{vol}(L') = \frac12 \operatorname{vol}(L) = A$. Part 2 of @lem:plbd-one-dimensional gives $a_0 = b_0$ and $f = g$.

For $0 < t < a_0$, Step 3 with $t_1 = t_2 = t$ gives $D(t) \subseteq L'(t)$ for $D(t) = \frac12 L(t) + \frac12 L(-t)$. Let $d(t)$ be the $(n - 1)$-dimensional volume of $D(t)$. By part 2 of @cor:brmk-measurable and $f = g$, we have $F(t) \ge d(t) \ge f(t)$. Since $\int_0^\infty F = \int_0^\infty f$ is finite, $F = f$ almost everywhere, so $d = f$ almost everywhere on $(0, a_0)$. Since $L$ is convex, $D((1 - \lambda) t + \lambda t') \supseteq (1 - \lambda) D(t) + \lambda D(t')$. So $d^{1/(n-1)}$ is concave by the inequality of Brunn and Minkowski, and $f^{1/(n-1)}$ is concave by @thm:brmk-sections. Both are continuous on $(0, a_0)$ by @thm:cbod-lipschitz, so $d = f$ on all of $(0, a_0)$. This is the case of equality in the inequality of Brunn and Minkowski. By @thm:brmk-equality for $n \ge 3$, and since segments of equal length are translates for $n = 2$, $L(-t) = L(t) + w(t)$ for a vector $w(t) \in u^\perp$.

Next we show $L = -L$. Let $k$ be odd. By @thm:fub-tonelli and $f = g$,
$$ \int_L \langle x, u \rangle^k \, dx = \int_0^{a_0} t^k \big( f(t) - g(t) \big) \, dt = 0 . $$
This holds for each unit vector $u$, and by homogeneity for each $u \in \mathbb{R}^n$. Put $u = s_1 e_1 + \dots + s_n e_n$. Then, with multi-indices $\alpha$,
$$ 0 = \int_L \langle x, u \rangle^k \, dx = \sum_{|\alpha| = k} \frac{k!}{\alpha!} \, s^\alpha \int_L x^\alpha \, dx \qquad \text{for all } s \in \mathbb{R}^n . $$
The derivative $\partial^\alpha$ at $s = 0$ removes all terms but one and gives $k! \int_L x^\alpha \, dx = 0$. So each monomial of odd degree has the integral $0$ over $L$. Each polynomial $q$ is a sum of monomials of even and of odd degree, and the odd ones change sign under $x \mapsto -x$. So $\int_L q(x) \, dx = \int_L q(-x) \, dx = \int_{-L} q(x) \, dx$.

Let $L \subseteq RB$. The polynomials form a subalgebra of $C(RB)$ that separates points and contains the constants. By @thm:sw-stone-weierstrass they are dense, so $\int_L \psi = \int_{-L} \psi$ for each continuous $\psi$ on $RB$. Suppose that some $x \in L$ is not in $-L$. By part 4 of @prop:cvxh-closure, points of $\operatorname{int} L$ come arbitrarily near $x$, so some open ball $U \subseteq \operatorname{int} L$ misses the closed set $-L$. A continuous $\psi \ge 0$ that is positive at the centre of $U$ and $0$ outside $U$ gives $\int_L \psi > 0 = \int_{-L} \psi$. This is false, so $L = -L$.

Finally, $K = L^\circ = (-L)^\circ = -K$ by @thm:plbd-bipolar and @prop:plbd-polar-rules. A hyperplane $\{ \langle x, u \rangle = t \}$ with $t \ge 0$ that meets $\operatorname{int} L$ has $t < h_L(u) = a_0$. Since $L(-t) = -L(t)$, we get $-L(t) = L(t) + w(t)$, so $L(t)$ is symmetric about the point $-w(t)/2$.
:::

## The plane

In this part $n = 2$, $u_\theta = (\cos\theta, \sin\theta)$, $h(\theta) = h_K(u_\theta)$, and $J$ is the rotation by $\pi/2$. We treat measures on $S^1$ as measures in the angle $\gamma$. A measure $\nu$ is even if $\nu(E + \pi) = \nu(E)$ for all Borel sets $E$.

::: lemma lem:plbd-plane-segments (Two facts on the circle) {lean="none: Mathlib has no area measures of convex bodies"}

1. Let $K = -K$ be a convex body in $\mathbb{R}^2$. Then $h_K(x) = \frac14 \int_{S^1} |\langle x, Jv \rangle| \, dS_K(v)$ for all $x \in \mathbb{R}^2$.

2. Let $\nu = \nu_1 - \nu_2$ for finite Borel measures $\nu_1$, $\nu_2$ on $S^1$, and let $g(\theta) = \int |\cos(\theta - \gamma)| \, d\nu(\gamma)$. Let $I$ be an open arc, or all of $S^1$, such that on the arcs $I + \frac\pi2$ and $I - \frac\pi2$ we have $\nu = q \, d\gamma$ with a continuous function $q$. Then $g$ is twice continuously differentiable on $I$, and
$$ g''(\theta) + g(\theta) = 2 \big( q(\theta + \tfrac\pi2) + q(\theta - \tfrac\pi2) \big) \qquad (\theta \in I) . $$ {#eq:plbd-g}
:::

For $\nu = d\gamma$ the function $g$ is the constant $\int_0^{2\pi} |\cos t| \, dt = 4$, and @eq:plbd-g reads $4 = 2(1 + 1)$.

::: proof
Part 1. Let $w$ be a unit vector and $u = J^{-1} w$. The projection $K | u^\perp$ is a segment on the line $\mathbb{R} w$ of length $h_K(w) + h_K(-w) = 2 h_K(w)$, since $K = -K$. By part 1 of @thm:mixv-cauchy, $2 h_K(w) = \frac12 \int |\langle u, v \rangle| \, dS_K(v)$, and $\langle u, v \rangle = \langle Ju, Jv \rangle = \langle w, Jv \rangle$. Both sides of the claim are positively homogeneous, so it holds for all $x$.

Part 2. Fix $\theta \in I$. On the arc $A_\theta = (\theta - \frac\pi2, \theta + \frac\pi2)$ we have $\cos(\theta - \gamma) > 0$, and outside it $\cos(\theta - \gamma) \le 0$. So $g(\theta) = G(\theta) - \int \cos(\theta - \gamma) \, d\nu(\gamma)$ with
$$ G(\theta) = 2 \cos\theta \, C(\theta) + 2 \sin\theta \, S(\theta) , \qquad C(\theta) = \int_{A_\theta} \cos\gamma \, d\nu(\gamma) , \quad S(\theta) = \int_{A_\theta} \sin\gamma \, d\nu(\gamma) . $$
The last integral is $a_1 \cos\theta + b_1 \sin\theta$ with constants $a_1$ and $b_1$, and this function satisfies $y'' + y = 0$. For $\theta < \theta'$ in $I$, the arcs $A_{\theta'}$ and $A_\theta$ differ by the arcs between $\theta \pm \frac\pi2$ and $\theta' \pm \frac\pi2$, where $\nu = q \, d\gamma$ has no atoms. So
$$ C(\theta') - C(\theta) = \int_{\theta + \pi/2}^{\theta' + \pi/2} q(\gamma) \cos\gamma \, d\gamma - \int_{\theta - \pi/2}^{\theta' - \pi/2} q(\gamma) \cos\gamma \, d\gamma , $$
and by the fundamental theorem of calculus $C' = -\sin\theta \, Q$, where $Q(\theta) = q(\theta + \frac\pi2) + q(\theta - \frac\pi2)$. In the same way $S' = \cos\theta \, Q$. The terms with $Q$ cancel in $G'$, so $G' = -2 \sin\theta \, C + 2 \cos\theta \, S$, and then $G'' = -G + 2 (\sin^2\theta + \cos^2\theta) Q = -G + 2Q$. This gives @eq:plbd-g, and $g'' = 2Q - g$ is continuous.
:::

::: proposition prop:plbd-equality-plane (Equality in the plane) {lean="none: Mathlib has no volume product"}
Let $K = -K$ be a convex body in $\mathbb{R}^2$ with interior points and $\operatorname{vol}(K) \operatorname{vol}(K^\circ) = \pi^2$. Then $K$ is an ellipse with centre $0$.
:::

Here is the plan of the proof.

- A variation $K + \varepsilon M$ gives a signed measure $\nu$ with $\int h_M \, d\nu \ge 0$ for each symmetric $M$.
- With segments $M$ and part 1 of @lem:plbd-plane-segments we get $\int |\cos(\theta - \gamma)| \, d\nu(\gamma) = 0$ for all $\theta$.
- Fourier coefficients then give $\nu = 0$, that is, $S_K = c \, h^{-3} \, d\gamma$.
- Part 2 of @lem:plbd-plane-segments turns this into $h'' + h = c \, h^{-3}$, and we solve this equation.

::: proof
Step 1. Let $M = -M$ be a convex body and $\varepsilon > 0$. The body $K + \varepsilon M$ is symmetric, so its Santaló point is $0$, and @thm:plbd-blaschke-santalo gives
$$ E(\varepsilon) = \operatorname{vol}(K + \varepsilon M) \operatorname{vol}((K + \varepsilon M)^\circ) \le \pi^2 = E(0) . $$
By @thm:mixv-polynomial and part 1 of @thm:mixv-area-measure, $\operatorname{vol}(K + \varepsilon M) = \operatorname{vol}(K) + \varepsilon \int h_M \, dS_K + \varepsilon^2 \operatorname{vol}(M)$. By part 4 of @prop:plbd-radial, $\operatorname{vol}((K + \varepsilon M)^\circ) = \frac12 \int_0^{2\pi} (h + \varepsilon h_M)^{-2} \, d\gamma$, and @thm:mct-parameter-derivative gives the derivative $-\int h_M h^{-3} \, d\gamma$ at $\varepsilon = 0$, since $h$ has a positive lower bound. So $E'(0) \le 0$ gives
$$ \int h_M \, d\nu \ge 0 , \qquad \nu = c \, h^{-3} \, d\gamma - S_K , \quad c = \frac{\operatorname{vol}(K)}{\operatorname{vol}(K^\circ)} . $$
For $M = K$ the integral is $c \int h^{-2} \, d\gamma - \int h \, dS_K = 2c \operatorname{vol}(K^\circ) - 2 \operatorname{vol}(K) = 0$. For the segment $M = [-v, v]$ we have $h_M(x) = |\langle x, v \rangle|$. So $g(v) = \int |\langle x, v \rangle| \, d\nu(x) \ge 0$ for all $v$, and $g$ is continuous by @thm:mct-dominated. By part 1 of @lem:plbd-plane-segments and @thm:fub-tonelli for the two parts of $\nu$,
$$ 0 = \int h_K \, d\nu = \frac14 \int g(Jv) \, dS_K(v) . $$
So $g = 0$ on $\Sigma = J(\operatorname{supp} S_K)$, where $\operatorname{supp} S_K$ is the closed set of the $v$ whose neighbourhoods all have positive measure.

Step 2. Rule 4 of @thm:mixv-rules with $-I$ and the uniqueness in @thm:mixv-area-measure show that $S_{-K}$ is the image of $S_K$ under $v \mapsto -v$. Since $K = -K$, the measures $S_K$ and $\nu$ are even, and so is $\Sigma$. The mass of $S_K$ is positive by part 3 of @thm:mixv-area-measure and rule 6 of @thm:mixv-rules, since $K$ contains a disc, so $\Sigma \ne \varnothing$. Suppose that $\Sigma \ne S^1$, and let $I = (\alpha, \beta)$ be an arc of the complement with $\alpha, \beta \in \Sigma$. If $\beta - \alpha > \pi$, then $\alpha + \pi \in I \cap \Sigma$, so $\beta - \alpha \le \pi$. On the arcs $I \pm \frac\pi2$ the measure $S_K$ is $0$, so $\nu = q \, d\gamma$ there with $q = c \, h^{-3} > 0$. By part 2 of @lem:plbd-plane-segments, $g'' + g = 2Q > 0$ on $I$, and $g''$ is bounded there. So $g'$ has limits at $\alpha$ and $\beta$, and two integrations by parts with $g(\alpha) = g(\beta) = 0$ give
$$ 0 < \int_\alpha^\beta (g'' + g)(\theta) \sin(\theta - \alpha) \, d\theta = g'(\beta^-) \sin(\beta - \alpha) . $$
For $\beta - \alpha = \pi$ the right side is $0$. For $\beta - \alpha < \pi$ it gives $g'(\beta^-) > 0$, but $g \ge 0$ on $I$ and $g(\beta) = 0$ give $g'(\beta^-) \le 0$ by the mean value theorem. Both cases are false, so $\Sigma = S^1$ and $g = 0$.

Step 3. Let $k \ge 0$ be an integer. By @thm:fub-tonelli and the substitution $\theta = \gamma + t$,
$$ 0 = \int_0^{2\pi} g(\theta) \cos(k\theta) \, d\theta = c_k \int \cos(k\gamma) \, d\nu(\gamma) , \qquad c_k = \int_0^{2\pi} |\cos t| \cos(kt) \, dt , $$
since $\int_0^{2\pi} |\cos t| \sin(kt) \, dt = 0$. The same holds with $\sin(k\theta)$ and $\sin(k\gamma)$. For $k = 2m$,
$$ c_{2m} = 4 \int_0^{\pi/2} \cos t \cos(2mt) \, dt = 2 \Big( \frac{(-1)^m}{2m + 1} - \frac{(-1)^m}{2m - 1} \Big) = \frac{4 (-1)^{m+1}}{4m^2 - 1} \ne 0 , $$
and our program gives $c_2 = 1.333333 = 4/3$. For odd $k$ the integrals vanish since $\nu$ is even and $\cos(k(\gamma + \pi)) = -\cos(k\gamma)$. So $\int p \, d\nu = 0$ for each trigonometric polynomial $p$. These polynomials form a dense subalgebra of $C(S^1)$ by @thm:sw-stone-weierstrass, so $\int \psi \, d\nu_1 = \int \psi \, d\nu_2$ for $\nu_1 = c \, h^{-3} \, d\gamma$, $\nu_2 = S_K$ and each continuous $\psi$. For a closed set $C$, the functions $\max(0, 1 - j \operatorname{dist}(\cdot, C))$ decrease to the indicator of $C$, so $\nu_1(C) = \nu_2(C)$ by @thm:mct-dominated. The closed sets form a $\pi$-system that generates the Borel sets, and @thm:salg-uniqueness gives $S_K = c \, h^{-3} \, d\gamma$.

Step 4. By part 1 of @lem:plbd-plane-segments, $h(\theta) = \frac14 \int |\cos(\theta - \frac\pi2 - \gamma)| \, dS_K(\gamma)$. Part 2 with $\nu = S_K = q \, d\gamma$ on all of $S^1$ shows that $h$ is twice continuously differentiable, with
$$ h'' + h = \tfrac14 \cdot 2 \big( q(\theta) + q(\theta - \pi) \big) = c \, h^{-3} , $$
since $q$ is even. Then $(h'^2 + h^2 + c h^{-2})' = 2h' (h'' + h - c h^{-3}) = 0$, so $h'^2 + h^2 + c h^{-2} = e$ for a constant $e$. The function $y = h^2$ satisfies $y'' = 2h'^2 + 2h h'' = 2h'^2 + 2c h^{-2} - 2h^2 = 2e - 4y$. By @thm:sin-cos-ode, applied to $x \mapsto y(x/2) - e/2$,
$$ h(\theta)^2 = a + b \cos 2(\theta - \theta_0) = (a + b) \cos^2(\theta - \theta_0) + (a - b) \sin^2(\theta - \theta_0) $$
with constants $a$, $b \ge 0$ and $\theta_0$, and $a - b = h(\theta_0 + \frac\pi2)^2 > 0$. Let $T$ be the symmetric map with the eigenvectors $u_{\theta_0}$, $u_{\theta_0 + \pi/2}$ and the eigenvalues $\sqrt{a + b}$, $\sqrt{a - b}$. By part 3 of @prop:cbod-support-rules, $h_{TB}(x) = |Tx|$, and $|T u_\theta|^2 = h(\theta)^2$. So $K = TB$ by part 4 of @prop:cbod-support-rules.
:::

## Higher dimensions

For $n \ge 3$ the sections of $K^\circ$ carry information. The cube shows what they exclude: the plane $x_1 + x_2 + x_3 = 1$ cuts $[-1, 1]^3$ in the triangle with the vertices $(1, 1, -1)$, $(1, -1, 1)$ and $(-1, 1, 1)$, and a triangle has no centre.

::: theorem thm:plbd-symmetric-sections (Bodies with symmetric sections) {lean="none: Mathlib has no ellipsoids"}
Let $n \ge 3$, and let $L = -L$ be a convex body in $\mathbb{R}^n$ with interior points. Suppose that each section of $L$ by a hyperplane that meets $\operatorname{int} L$ is centrally symmetric. Then $L$ is an ellipsoid with centre $0$.
:::

Here is the plan of the proof.

- Step 1: the sections of $L$ by affine subspaces of each dimension $j \ge 2$ are centrally symmetric.
- Step 2: for $n = 3$ and each direction $v$, the midpoints of the chords of $L$ parallel to $v$ lie in a plane through $0$.
- Step 3: the same holds for $n \ge 4$, by sections of dimension $3$.
- Step 4: then $L$ has a linear reflection for each direction, and its John ellipsoid makes all of them orthogonal.

::: proof
A body that is symmetric about a point $c$ has its centroid at $c$, by the substitution $x \mapsto 2c - x$. So the centre of a centrally symmetric body is its centroid, and it is unique.

Step 1. For $2 \le j \le n - 1$ let $(S_j)$ be the claim that each section of $L$ by a $j$-dimensional affine subspace that meets $\operatorname{int} L$ is centrally symmetric. $(S_{n-1})$ is the hypothesis. Let $3 \le j \le n - 1$, assume $(S_j)$, and let $G$ be a $(j - 1)$-dimensional affine subspace with a point $p \in G \cap \operatorname{int} L$. Choose a $(j + 1)$-dimensional affine subspace $F \supseteq G$, and orthonormal vectors $e$, $e'$ parallel to $F$ and orthogonal to $G$. Let $w_\theta = \cos\theta \, e + \sin\theta \, e'$ and $H_\theta = G + \mathbb{R} w_\theta$. By $(S_j)$, $L \cap H_\theta$ is symmetric about its centroid $c(\theta)$. Polar coordinates about $p$ in $H_\theta$ (@thm:cvar-polar) give the volume of $L \cap H_\theta$ and the integral of $x$ over it in terms of the radial function of $L - p$. This function is continuous by @prop:plbd-radial, and the directions in $H_\theta$ are the images of those in $H_0$ under the rotation by $\theta$ in the plane of $e$ and $e'$. So $c$ is continuous by @thm:mct-dominated. The function $\delta(\theta) = \langle c(\theta) - p, w_\theta \rangle$ satisfies $\delta(\theta + \pi) = -\delta(\theta)$, since $H_{\theta + \pi} = H_\theta$. By @thm:intermediate-value it has a zero $\theta$, and then $c(\theta) \in G$. The reflection in $c(\theta)$ keeps $L \cap H_\theta$ and $G$, so it keeps $L \cap G$. This proves $(S_{j-1})$, and so $(S_2)$ holds.

Step 2. Let $n = 3$, fix a unit vector $v$, and let $P = L | v^\perp$. For $p \in P$ the line $p + \mathbb{R} v$ meets $L$ in the points $p + tv$ with $f(p) \le t \le g(p)$. Since $L$ is convex and closed, $f$ is convex and lower semicontinuous, and $g$ is concave and upper semicontinuous. Let $\varphi = (f + g)/2$ and $\ell = g - f$. Since $L = -L$, $\varphi(-p) = -\varphi(p)$ and $\ell(-p) = \ell(p)$. In this step "interior" means the interior of $P$ in $v^\perp$.

(a) The chord property. Let $p, q \in \partial P$ with an interior point on $(p, q)$, and let $m = (p + q)/2$. The function $\ell$ is concave and not $0$, so $\ell > 0$ on the interior of $P$, and as in the text before @prop:plbd-steiner-step the open chords over interior points lie in $\operatorname{int} L$. So the plane $H$ through $p$ and $q$ parallel to $v$ meets $\operatorname{int} L$, and $L \cap H$ has a centre. By @lem:cvxh-segment the line through $p$ and $q$ meets $P$ only in $[p, q]$, so the projection of $L \cap H$ along $v$ is $[p, q]$. So the centre lies over $m$, and the reflection in it maps the chord over $m + s$ onto the chord over $m - s$. So
$$ \varphi(m + s) + \varphi(m - s) = 2 \varphi(m) , \qquad \ell(m + s) = \ell(m - s) \qquad \text{for } m \pm s \in [p, q] . $$ {#eq:plbd-chord}

(b) $\ell$ is constant on $\partial P$. Let $p, q \in \partial P$. If $(p, q)$ or $(q, -p)$ has an interior point, then @eq:plbd-chord gives $\ell(q) = \ell(p)$ or $\ell(q) = \ell(-p) = \ell(p)$. Otherwise these two segments and their images under $-I$ lie in $\partial P$. Then $P$ is the parallelogram with the vertices $\pm p$, $\pm q$, since a point of $P$ outside it would put a boundary point of the parallelogram into the interior of $P$ (@lem:cvxh-segment). For the midpoint $r$ of $[p, q]$ the segments $(r, -p)$ and $(r, -q)$ have interior points, so $\ell(p) = \ell(-p) = \ell(r) = \ell(-q) = \ell(q)$. So $\ell = \ell_0$ on $\partial P$ for a constant $\ell_0$.

(c) Continuity. The function $\ell$ is concave, so $\ell \ge \ell_0$ on $P$. Let $p_j \to p \in \partial P$. Then
$$ \limsup f(p_j) \le \limsup g(p_j) - \ell_0 \le g(p) - \ell_0 = f(p) \le \liminf f(p_j) , $$
so $f(p_j) \to f(p)$, and in the same way $g(p_j) \to g(p)$. In the interior, $f$ and $g$ are continuous by @thm:cbod-lipschitz. So $\varphi$ is continuous on $P$. On a segment in $\partial P$ we have $g = f + \ell_0$, so $f$ is convex and concave there, and $\varphi$ is affine there.

(d) The maximum principle. Let $A$ be affine and $\psi = \varphi - A$. Then $\psi$ also satisfies @eq:plbd-chord. Each interior point $x$ is the midpoint of a chord: if $x + a(d) d \in \partial P$ for unit vectors $d \in v^\perp$, then $a(d) - a(-d)$ is continuous and odd, so it has a zero by @thm:intermediate-value. If $\psi$ has its largest value at $x$, then @eq:plbd-chord on this chord gives the same value at its end points. So $\max_P \psi = \max_{\partial P} \psi$, and in the same way $\min_P \psi = \min_{\partial P} \psi$.

(e) The least affine bound. For $w \in v^\perp$ let $\mu(w) = \max_{p \in \partial P} (\varphi(p) - \langle w, p \rangle)$. If $P$ contains the disc of radius $r$ about $0$, then $\mu(w) \ge r|w| - \max |\varphi|$, so the continuous function $\mu$ has a least point $w$. Let $A(x) = \mu(w) + \langle w, x \rangle$, $\delta = A(0)$ and $\psi = \varphi - A$. Then $\psi \le 0$ on $\partial P$, so $\psi \le 0$ on $P$ by (d), and the contact set $C = \{ p \in \partial P : \psi(p) = 0 \}$ is compact and nonempty. Suppose that $0 \notin \operatorname{conv} C$. By part 1 of @thm:cvxh-separation there are $e$ and $\eta > 0$ with $\langle e, p \rangle > \eta$ on $C$. On the compact set of the $p \in \partial P$ with $\langle e, p \rangle \le \eta$, the function $A - \varphi$ has a positive least value. So for small $\varepsilon > 0$ the function $A + \varepsilon (\langle e, \cdot \rangle - \eta)$ is still at least $\varphi$ on $\partial P$, and then $\mu(w + \varepsilon e) \le \mu(w) - \varepsilon \eta < \mu(w)$. This is false, so $0 \in \operatorname{conv} C$. By @thm:cvxh-caratheodory, and since $0 \in \operatorname{int} P$ is not a point of $C$, $0$ lies in a segment or a triangle $T$ with vertices in $C$.

(f) The reflection argument. On each side $[c, c']$ of $T$ we have $\psi = 0$. If the side has interior points, then @eq:plbd-chord with $\psi(c) = \psi(c') = 0$ gives $\psi = 0$ at its midpoint, and then on the side, since $\psi \le 0$. If the side lies in $\partial P$, then $\psi$ is affine on it by (c). Since $A(-x) = 2\delta - A(x)$ and $\varphi$ is odd,
$$ \psi(-x) = -\psi(x) - 2\delta \qquad (x \in P) . $$ {#eq:plbd-reflect}
If $0$ lies on a side of $T$, then $\delta = -\psi(0) = 0$. Otherwise $0$ is an interior point of the triangle $T$, and the odd continuous function $\|x\|_T - \|-x\|_T$ on the unit circle of $v^\perp$ has a zero $x$. The point $y = x/\|x\|_T$ lies on the boundary of $T$ and of $-T$, so $\psi(y) = \psi(-y) = 0$, and @eq:plbd-reflect gives $\delta = 0$. So $A$ is linear and $\psi$ is odd. Then $\psi \le 0$ on $\partial P$ gives $\psi = 0$ on $\partial P$, and by (d), $\varphi = A$ on $P$.

Step 3. Let $n \ge 4$, fix $v$, and let $P$ and $\varphi$ be as in Step 2. Let $W \subseteq v^\perp$ be a plane through $0$ and $E = W + \mathbb{R} v$. The body $L \cap E$ is symmetric. By @lem:cvxh-segment its relative interior is $E \cap \operatorname{int} L$, so by $(S_2)$ its sections by planes through relative interior points are centrally symmetric. Its chords parallel to $v$ are the chords of $L$ over $P \cap W$. So Step 2 in the space $E$ gives a linear function $\varphi_W$ on $W$ with $\varphi = \varphi_W$ on $P \cap W$. For $x \ne 0$, two planes that contain $x$ meet in $\mathbb{R} x$, and their linear functions agree with $\varphi$ on a segment of $\mathbb{R} x$ about $0$, so they agree at $x$. So $\Phi(x) = \varphi_W(x)$ for any plane $W \ni x$ is well defined. It is homogeneous, and it is additive, since $x$ and $y$ lie in one plane. So $\varphi$ is the restriction to $P$ of the linear function $\Phi$ on $v^\perp$.

Step 4. For each unit vector $v$, Steps 2 and 3 give a linear function $\varphi_v$ on $v^\perp$ that is the midpoint function on $P$. The linear map $R_v(p + tv) = p + (2\varphi_v(p) - t) v$, for $p \in v^\perp$, reflects each chord parallel to $v$ in its midpoint, so $R_v L = L$. It fixes the hyperplane of the points $p + \varphi_v(p) v$, maps $v$ to $-v$, and has $|\det R_v| = 1$. By @thm:jhne-ellipsoid, $L$ contains exactly one ellipsoid $\mathcal{E}$ of largest volume. The maps $R_v$ and $-I$ keep $L$ and volumes, so they keep $\mathcal{E}$. So $\mathcal{E}$ has the centre $0$, and $\mathcal{E} = TB$ for an invertible linear map $T$. Let $L_1 = T^{-1} L$ and $S_v = T^{-1} R_v T$. Then $S_v$ keeps $L_1$ and $B$. A linear map $S$ with $SB = B$ satisfies $|Sx| \le |x|$, and so does $S^{-1}$, so $S_v$ is orthogonal. It fixes a hyperplane and maps $T^{-1} v$ to $-T^{-1} v$, so $T^{-1} v$ is orthogonal to that hyperplane, and $S_v$ is the reflection in $(T^{-1} v)^\perp$. Each unit vector is a multiple of some $T^{-1} v$. If $|x| = |y|$ and $x \ne y$, then the reflection in $(x - y)^\perp$ swaps $x$ and $y$. So with each point $x$, $L_1$ contains the sphere of radius $|x|$, and also its convex hull, the ball of radius $|x|$. So $L_1 = rB$ with $r = \max_{L_1} |x|$, and $L = rTB$.
:::

## The theorem

::: theorem thm:plbd-equality (The case of equality) {lean="none: Mathlib has no volume product"}
Let $K \subseteq \mathbb{R}^n$ be a convex body with interior points. Then $\mathcal{P}(K) = \kappa_n^2$ if and only if $K$ is an ellipsoid.
:::

::: proof
An ellipsoid is $TB$ for an invertible affine map $T$. By part 5 of @thm:plbd-santalo-point and part 5 of @prop:plbd-polar-rules, $\mathcal{P}(TB) = \mathcal{P}(B) = \kappa_n \operatorname{vol}(B^\circ) = \kappa_n^2$. Conversely, let $\mathcal{P}(K) = \kappa_n^2$. For $n = 1$ each $K$ is a segment, that is, an ellipsoid. Let $n \ge 2$. Since $\mathcal{P}(K - s(K)) = \mathcal{P}(K)$, we may assume $s(K) = 0$. By @prop:plbd-equality-symmetric, $K = -K$, so $\operatorname{vol}(K) \operatorname{vol}(K^\circ) = \kappa_n^2$. For $n = 2$, @prop:plbd-equality-plane shows that $K$ is an ellipse. For $n \ge 3$, @prop:plbd-equality-symmetric and @thm:plbd-symmetric-sections show that $K^\circ = rTB$ is an ellipsoid, and $K = K^{\circ\circ} = r^{-1} (T^{\mathsf T})^{-1} B$ by @thm:plbd-bipolar and @prop:plbd-polar-rules.
:::

::: check chk:plbd-equality

1. Write $h_E(u_\theta)^2$ in the form $a + b \cos 2(\theta - \theta_0)$ for the ellipse $E$ with the semi-axes $2$ along $e_1$ and $1$ along $e_2$.
2. Why does @thm:plbd-symmetric-sections need $n \ge 3$? Give a body in the plane that shows it.
3. In the proof of @prop:plbd-equality-symmetric, why is $\int_0^\infty F = \frac12 \operatorname{vol}(L)$?
:::
