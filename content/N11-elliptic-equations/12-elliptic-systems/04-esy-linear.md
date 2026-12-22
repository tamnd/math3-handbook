---
title: Linear systems with good coefficients
---

## What the energy gives

The regularity theory of Chapters 4 and 6 starts with Caccioppoli's inequality. Its proof tests with $\zeta^2 (u - m)$, and this is possible for a vector $m \in \mathbb{R}^N$ as well. Under the Legendre-Hadamard condition there is one difference: we cannot use the lower bound at each point. We must use it for the integral, and so for a function that is $0$ on the boundary.

::: lemma lem:esy-caccioppoli (Caccioppoli's inequality for systems)
Let $0 < \rho < R \le 1$ and $B_\rho$, $B_R$ be balls with the same center. Let $A$ be bounded by $a_1$ on $B_R$, and let one of the following hold with $a_0$:

- (a) $A$ is measurable and satisfies the Legendre condition;
- (b) $A$ is constant and satisfies the Legendre-Hadamard condition;
- (c) $A$ is continuous on $\bar B_R$ and satisfies the Legendre-Hadamard condition.

Let $u \in H^1(B_R; \mathbb{R}^N)$ be a weak solution of $-\operatorname{div}(A \nabla u) = f - \operatorname{div} F$ in $B_R$ with $f$ and $F$ in $L^2$. Then for each $m \in \mathbb{R}^N$
$$ \int_{B_\rho} |\nabla u|^2 \, dx \le \frac{C}{(R - \rho)^2} \int_{B_R} |u - m|^2 \, dx + C (R - \rho)^2 \int_{B_R} |f|^2 \, dx + C \int_{B_R} |F|^2 \, dx . $$ {#eq:esy-caccioppoli}
In the cases (a) and (b) $C$ depends only on $n$, $N$, $a_0$ and $a_1$, and $R \le 1$ is not needed. In the case (c) it depends also on the modulus of continuity of $A$.
:::

::: proof
Let $\zeta \in C_c^\infty(B_R)$ with $\zeta = 1$ on $B_\rho$, $0 \le \zeta \le 1$ and $|\nabla \zeta| \le \frac{2}{R - \rho}$. Write $w = u - m$, $Q = w \otimes \nabla \zeta$ and $G = \nabla (\zeta w) = \zeta \nabla u + Q$. The test function $\varphi = \zeta^2 w \in H_0^1(B_R; \mathbb{R}^N)$ has the gradient $\zeta^2 \nabla u + 2\zeta Q = \zeta (G + Q)$. So $A \nabla u : \nabla \varphi = A (G - Q) : (G + Q)$, and @eq:esy-weak says
$$ \int A G : G \, dx = \int \big( \zeta^2 f \cdot w + \zeta F : (G + Q) \big) \, dx + \int \big( A Q : G - A G : Q + A Q : Q \big) \, dx . $$ {#eq:esy-caccioppoli-identity}
The function $\zeta w$ is in $H_0^1(B_R; \mathbb{R}^N)$. By @eq:esy-legendre, by @eq:esy-garding-constant or by @eq:esy-garding the left side is at least $\frac{a_0}{2} \int |G|^2 \, dx - C' \int |\zeta w|^2 \, dx$, where $C' = 0$ in the cases (a) and (b). On the right side we use $2st \le \varepsilon s^2 + \frac1\varepsilon t^2$ for the products with $G$, and we move $\frac{a_0}{4} \int |G|^2 \, dx$ to the left. The rest is at most
$$ C \int |Q|^2 \, dx + C \int_{B_R} |F|^2 \, dx + (R - \rho)^2 \int_{B_R} |f|^2 \, dx + \frac{1}{(R - \rho)^2} \int_{B_R} |w|^2 \, dx . $$
Finally $|Q|^2 \le \frac{4}{(R - \rho)^2} |w|^2$, in the case (c) $C' \le C' (R - \rho)^{-2}$, and $G = \nabla u$ on $B_\rho$.
:::

For a constant map this is already the main step to smoothness.

::: lemma lem:esy-decay (Constant coefficients)
Let $A_0$ be constant, bounded by $a_1$, and let it satisfy the Legendre-Hadamard condition with $a_0$. The constants $C$ depend only on $n$, $N$, $a_0$ and $a_1$, and all balls have the same center.

1. Let $v \in H^1(B_R; \mathbb{R}^N)$ be a weak solution of $-\operatorname{div}(A_0 \nabla v) = 0$ in $B_R$. Then $v$ is smooth in $B_R$, and for $0 < r \le R$
$$ \int_{B_r} |\nabla v|^2 \, dx \le C \Big( \frac rR \Big)^n \int_{B_R} |\nabla v|^2 \, dx , \qquad J(\nabla v, B_r) \le C \Big( \frac rR \Big)^{n+2} J(\nabla v, B_R) . $$ {#eq:esy-decay}
2. Let $w \in H^1(B_R; \mathbb{R}^N)$ be a weak solution of $-\operatorname{div}(A_0 \nabla w) = g - \operatorname{div} F$ in $B_R$ with $g$ and $F$ in $L^2$. Then for $0 < r \le R$
$$ J(\nabla w, B_r) \le C \Big( \frac rR \Big)^{n+2} J(\nabla w, B_R) + C \, J(F, B_R) + C R^2 \int_{B_R} |g|^2 \, dx , $$ {#eq:esy-comparison}
$$ \int_{B_r} |\nabla w|^2 \, dx \le C \Big( \frac rR \Big)^n \int_{B_R} |\nabla w|^2 \, dx + C \, J(F, B_R) + C R^2 \int_{B_R} |g|^2 \, dx . $$ {#eq:esy-comparison-size}
:::

::: proof
*Part 1.* The inequalities do not change under $x \mapsto Rx$, so let $R = 1$. For $r \ge \frac12$ they are trivial with $C = 2^{n+2}$. Let $\eta_\delta$ be a mollifier. For small $\delta$ the function $v_\delta = \eta_\delta * v$ is a smooth solution on $B_{7/8}$, because $A_0$ is constant, and all derivatives of $v_\delta$ are solutions too. We use @lem:esy-caccioppoli (b) with $f = 0$, $F = 0$ and $m = 0$ for $v_\delta$ and its derivatives, on finitely many balls between $B_{1/2}$ and $B_{3/4}$. For every $k$ this gives $\lVert v_\delta \rVert_{H^k(B_{1/2})} \le C_k \lVert v_\delta \rVert_{L^2(B_{3/4})}$. With $k > \frac n2 + 1$ and @thm:esm-embedding
$$ \sup_{B_{1/2}} \big( |v_\delta| + |\nabla v_\delta| \big) \le C \lVert v_\delta \rVert_{L^2(B_{3/4})} . $$ {#eq:esy-smooth-bound}
The same holds for $v_\delta - v_{\delta'}$. So as $\delta \to 0$, the functions $v_\delta$ converge in $H^k(B_{1/2})$, and $v$ is smooth there. The same proof works around each point of $B_1$, so $v$ is smooth in $B_1$.

Now $\partial_k v - m$ is a solution for each vector $m$. By @eq:esy-smooth-bound for this function $\sup_{B_{1/2}} |\partial_k v| \le C \lVert \partial_k v \rVert_{L^2(B_1)}$, and, with $m$ the mean of $\partial_k v$ over $B_1$, $\sup_{B_{1/2}} |\nabla \partial_k v|^2 \le C J(\partial_k v, B_1)$. For $r \le \frac12$ we have $\int_{B_r} |\nabla v|^2 \, dx \le \omega_n r^n \sup_{B_{1/2}} |\nabla v|^2$ and $J(\nabla v, B_r) \le \omega_n r^n \cdot r^2 \sup_{B_{1/2}} |D^2 v|^2$.

*Part 2.* Let $F_B$ be the mean of $F$ over $B_R$. We can replace $F$ by $F - F_B$, because $\int F_B : \nabla \varphi \, dx = 0$ for $\varphi \in H_0^1(B_R; \mathbb{R}^N)$. By @cor:esy-existence with $d = 2R$ there is $h \in H_0^1(B_R; \mathbb{R}^N)$ with $-\operatorname{div}(A_0 \nabla h) = g - \operatorname{div} F$ and
$$ \int_{B_R} |\nabla h|^2 \, dx \le C \, J(F, B_R) + C R^2 \int_{B_R} |g|^2 \, dx . $$
Part 1 applies to $v = w - h$. Then use $J(\nabla w, B_r) \le 2 J(\nabla v, B_r) + 2 \int_{B_R} |\nabla h|^2 \, dx$ and the same with $v$ and $w$ exchanged for the radius $R$, by the rules @eq:esc-oscillation-rules. The second inequality follows in the same way.
:::

These are the statements of @lem:esc-decay and @lem:esc-comparison, now for the gradients of vector functions. In Chapter 6 the first one came from the theory of one equation. Here it came from the energy.

## Two theorems at once

::: theorem thm:esy-linear (Regularity for linear systems)
Let $A$ satisfy the Legendre-Hadamard condition with $a_0$ in $B_1$, and let $u \in H^1(B_1; \mathbb{R}^N)$ be a weak solution of $-\operatorname{div}(A \nabla u) = f - \operatorname{div} F$ in $B_1$.

1. Let the coefficients be bounded by $\Lambda$ and Lipschitz continuous with the constant $\Lambda$ on $\bar B_1$, let $f \in L^2(B_1; \mathbb{R}^N)$ and $F = 0$. Then $u \in H^2(B_{1/2}; \mathbb{R}^N)$, and
$$ \lVert u \rVert_{H^2(B_{1/2})} \le C \big( \lVert u \rVert_{L^2(B_1)} + \lVert f \rVert_{L^2(B_1)} \big) . $$ {#eq:esy-linear-energy}
2. Let $0 < \gamma < 1$, let the coefficients be in $C^{0,\gamma}(\bar B_1)$ with norms at most $\Lambda$, let $f \in L^\infty(B_1; \mathbb{R}^N)$ and $F \in C^{0,\gamma}(\bar B_1; \mathbb{R}^{N \times n})$. Then $u \in C^{1,\gamma}(\bar B_{1/2}; \mathbb{R}^N)$, and
$$ \lVert u \rVert_{C^{1,\gamma}(\bar B_{1/2})} \le C \big( \lVert u \rVert_{L^2(B_1)} + \sup |f| + \lVert F \rVert_{C^{0,\gamma}(\bar B_1)} \big) . $$ {#eq:esy-linear-schauder}

The constants $C$ depend only on $n$, $N$, $a_0$, $\Lambda$ and, in part 2, on $\gamma$.
:::

*Plan.* Part 1 uses difference quotients as in Chapter 4. A difference quotient of $u$ solves a system of the same kind, and @lem:esy-caccioppoli bounds its gradient. Part 2 freezes the coefficients as in the proof of @thm:esc-divergence. The three steps of that proof use only the comparison inequalities, the iteration lemma and Campanato's theorem.

::: proof
*Part 1.* Fix a direction $k$ and $0 < |h| < \frac{1}{16}$, and let $W = D_k^h u$ on $B_{3/4}$. For $\varphi \in H_0^1(B_{3/4}; \mathbb{R}^N)$, extended by $0$, test the system with $D_k^{-h} \varphi$. A sum by parts moves the quotient to the other factor, with the sign $-1$. Moreover $D_k^h (A \nabla u) = A^h \nabla W + (D_k^h A) \nabla u$ with $A^h(x) = A(x + h e_k)$, and $D_k^{-h} \varphi(x) = \int_0^1 \partial_k \varphi(x - t h e_k) \, dt$. So
$$ \int A^h \nabla W : \nabla \varphi \, dx = - \int \Big( (D_k^h A) \nabla u + f_h \otimes e_k \Big) : \nabla \varphi \, dx , \qquad f_h(x) = \int_0^1 f(x + t h e_k) \, dt . $$ {#eq:esy-quotient}
The bracket has a norm of at most $C ( \lVert \nabla u \rVert_{L^2(B_{7/8})} + \lVert f \rVert )$ in $L^2(B_{3/4})$, because $|D_k^h A| \le C\Lambda$. The map $A^h$ satisfies the Legendre-Hadamard condition with $a_0$, and it has the modulus of continuity $C \Lambda t$. By @lem:esy-caccioppoli (c) for $W$, and by part 1 of @prop:edq-quotients,
$$ \lVert \nabla D_k^h u \rVert_{L^2(B_{1/2})} \le C \big( \lVert D_k^h u \rVert_{L^2(B_{3/4})} + \lVert \nabla u \rVert_{L^2(B_{7/8})} + \lVert f \rVert \big) \le C \big( \lVert \nabla u \rVert_{L^2(B_{7/8})} + \lVert f \rVert \big) . $$
The same lemma for $u$ bounds the right side by $C ( \lVert u \rVert + \lVert f \rVert )$. This holds for all small $h$. By part 2 of @prop:edq-quotients the derivatives $\partial_k \partial_i u$ exist in $L^2(B_{1/2})$ with this bound.

*Part 2, preparation.* Let $K$ be the bracket on the right side of @eq:esy-linear-schauder. By @lem:esy-caccioppoli (c) $\int_{B_{7/8}} |\nabla u|^2 \, dx \le CK^2$. Let $x_0 \in B_{3/4}$ and $0 < r \le R \le R_0 \le \frac18$. All balls have the center $x_0$. With $A_0 = A(x_0)$ we have
$$ -\operatorname{div}(A_0 \nabla u) = f - \operatorname{div} F_1 , \qquad F_1 = F + (A_0 - A) \nabla u , $$
$$ J(F_1, B_R) + R^2 \int_{B_R} |f|^2 \, dx \le C K^2 R^{n + 2\gamma} + C R^{2\gamma} \int_{B_R} |\nabla u|^2 \, dx . $$ {#eq:esy-frozen-error}
*Step 1.* Let $\varphi(r) = \int_{B_r} |\nabla u|^2 \, dx$. By @eq:esy-comparison-size and @eq:esy-frozen-error
$$ \varphi(r) \le C \Big( \Big( \frac rR \Big)^n + R_0^{2\gamma} \Big) \varphi(R) + C K^2 R^{n + 2\gamma} . $$
Let $\delta = \frac\gamma4$. For $R_0$ small enough @lem:esc-iteration applies with $a = n$ and $b = n - 2\delta$, and it gives $\varphi(r) \le C K^2 r^{n - 2\delta}$ for $r \le R_0$. We fix this $R_0$.

*Step 2.* Let $\psi(r) = J(\nabla u, B_r)$. By @eq:esy-comparison, @eq:esy-frozen-error and Step 1 we have $\psi(r) \le C (\frac rR)^{n+2} \psi(R) + C K^2 R^{n + 2\gamma - 2\delta}$. By @lem:esc-iteration with $a = n + 2$ and $b = n + 2\gamma - 2\delta$ we get $\psi(r) \le C K^2 r^{n + 2(\gamma - \delta)}$, for all $x_0 \in B_{3/4}$. By @thm:esc-campanato for each entry of $\nabla u$ it follows that $\sup_{B_{3/4}} |\nabla u| \le CK$.

*Step 3.* Let $x_0 \in B_{1/2}$. Now $\varphi(R) \le C K^2 R^n$ for $R \le R_0$, and the right side of @eq:esy-frozen-error is at most $C K^2 R^{n + 2\gamma}$. Repeat Step 2 with $\delta = 0$: $\psi(r) \le C K^2 r^{n + 2\gamma}$. By @thm:esc-campanato $|\nabla u(x) - \nabla u(y)| \le C K |x - y|^\gamma$ for $x, y \in B_{1/2}$ with $|x - y| \le \frac12 R_0$. For larger distances the bound of $|\nabla u|$ is enough. The bound of $|u|$ follows from the bounds of $\nabla u$ and of $\lVert u \rVert_{L^2(B_1)}$.
:::

Other estimates of Chapters 4, 6 and 7 go over in the same way. For smooth $A$, $f$ and $F$ the solution is smooth, since part 1 can be used for the derivatives. The estimates in $L^p$ hold for continuous coefficients, because they come from an integral operator with a matrix as its kernel. We do not need them.

::: example ex:esy-biharmonic (A body without load inside)
Let $u$ satisfy @eq:esy-elasticity in $B_1$ with constant $\lambda$, $\mu$ and $f = 0$, where $\mu > 0$ and $\lambda + 2\mu > 0$. By part 1 of @lem:esy-decay $u$ is smooth. Take the divergence: $(\lambda + 2\mu) \, \Delta \operatorname{div} u = 0$. So $\operatorname{div} u$ is harmonic, and then $\mu \, \Delta u = -(\lambda + \mu) \nabla \operatorname{div} u$ is harmonic too. Every component satisfies $\Delta^2 u^\alpha = 0$. The components themselves need not be harmonic. For $\lambda + \mu \ne 0$ an example is $u(x) = x_1^2 \, e_1 - \beta \, x_1 (0, x_2, \dots, x_n)$ with $\beta = \frac{2 (\lambda + 2\mu)}{(n - 1)(\lambda + \mu)}$. Here $\Delta u = 2 e_1$, and $\operatorname{div} u = -\frac{2\mu}{\lambda + \mu} x_1$.
:::

::: check chk:esy-linear
1. Where does the proof of @lem:esy-caccioppoli use that $\zeta w$ has zero boundary values, in the cases (a) and (b)?
2. Which result of Chapter 6 is not available for systems, because its proof uses the maximum principle?
3. Why can we subtract a constant matrix from $F$ in part 2 of @lem:esy-decay?
4. Which exponent does Step 1 lose, and why does it not matter in the end?
:::
