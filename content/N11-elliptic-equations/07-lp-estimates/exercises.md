---
title: Exercises
---

$1 < p < \infty$ and $n \ge 2$, if nothing else is said. $T_{ij}$ is the operator with the multiplier $-\frac{\xi_i \xi_j}{|\xi|^2}$.

::: exercise exr:ecz-symbol {level=1}
Let $f \in L^2(\mathbb{R}^2)$.

1. What is the largest value of the multiplier of $T_{12}$? Deduce the best constant in $\lVert T_{12} f \rVert_2 \le C \lVert f \rVert_2$ for the plane.
2. Let $-\Delta u + u = f$. Find the multiplier of the map $f \mapsto \partial_{12} u$. Is its norm smaller?
:::

::: exercise exr:ecz-circle-mean {level=1}
Show from @eq:ecz-kernel that the integral of $\partial_{ij} \Phi$ over each sphere around $0$ is $0$, for all $i$, $j$ and all $n \ge 2$.
:::

::: exercise exr:ecz-scaling {level=1}
Let $v(x) = u(\lambda x)$ for a function $u \in C_c^\infty(\mathbb{R}^n)$ and $\lambda > 0$.

1. Show that $\lVert D^2 v \rVert_p$ and $\lVert \Delta v \rVert_p$ are $\lambda^{2 - n/p}$ times the norms for $u$.
2. Let $1 \le p, q \le \infty$. Suppose $\lVert D^2 u \rVert_p \le C \lVert \Delta u \rVert_q$ for all $u \in C_c^\infty(\mathbb{R}^n)$. Show $p = q$.
:::

::: exercise exr:ecz-indicator {level=1}
Let $f$ be the indicator function of $(0, \frac18)$ on $Q_0 = (0, 1)$. Find the stopping intervals, $g$ and $b$ at the height $t = \frac12$, and then at the height $t = \frac25$.
:::

::: exercise exr:ecz-weak-not-strong {level=2}
Let $n = 2$ and $T = T_{12}$, and let $f$ be the indicator function of the unit square $(0, 1)^2$.

1. Show $|Tf(x) - K(x)| \le C |x|^{-3}$ for $|x| \ge 4$, and conclude that $Tf$ is not in $L^1(\mathbb{R}^2)$.
2. By @chk:ecz-weak-bound $t \, |\{ |K| > t \}| = \frac1\pi$ for every $t > 0$. Deduce that $t \, |\{ |Tf| > t \}| \to \frac1\pi$ as $t \to 0$.
:::

::: exercise exr:ecz-cubes-maximal {level=2}
Let $f \in L^1(\mathbb{R}^n)$ and $t > 0$, let $Q_k$ be the stopping cubes of $f$ at the height $t$, and let $Mf$ be the maximal function (@def:ldiff-maximal). Let $3Q_k$ be the cube with the same center and three times the side.

1. Show that $Mf > ct$ on every $Q_k$, with $c = \frac{1}{\omega_n n^{n/2}}$.
2. Show that $Mf \le Ct$ outside $\bigcup_k 3 Q_k$, with a constant $C$ that depends only on $n$.
3. Deduce a weak bound for $M$ without a covering lemma.
:::

::: exercise exr:ecz-best-l2 {level=2}
Let $u \in H^2(\mathbb{R}^n)$.

1. Show @eq:ecz-l2 for $u$ with Plancherel's theorem.
2. Show $\lVert \partial_{11} u \rVert_2 \le \lVert \Delta u \rVert_2$. Show that $1$ is the best constant, and that there is equality only for $u = 0$.
:::

::: exercise exr:ecz-gradient-product {level=2}
Show that there is a constant $C$ that depends only on $n$ and $p$ with
$$ \lVert \nabla u \rVert_p^2 \le C \, \lVert u \rVert_p \, \lVert \Delta u \rVert_p \qquad \text{for all } u \in W^{2,p}(\mathbb{R}^n) . $$
For $p = 2$ find a proof with $C = 1$ in one line.
:::

::: exercise exr:ecz-reverse-power {level=2}
Let $g(x) = |x|^{-a}$ with $a > 0$, and let $q > 1$ and $aq < n$. Show that there is a constant $M$ with
$$ \frac{1}{|B|} \int_B g^q \, dx \le M \Big( \frac{1}{|B|} \int_B g \, dx \Big)^q \qquad \text{for all balls } B = B_r(y) . $$
Treat $|y| \ge 2r$ and $|y| < 2r$ separately. What happens for $aq \ge n$?
:::

::: exercise exr:ecz-helmholtz {level=3}
Let $F \colon \mathbb{R}^n \to \mathbb{R}^n$ have components in $C_c^\infty(\mathbb{R}^n)$. Let $G$ be the field with the components $G_i = -\sum_j T_{ij} F_j$.

1. Show that $G = \nabla w$ for a smooth function $w$, that $H = F - G$ satisfies $\operatorname{div} H = 0$, and that $\lVert G \rVert_p + \lVert H \rVert_p \le C \lVert F \rVert_p$.
2. Show that the decomposition is unique: if $F = \nabla w_1 + H_1$ with $\nabla w_1, H_1 \in L^p$ and $\operatorname{div} H_1 = 0$, then $\nabla w_1 = G$.
3. Extend the decomposition to all $F \in L^p(\mathbb{R}^n; \mathbb{R}^n)$. What is special for $p = 2$?
:::

::: exercise exr:ecz-neumann {level=3}
Let $u \in W^{2,p}(\mathbb{R}^n_+)$ be $0$ outside a bounded set.

1. Let $\partial_n u$ have trace $0$ on $\{ x_n = 0 \}$. Show $\lVert D^2 u \rVert_{L^p(\mathbb{R}^n_+)} \le C \lVert \Delta u \rVert_{L^p(\mathbb{R}^n_+)}$.
2. Let $A_0$ be a constant matrix as in @lem:ecz-half-space. Which condition on $\{ x_n = 0 \}$ gives the estimate for $A_0 : D^2 u$ in the same way?
:::

::: exercise exr:ecz-gradient-continuous {level=3}
Let $U$ be bounded with a boundary of class $C^\infty$, and let $u$ be the solution of @thm:ecz-solvability for $f \in L^p(U)$.

1. For $p > n$ show that $\sup_U |\nabla u| \le C \lVert f \rVert_{L^p(U)}$, and that $u$ is of class $C^1$ on $\bar U$.
2. For $p = n$ this is false. Let $u = x_1 (-\log r)^\beta$ near $0$ with $0 < \beta < 1 - \frac1n$. Show that $\Delta u$ is in $L^n$ near $0$ and that $\nabla u$ is not bounded.
:::

::: exercise exr:ecz-corner-coefficients {level=3}
Let $a > b > 0$. In the plane let $A = aI$ in the first and the third quadrant, and $A = bI$ in the second and the fourth. Let $u = r^\alpha \varphi(\theta)$, where $\varphi = \cos\big( \alpha (\theta - \frac\pi4) \big)$ for $0 \le \theta \le \frac\pi2$, $\varphi = -c \sin\big( \alpha (\theta - \frac{3\pi}{4}) \big)$ for $\frac\pi2 \le \theta \le \pi$, and $\varphi(\theta + \pi) = -\varphi(\theta)$.

1. Find $c$ and $\alpha$ such that $\varphi$ and the product of $A$ and $\varphi'$ are continuous.
2. Show that $u$ is a weak solution of $\operatorname{div}(A \nabla u) = 0$ in $B_1$. Do not forget the point $0$.
3. For which $p$ is $\nabla u \in L^p(B_1)$? Compute the limit for $a = 4$, $b = 1$, and compare it with @eq:ecz-meyers-limit.
4. Show that $u \notin W^{2,p}(B_1)$ for every $p > 1$.
:::

::: exercise exr:ecz-meyers-limit {level=3}
1. Show that in every dimension $n \ge 2$ the exponent $p_0$ of @thm:ecz-meyers goes to $2$ when $\frac{a_1}{a_0} \to \infty$.
2. Meyers' own proof goes as follows. Let $P$ be the map $F \mapsto G$ of @exr:ecz-helmholtz, and let $C_p$ be its norm on $L^p(\mathbb{R}^n; \mathbb{R}^n)$. We use without proof that $C_p \to 1$ as $p \to 2$. Let $A$ be symmetric with eigenvalues between $a_0$ and $a_1$, and let $F \in L^2 \cap L^p$. Write $A = a_1 (I - E)$, and show that $G = P(EG) + \frac{1}{a_1} P F$ has a solution in $L^2 \cap L^p$ if $C_p \big( 1 - \frac{a_0}{a_1} \big) < 1$. Which equation does $G$ solve?
:::

::: exercise exr:ecz-principal-value {level=4 source=calderonzygmund1952}
Calderón and Zygmund started from a kernel, not from an equation. Let $K$ be of class $C^1$ on $\mathbb{R}^n \setminus \{0\}$, homogeneous of the degree $-n$, with the integral $0$ over the unit sphere. For $0 < \varepsilon < R$ let $K_{\varepsilon,R} = K$ for $\varepsilon < |x| < R$ and $0$ elsewhere.

1. Show that the Fourier transforms of the functions $K_{\varepsilon,R}$ are bounded by one constant. Split at $|x| = \frac{1}{|\xi|}$. Inside use the mean $0$. Outside compare $x$ with $x - z$ for $z = \frac{\xi}{2|\xi|^2}$.
2. Show that $K_{\varepsilon,R} * f$ converges uniformly for $f \in C_c^\infty(\mathbb{R}^n)$ as $\varepsilon \to 0$ and $R \to \infty$, and deduce that it converges in $L^2$ for each $f \in L^2(\mathbb{R}^n)$.
3. Conclude that the limit operator is bounded on $L^p(\mathbb{R}^n)$ for $1 < p < \infty$.
:::

::: exercise exr:ecz-quasiconformal {level=4 source=gehring1973}
Gehring needed his lemma for maps that distort angles only by a bounded amount. Let $f = (u, v) \colon B_1 \to \mathbb{R}^2$ have components in $H^1(B_1)$, let $J = \det Df$, and let $|Df|^2 \le \kappa J$ almost everywhere, where $|Df|$ is the largest singular value and $\kappa \ge 1$.

1. Let $A = J \, (Df^T Df)^{-1}$ where $J > 0$, and $A = I$ elsewhere. Show that $A$ is symmetric with eigenvalues between $\frac1\kappa$ and $\kappa$.
2. Show $A \nabla u = (\partial_2 v, -\partial_1 v)$, and that $u$ and $v$ are weak solutions of $\operatorname{div}(A \nabla w) = 0$.
3. Conclude that $|Df| \in L^p(B_{1/2})$ for a $p > 2$ that depends only on $\kappa$, and $\int_E J \, dx \le C |E|^{1 - 2/p}$ for measurable $E \subseteq B_{1/2}$, where $C$ does not depend on $E$.
4. Let $f(x) = |x|^{\alpha - 1} x$ with $0 < \alpha < 1$. Find the least $\kappa$ and all $p$ with $|Df| \in L^p(B_1)$, in terms of $\kappa$.
:::

::: exercise exr:ecz-power-bound {level=3 compute=true}
Lower bounds for the norm of $T_{12}$ on $L^p(\mathbb{R}^2)$.

1. Prove @eq:ecz-power-bound.
2. Use $u = r^{2 - \beta}$ in the same way, and show $\lVert T_{12} \rVert_p \ge \frac{1}{2(p-1)} \, \mu_p$, where $\mu_p$ is the $p$-th root of the mean of $|\sin 2\theta|^p$ over the circle.
3. Compute both bounds for $p = 1.1$, $2$, $4$, $16$ (`PowerRatio` gives the first one), and compare them with the exact norm. Which family is better for small $p$, and why?
:::

::: exercise exr:ecz-lean-cubes {level=2 lean=true}
A step function on a dyadic partition is a binary tree with a rational number at each leaf. Define in Lean the mean of a tree and the list of the means over the stopping intervals at the height $t$. Prove that each mean $m$ in the list satisfies $t < m \le 2t$, if all values are nonnegative and the mean of the tree is at most $t$.
:::

## Talk about it

- The stopping rule looks at larger scales first and stops as soon as something large appears. Where do people search in this way, and what do they miss?
- The proof cuts a function into a good and a bad part, and each part is treated by a different method. Which other proofs in this book work in this way?
- Meyers' theorem gives a small gain without saying how small. When is it useful to know only that some gain exists?
- Project: take a photograph as a function on a grid and draw its stopping squares at three heights. What do they find? How would you use them to store the picture?
