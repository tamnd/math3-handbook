---
title: The Browder-Minty theorem
---

Find $u$ on $[0, 1]$ with $-u'' + u^3 = h$ and $u(0) = u(1) = 0$. Without the term $u^3$ this is linear, and the Lax-Milgram theorem (@thm:hilb-lax-milgram) solves it. The cubic term is not linear, but $t \mapsto t^3$ is increasing. This section shows that monotonicity and growth at infinity are enough to solve such equations.

## Brouwer's theorem in a ball

::: lemma lem:mxmn-brouwer (Zeros of a vector field) {lean="none: the proof uses the Brouwer fixed point theorem, and this chapter gives no Lean proof"}
Let $E$ be a finite-dimensional real inner product space with norm $\lvert \cdot \rvert$. Let $P \colon E \to E$ be continuous, and let $\rho > 0$ with $\langle P(u), u \rangle \ge 0$ whenever $\lvert u \rvert = \rho$. Then $P(u) = 0$ for some $u$ with $\lvert u \rvert \le \rho$.
:::

::: proof
Suppose that $P$ has no zero in the closed ball $B$ of radius $\rho$. Then $g(u) = - \rho P(u) / \lvert P(u) \rvert$ is a continuous map from $B$ to $B$. The ball is nonempty, compact and convex, so the Brouwer fixed point theorem in the form @lem:fred-brouwer-convex gives $u \in B$ with $g(u) = u$. Then $\lvert u \rvert = \rho$, and
$$ \langle P(u), u \rangle = - \rho \frac{\langle P(u), P(u) \rangle}{\lvert P(u) \rvert} = - \rho \lvert P(u) \rvert < 0 , $$
which contradicts the hypothesis.
:::

## The theorem

Let $V$ be a real [[reflexive-banach-space|reflexive Banach space]]. We do not assume that $V$ is separable. A map $A \colon V \to V^*$ is *coercive* when $\langle u, A u \rangle / \lVert u \rVert \to \infty$ as $\lVert u \rVert \to \infty$. Hemicontinuity is defined in @sec:mxmn-sums.

::: theorem thm:mxmn-browder-minty (Browder-Minty theorem) {lean="none: Mathlib has no monotone operators from a Banach space to its dual"}
Let $V$ be a real reflexive Banach space, and let $A \colon V \to V^*$ be monotone, hemicontinuous and coercive, with $\operatorname{dom} A = V$. Then for each $h \in V^*$ the equation $A u = h$ has a solution. If $A$ is strictly monotone, that is $\langle u - v, A u - A v \rangle > 0$ for $u \ne v$, then the solution is unique.
:::

The plan of the proof. On each finite-dimensional subspace $F$, @lem:mxmn-brouwer gives $u_F$ that solves the equation tested against $F$. Coercivity keeps all $u_F$ in one ball. Weak compactness and the finite intersection property give a common weak cluster point $u$ of the points $u_F$, with no need for a sequence. Monotonicity passes to the limit, and @prop:mxmn-hemicontinuous gives $A u = h$.

::: proof
*A bound.* By coercivity there is $R > 0$ with $\langle u, A u \rangle > \lVert h \rVert \lVert u \rVert$ for $\lVert u \rVert \ge R$. Then $\langle u, A u - h \rangle > 0$ for $\lVert u \rVert \ge R$.

*Finite dimension.* Let $F$ be a finite-dimensional subspace with basis $e_1, \dots, e_m$. Give $F$ the inner product in which this basis is orthonormal, with norm $\lvert \cdot \rvert$. Define $P_F \colon F \to F$ by
$$ P_F(u) = \sum_{i = 1}^m \langle e_i, A u - h \rangle e_i . $$
By @prop:mxmn-hemicontinuous, each coordinate is continuous, so $P_F$ is continuous. For $u = \sum_i c_i e_i$ we get $\langle P_F(u), u \rangle_F = \sum_i c_i \langle e_i, A u - h \rangle = \langle u, A u - h \rangle$. All norms on $F$ are equivalent, so there is $c > 0$ with $\lVert u \rVert \ge c \lvert u \rvert$ on $F$. For $\lvert u \rvert = R/c$ we have $\lVert u \rVert \ge R$ and so $\langle P_F(u), u \rangle_F > 0$. @lem:mxmn-brouwer gives $u_F \in F$ with $P_F(u_F) = 0$, that is
$$ \langle v, A u_F \rangle = \langle v, h \rangle \qquad \text{for all } v \in F . $$ {#eq:mxmn-galerkin}
With $v = u_F$ this gives $\langle u_F, A u_F - h \rangle = 0$, so $\lVert u_F \rVert < R$.

*A common point.* Choose one $u_G$ for each finite-dimensional subspace $G$. For each $F$ let $W_F$ be the weak closure of $\{ u_G : G \supseteq F \}$. The closed ball $B_R$ of radius $R$ is convex and closed, so it is weakly closed by @thm:wtop-mazur, and $W_F \subseteq B_R$. For subspaces $F_1, \dots, F_k$, the set $W_{F_1} \cap \dots \cap W_{F_k}$ contains $u_{F_1 + \dots + F_k}$. So the weakly closed sets $W_F$ have the finite intersection property inside $B_R$. The ball $B_R$ is weakly compact by @thm:wtop-reflexive-ball, so some $u$ lies in every $W_F$.

*The limit.* Fix $v \in V$, and let $F$ be the span of $v$. For $G \supseteq F$, monotonicity gives $\langle u_G - v, A u_G - A v \rangle \ge 0$. As $u_G - v \in G$, @eq:mxmn-galerkin gives $\langle u_G - v, A u_G \rangle = \langle u_G - v, h \rangle$. So
$$ \langle u_G - v, h - A v \rangle \ge 0 \qquad \text{for all } G \supseteq F . $$
The set $\{ w : \langle w - v, h - A v \rangle \ge 0 \}$ is a weakly closed half-space, because $h - A v \in V^*$. It contains every $u_G$ with $G \supseteq F$, so it contains $W_F$ and $u$. This holds for every $v$, and @prop:mxmn-hemicontinuous gives $A u = h$.

*Uniqueness.* If $A u = A v = h$, then $\langle u - v, A u - A v \rangle = 0$, so strict monotonicity gives $u = v$.
:::

Coercivity cannot be dropped. On $\mathbb{R}$ the map $\arctan$ is monotone and continuous, and its range is $(-\pi/2, \pi/2)$. So $\arctan u = 2$ has no solution. Here $u \arctan u / \lvert u \rvert \to \pi/2$, which is finite.

## Two boundary value problems

::: example ex:mxmn-cubic (A cubic term)
Let $V = H_0^1(0, 1)$ with $\langle f, g \rangle = \int_0^1 f' g'$, a real Hilbert space by @prop:hilb-h01. By the same proposition, $\lvert u(x) \rvert \le \sqrt{x(1 - x)} \lVert u \rVert \le \frac12 \lVert u \rVert$ for every $x$, and $\int_0^1 v^2 \le \lVert v \rVert^2 / 6$. Define
$$ \langle v, A u \rangle = \int_0^1 u' v' + \int_0^1 u^3 v , \qquad \langle v, \ell \rangle = \int_0^1 h v , $$
for $h \in L^2(0, 1)$. The cubic term maps into the dual: $\bigl\lvert \int_0^1 u^3 v \bigr\rvert \le \sup \lvert u \rvert^3 \sup \lvert v \rvert \le \lVert u \rVert^3 \lVert v \rVert / 16$. Also $\lvert \langle v, \ell \rangle \rvert \le \lVert h \rVert_2 \lVert v \rVert / \sqrt 6$ by the Cauchy-Schwarz inequality. So $A u$ and $\ell$ lie in $V^*$.

Since $t \mapsto t^3$ is increasing, $(u^3 - w^3)(u - w) \ge 0$ pointwise, and $\langle u - w, A u - A w \rangle \ge \lVert u - w \rVert^2$. So $A$ is strictly monotone, and $\langle u, A u \rangle \ge \lVert u \rVert^2$ makes it coercive. For fixed $u, w, z$ the map $t \mapsto \langle z, A(u + t w) \rangle$ is a polynomial in $t$, so $A$ is hemicontinuous. @thm:mxmn-browder-minty gives exactly one $u \in V$ with $A u = \ell$. This is the weak form of $-u'' + u^3 = h$ with $u(0) = u(1) = 0$.

On each $F$ the equation @eq:mxmn-galerkin is a finite system, and a computer can solve it. Take $h = 20$ and $F$ spanned by $\sin(k \pi x)$ for $k \le N$. For $N = 1$ and $u = c \sin(\pi x)$, @eq:mxmn-galerkin with $v = \sin(\pi x)$ reads
$$ \frac{\pi^2}{2} c + \frac38 c^3 = \frac{40}{\pi} , $$
since $\int_0^1 \sin^4(\pi x) \, dx = \frac38$. Its root is $c = 1.98541$. The program `Galerkin` in `examples/C17/splitting/` solves @eq:mxmn-galerkin by Newton's method.

| $N$ | coefficients of $\sin(k \pi x)$ | $u(1/2)$ |
| --- | --- | --- |
| $1$ | $1.98541$ | $1.9854$ |
| $3$ | $2.00112$, $0$, $0.11062$ | $1.8905$ |
| $5$ | $2.00149$, $0$, $0.11123$, $0$, $0.02140$ | $1.9117$ |
| $21$ | | $1.9066$ |

A finite difference scheme gives $u(1/2) = 1.9065$. The even coefficients vanish because $h$ and the equation are symmetric about $x = \frac12$. Without the cubic term the solution is $10 x (1 - x)$, with $u(1/2) = 2.5$. The cubic term pulls the solution down.
:::

::: example ex:mxmn-p-laplacian (The p-Laplacian)
Let $p > 1$ and $q = p/(p - 1)$. Let $V_p$ be the set of $u(x) = \int_0^x g$ with $g \in L^p(0, 1)$ and $\int_0^1 g = 0$, with norm $\lVert u \rVert = \lVert u' \rVert_p$. So $u(0) = u(1) = 0$. The map $u \mapsto u'$ is an isometry onto the set of $g \in L^p$ with $\int_0^1 g = 0$. This set is a closed subspace, because $g \mapsto \int_0^1 g$ is continuous on $L^p(0, 1)$ by Hölder's inequality. So $V_p$ is a Banach space, and it is reflexive by @prop:refl-ellp and @thm:refl-subspace.

Let $\varphi(t) = \lvert t \rvert^{p - 2} t$ for $t \ne 0$ and $\varphi(0) = 0$. As $p > 1$, $\varphi$ is continuous and strictly increasing. Define $\langle v, A u \rangle = \int_0^1 \varphi(u') v'$. Since $\lvert \varphi(u') \rvert^q = \lvert u' \rvert^p$, Hölder's inequality gives $\lvert \langle v, A u \rangle \rvert \le \lVert u \rVert^{p - 1} \lVert v \rVert$, so $A u \in V_p^*$.

- *Monotone.* $(\varphi(a) - \varphi(b))(a - b) \ge 0$, with equality only for $a = b$. So $\langle u - w, A u - A w \rangle \ge 0$. If it is $0$, then $u' = w'$ almost everywhere and $u = w$. So $A$ is strictly monotone.
- *Coercive.* $\langle u, A u \rangle = \lVert u \rVert^p$, and $\lVert u \rVert^{p - 1} \to \infty$ because $p > 1$.
- *Hemicontinuous.* For $\lvert t \rvert \le T$ the integrand $\varphi(u' + t w') z'$ is bounded by $(\lvert u' \rvert + T \lvert w' \rvert)^{p - 1} \lvert z' \rvert$, which is integrable by Hölder's inequality. It depends continuously on $t$, so dominated convergence (@thm:mct-dominated) gives continuity in $t$.

For $h \in L^1(0, 1)$ the map $v \mapsto \int_0^1 h v$ lies in $V_p^*$, since $\lvert v(x) \rvert \le \int_0^1 \lvert v' \rvert \le \lVert v' \rVert_p$. So @thm:mxmn-browder-minty gives exactly one $u \in V_p$ with $\int_0^1 \varphi(u') v' = \int_0^1 h v$ for all $v \in V_p$. This is the weak form of $-(\lvert u' \rvert^{p - 2} u')' = h$. For $p = 2$ it is the linear problem $-u'' = h$.
:::

::: check chk:mxmn-browder-minty
1. Does $A(u) = u + \sin u$ on $\mathbb{R}$ satisfy the hypotheses of @thm:mxmn-browder-minty? Is the solution unique?
2. In @ex:mxmn-cubic, check that $\int_0^1 \sin^4(\pi x) \, dx = \frac38$.
3. For $p = 3$ and $h = 1$ in @ex:mxmn-p-laplacian, the solution is symmetric about $\frac12$. Find $u'$ from $\varphi(u'(x)) = \frac12 - x$.
:::
