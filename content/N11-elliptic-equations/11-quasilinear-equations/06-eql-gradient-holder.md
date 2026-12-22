---
title: The gradient is Hölder continuous
---

## The derivatives of a solution

We have a bound for $|\nabla u|$, and we need one for $[\nabla u]_\gamma$. From here on the equation has the divergence form
$$ \operatorname{div} \nabla G(\nabla u) = 0 , \qquad G \in C^\infty(\mathbb{R}^n) , \quad D^2 G(p) \ \text{positive definite for each } p . $$ {#eq:eql-divergence}
Let $u$ be a solution with $|\nabla u| \le K$. Then $v = \partial_k u$ solves
$$ \operatorname{div} \big( A(x) \nabla v \big) = 0 , \qquad A(x) = D^2 G(\nabla u(x)) . $$ {#eq:eql-derivative}
We know nothing about the continuity of $A$, because that would need the continuity of $\nabla u$ with a bound, and this is what we want to prove. But we know the ellipticity. The eigenvalues of $D^2 G(p)$ for $|p| \le K$ lie between two positive numbers $a_0$ and $a_1$. This is the situation of Chapter 9, and it is the reason why De Giorgi and Nash looked for their theorem.

::: theorem thm:eql-gradient-holder (Hölder bound for the gradient)
Let $U$ be bounded and smooth, let $G$ be as in @eq:eql-divergence, and let $K, L \ge 0$. There are $\gamma \in (0, 1)$ and $C$ that depend only on $U$, $G$, $K$ and $L$ with the following property. Let $g \in C^\infty(\bar U)$ with $\lVert g \rVert_{C^2(\bar U)} \le L$, and let $u \in C^2(\bar U)$ satisfy
$$ \operatorname{div} \nabla G(\nabla u) = 0 \ \text{ in } U , \qquad u = g \ \text{ on } \partial U , \qquad |\nabla u| \le K . $$
Then $\lVert u \rVert_{C^{1,\gamma}(\bar U)} \le C$.
:::

Inside $U$ this is the theorem of De Giorgi, Nash and Moser for @eq:eql-derivative. At the boundary we make $\partial U$ flat. Then the derivatives along the boundary have known boundary values, and an odd reflection takes us back to the interior. The derivative across the boundary has no known boundary values. For it we use the equation, and we compare energies instead of values.

::: proof
For $n = 1$ the solution is affine on each interval, so let $n \ge 2$. In the proof $C$ is a number that depends only on $U$, $G$, $K$ and $L$, and it may change from line to line. The number $\gamma$ also changes, but finitely many times.

*Inside.* Let $B_R(x_0) \subset U$ and $v = \partial_k u \in C^1(U)$. For $\varphi \in C_c^\infty(U)$ we test the equation with $\partial_k \varphi$ and integrate by parts:
$$ 0 = \int_U \nabla G(\nabla u) \cdot \nabla \partial_k \varphi \, dx = - \int_U D^2 G(\nabla u) \, \nabla v \cdot \nabla \varphi \, dx . $$
So $v$ is a weak solution of @eq:eql-derivative with $|v| \le K$. By @thm:edg-holder $|v(x) - v(y)| \le C R^{-\gamma} |x - y|^\gamma$ for $x, y \in B_{R/2}(x_0)$.

*Flattening.* Let $x_0 \in \partial U$. After a rigid motion and a change of scale the map $\Phi$ of @eq:edq-flatten is defined on $\bar B_1$ with $\Phi(0) = x_0$. It takes $B_1^+$ into $U$ and the flat part $\{ y \in B_1 : y_n = 0 \}$ into $\partial U$, and $\det D\Phi$ is constant. Let
$$ \hat g = g \circ \Phi , \qquad w = (u - g) \circ \Phi , \qquad E(y) = (D\Phi(y))^{-1} . $$
Then $w \in C^2(\bar B_1^+)$, $w = 0$ on the flat part, and $(\nabla u) \circ \Phi = E^{\mathsf T} (\nabla w + \nabla \hat g)$. In the integral $\int \nabla G(\nabla u) \cdot \nabla \varphi \, dx$ we change the variables and put $\psi = \varphi \circ \Phi$. This gives
$$ \int_{B_1^+} P(y, \nabla w) \cdot \nabla \psi \, dy = 0 , \qquad P(y, q) = E \, \nabla G \big( E^{\mathsf T} (q + \nabla \hat g(y)) \big) , $$ {#eq:eql-flat}
for $\psi \in C_c^\infty(B_1^+)$. The function $P$ is smooth. Define
$$ A(y) = D_q P(y, \nabla w(y)) = E \, D^2 G \big( (\nabla u) \circ \Phi \big) \, E^{\mathsf T} , \qquad F_k(y) = (\partial_{y_k} P)(y, \nabla w(y)) . $$
Since $|\nabla u| \le K$, the matrix $A$ is symmetric with eigenvalues between two positive numbers of the type $C$. Also $|F_k| \le C$, because $F_k$ contains only $\nabla u$ and the derivatives of $E$ and of $\hat g$ up to the order $2$.

*Derivatives along the boundary.* Let $k < n$ and $v = \partial_k w \in C^1(\bar B_1^+)$. Then $v = 0$ on the flat part. We test @eq:eql-flat with $\partial_k \psi$ and get
$$ \int_{B_1^+} (A \nabla v + F_k) \cdot \nabla \psi \, dy = 0 . $$ {#eq:eql-tangential}
This holds for $\psi \in C_c^\infty(B_1^+)$, and so for $\psi \in H_0^1(B_1^+)$. Let $S(y', y_n) = (y', -y_n)$. For $y_n < 0$ we put
$$ v^*(y) = -v(Sy) , \qquad A^*(y) = S A(Sy) S , \qquad F^*(y) = - S F_k(Sy) , $$
and for $y_n \ge 0$ we keep $v$, $A$ and $F_k$. The function $v^*$ is Lipschitz, because $v = 0$ on the flat part. For $y_n < 0$ we have $\nabla v^*(y) = -S (\nabla v)(Sy)$, so $A^* \nabla v^* + F^* = -S (A \nabla v + F_k)(Sy)$. For $\varphi \in C_c^\infty(B_1)$ the substitution $y \to Sy$ in the lower half gives
$$ \int_{B_1} (A^* \nabla v^* + F^*) \cdot \nabla \varphi \, dy = \int_{B_1^+} (A \nabla v + F_k) \cdot \nabla (\varphi - \varphi \circ S) \, dy = 0 . $$
Here $\varphi - \varphi \circ S$ is $0$ on the flat part and near the sphere. By @prop:esb-zero-boundary it is in $H_0^1(B_1^+)$, so @eq:eql-tangential applies. Hence $v^*$ is a weak solution of $-\operatorname{div}(A^* \nabla v^*) = \operatorname{div} F^*$ in $B_1$. The functions $v^*$ and $F^*$ are bounded by $C$. We use @thm:edg-holder with $q = 2n$ and get $|v^*(x) - v^*(y)| \le C |x - y|^\gamma$ in $B_{1/2}$.

*The growth of the energy.* Let $y_0 \in B_{1/4}^+$ and $0 < r \le \frac18$. We apply @lem:edg-caccioppoli in $B_{2r}(y_0) \subset B_{1/2}$ to $v^* - v^*(y_0)$ and to its negative, with the level $0$, $\eta = 1$ on $B_r(y_0)$ and $|\nabla \eta| \le \frac Cr$. On $B_{2r}(y_0)$ we have $|v^* - v^*(y_0)| \le C r^\gamma$. The first term on the right is at most $C r^{-2} \, r^{n + 2\gamma}$. In the second term $\delta = \frac12$ and $N_{2r} \le C r^{1/2} \, r^{n/q}$, so this term is at most $C r^{2n/q} \, r^{n - 2n/q} = C r^n$. Together
$$ \int_{B_r(y_0) \cap B_1^+} |\nabla \partial_k w|^2 \, dy \le C r^{n - 2 + 2\gamma} \qquad \text{for } k < n . $$ {#eq:eql-energy-growth}

*The derivative across the boundary.* Let $z = \partial_n w$. The equation $\sum_i \partial_i \big( P_i(y, \nabla w) \big) = 0$ holds at each point of $B_1^+$. It says $\sum_{i,j} A_{ij} \, \partial_{ij} w + \sum_i (\partial_{y_i} P_i)(y, \nabla w) = 0$. The number $A_{nn}$ is at least the least eigenvalue of $A$, so we can solve for $\partial_{nn} w$:
$$ |\partial_{nn} w| \le C \Big( 1 + \sum_{k < n} |\nabla \partial_k w| \Big) . $$
So each second derivative of $w$ has the bound @eq:eql-energy-growth, and $\int_{B_r(y_0) \cap B_1^+} |\nabla z|^2 \le C r^{n - 2 + 2\gamma}$. Let $z^*(y) = z(Sy)$ for $y_n < 0$ and $z^* = z$ for $y_n \ge 0$. This function is Lipschitz. For $y_0 \in B_{1/4}^+$ the reflection takes the lower part of $B_r(y_0)$ into the upper part. So the energy of $z^*$ in $B_r(y_0)$ is at most twice the energy of $z$ in the upper part. Poincaré's inequality in @cor:esm-sobolev-poincare gives
$$ J(z^*, B_r(y_0)) \le C r^2 \int_{B_r(y_0)} |\nabla z^*|^2 \, dy \le C r^{n + 2\gamma} \qquad \text{for } y_0 \in B_{1/4}^+ , \ r \le \tfrac18 . $$
Now @thm:esc-campanato, with the open set $B_{1/2}$, $V = B_{1/4}^+$ and $R_0 = \frac18$, says $|z(x) - z(y)| \le C |x - y|^\gamma$ for $x, y \in B_{1/4}^+$ with $|x - y| \le \frac1{16}$. For larger distances it follows from $|z| \le C$.

*Conclusion.* So all of $\nabla w$ is Hölder continuous in $B_{1/4}^+$ with a bound of the type $C$. The same is true for $\nabla u = \big( E^{\mathsf T} (\nabla w + \nabla \hat g) \big) \circ \Phi^{-1}$ in $\Phi(B_{1/4}^+)$. Finitely many of the sets $\Phi(B_{1/4})$ cover $\partial U$. They also cover all points whose distance to $\partial U$ is at most $3d$, for some $d > 0$. We make $d$ smaller, such that for each such point $x$ one of the sets contains $\bar U \cap B_d(x)$. Let $x, y \in U$. If $|x - y| \ge d$, then $|\nabla u(x) - \nabla u(y)| \le 2K d^{-\gamma} |x - y|^\gamma$. If $|x - y| < d$ and $x$ is within $3d$ of $\partial U$, then we use the estimate in one of the sets. In the other case $B_{2d}(x) \subset U$, and we use the estimate inside. For $\gamma$ we take the smallest of the finitely many exponents. Finally $|u| \le \max |g|$ by @cor:eql-unique.
:::

The function $g$ enters through the bounds of two derivatives, and for $tg$ with $0 \le t \le 1$ these bounds are not larger. So one $\gamma$ and one $C$ serve all problems in @eq:eql-gradient-bound at once.

::: example ex:eql-film-constants (What the constants do for a film)
For the minimal surface equation and $|\nabla u| \le K$ the numbers are $a_0 = (1 + K^2)^{-3/2}$ and $a_1 = 1$ (@ex:edg-area). For $K = 2$ the ratio $\frac{a_1}{a_0}$ is $11.2$, and for $K = 10$ it is $1015$. The exponent $\gamma$ of the theorem goes to $0$ as the ratio grows. This does no harm. Any $\gamma > 0$ starts the Schauder theory, and in the end $u$ is smooth up to the boundary.
:::

::: pitfall
One is tempted to take the derivative $\partial_k u$ at a curved boundary. But $\partial_k u$ has no known boundary values, not even for $g = 0$: there $\nabla u$ is a multiple of the normal vector, with an unknown factor. After the flattening the derivatives *along* the boundary are $0$. The price is the field $F_k$, and Chapter 9 allows it.
:::

::: check chk:eql-gradient-holder
1. Why can we not use the Schauder estimates of Chapter 6 for @eq:eql-derivative?
2. Where does the proof use $|\nabla u| \le K$?
3. Why does an odd reflection of $\partial_n w$ not work?
4. Let $u$ solve @eq:eql-divergence in all of $\mathbb{R}^n$ with $|\nabla u| \le K$. Show that $u$ is affine.
:::
