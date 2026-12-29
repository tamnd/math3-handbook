---
title: Solutions
---

## Check yourself

::: answer chk:mxmn-opening
1. With $\lambda = 1$, @eq:mxmn-rotation-resolvent gives $(I + A)^{-1} (2, 0) = \frac12 (2, -2) = (1, -1)$, with norm $\sqrt{2} < 2$.
2. The explicit step is $x \mapsto (1 - 2 \lambda) x$. It decreases $\lvert x \rvert$ for all $x \ne 0$ exactly when $\lvert 1 - 2 \lambda \rvert < 1$, that is $0 < \lambda < 1$.
3. The implicit step solves $y + 2 \lambda y = x$, so $y = x/(1 + 2 \lambda)$ and $\lvert y \rvert = \lvert x \rvert / (1 + 2 \lambda)$ for every $\lambda > 0$.
:::

::: answer chk:mxmn-monotone
1. Yes: $(x - y)(x^3 - y^3) = (x - y)^2 (x^2 + x y + y^2) \ge 0$, since $x^2 + x y + y^2 = (x + y/2)^2 + 3 y^2/4$. No: $(x - y)(-x + y) = -(x - y)^2 < 0$ for $x \ne y$.
2. $F_I(x, u) = \sup_a ( \langle x + u, a \rangle - \lVert a \rVert^2 ) = \frac14 \lVert x + u \rVert^2$, attained at $a = (x + u)/2$. Then $F_I(x, u) - \langle x, u \rangle = \frac14 \lVert x - u \rVert^2$, so equality holds exactly when $u = x$, that is on $\operatorname{gra} I$.
3. $\operatorname{ran}(I + A) = [0, 1]$, so $y = 2$ lies outside it. The pair $(1, 1)$ satisfies $(1 - a)(1 - 0) \ge 0$ for all $a \in [0, 1]$, so you can add it.
:::

::: answer chk:mxmn-resolvents
1. $\lambda N_C = N_C$, so $J_{\lambda A} = J_{N_C} = P_C$ for every $\lambda$, and $A_\lambda x = (x - P_C x)/\lambda$.
2. $J_{\lambda A} x = x/(1 + 2 \lambda)$ and $A_\lambda x = 2 x/(1 + 2 \lambda)$. Part (2) asks for $2 (x - y)^2/(1 + 2 \lambda) \ge 4 \lambda (x - y)^2/(1 + 2 \lambda)^2$, that is $2 (1 + 2 \lambda) \ge 4 \lambda$, which holds.
3. $J_{\lambda A} 1 (x) = \frac{1}{\lambda} \int_0^x e^{-(x - s)/\lambda} \, ds = 1 - e^{-x/\lambda}$.
:::

::: answer chk:mxmn-subdifferential
1. $\operatorname{prox}_{\lambda f}$ is soft thresholding at $\lambda$. So $M_{\lambda f}(x) = x^2/(2 \lambda)$ for $\lvert x \rvert \le \lambda$ and $M_{\lambda f}(x) = \lvert x \rvert - \lambda/2$ otherwise. Its derivative is $x/\lambda$ for $\lvert x \rvert \le \lambda$ and $\operatorname{sign} x$ otherwise, which is $A_\lambda$ of @ex:mxmn-yosida-sign.
2. $\langle M x, x \rangle = x_1^2 + x_1 x_2 + x_2^2 \ge 0$, so it is monotone. It is not symmetric, so by @prop:mxmn-linear it is not a subdifferential.
3. $N_C = \partial \iota_C$ and $N_D = \partial \iota_D$, so $\iota_C = \iota_D + c$. Both functions take the value $+\infty$ at the same points, so $C = D$, and then $c = 0$.
:::

::: answer chk:mxmn-sums
1. Yes: $\operatorname{dom} B = \mathbb{R}$ is open and meets $\operatorname{dom} A = [0, 1]$. $(A + B)(0) = (-\infty, 0] + [-1, 1] = (-\infty, 1]$.
2. The second bound. It needs a point of $\operatorname{dom} A$ with a ball about it in $\operatorname{dom} B$, and the only common point $0$ has no such ball.
3. $x = 1$: there $F(1) = -1$ and $-(y - 1) \ge 0$ for all $y \le 1$. For $x < 1$ the choice $y = 1$ gives $(x - 2)(1 - x) < 0$.
:::

::: answer chk:mxmn-browder-minty
1. Yes. $A' = 1 + \cos u \ge 0$, so $A$ is monotone, and it is continuous, so hemicontinuous. $u A(u)/\lvert u \rvert \ge \lvert u \rvert - 1 \to \infty$, so $A$ is coercive. $A'$ vanishes only at isolated points, so $A$ is strictly increasing, and the solution is unique.
2. $\sin^4 \theta = \frac38 - \frac12 \cos 2 \theta + \frac18 \cos 4 \theta$, and the cosine terms integrate to $0$ over $[0, \pi]$. So $\int_0^1 \sin^4(\pi x) \, dx = \frac38$.
3. The weak form gives $\varphi(u') = c - x$, and symmetry gives $c = \frac12$. As $\varphi(t) = \lvert t \rvert t$, $u'(x) = \operatorname{sign}(\frac12 - x) \lvert \frac12 - x \rvert^{1/2}$. Then $u(x) = \frac23 \bigl( (\frac12)^{3/2} - \lvert \frac12 - x \rvert^{3/2} \bigr)$.
:::

::: answer chk:mxmn-fejer
1. $I = (1 - \alpha) I + \alpha I$, so $I$ is $\alpha$-averaged for every $\alpha$. $-I = (1 - \alpha) I + \alpha N$ forces $N = -\frac{2 - \alpha}{\alpha} I$, which has norm greater than $1$. So $-I$ is averaged for no $\alpha \in (0, 1)$.
2. $\alpha = (\frac43 - \frac89)/(1 - \frac49) = \frac45$.
3. $(1 - \alpha)/\alpha = 3$, and $\frac14 (x - y)^2 + 3 \cdot \frac14 (x - y)^2 = (x - y)^2$, so equality holds. Here $N = -I$.
:::

::: answer chk:mxmn-splitting
1. $J_A x = x/2$, so $x_1 = 2$ and $x_2 = 1$.
2. The steps $\gamma \in [\varepsilon, 2 - \varepsilon]$ for some $\varepsilon \in (0, 1]$, that is each constant $\gamma \in (0, 2)$. For $\gamma = 1$, $\alpha = 2/(4 - 1) = \frac23$.
3. For $\theta = \pi/2$, $\cos \theta = 0$, so $T = 0$ and $z_1 = 0$: one step suffices. As $\theta \to 0$ the rate $\cos \theta$ tends to $1$, and the method becomes slow.
:::

::: answer chk:mxmn-flow
1. $u' = -u$ gives $S_t x = e^{-t} x$. Here $S = \{ 0 \}$ and $d = \lvert x \rvert$. Part (1) asks for $\frac12 e^{-2t} x^2 \le x^2/(2t)$, that is $t e^{-2t} \le 1$, which holds because $t e^{-2t} \le 1/(2e)$.
2. $J_{\lambda A} x = x/(1 + \lambda)$ and $A_\lambda x = x/(1 + \lambda)$. So $u_\lambda(t) = x e^{-t/(1 + \lambda)}$, which tends to $u(t) = x e^{-t}$.
3. $-u' = A u$ means $u_1' = u_2$ and $u_2' = -u_1$. So $S_t x = (x_1 \cos t + x_2 \sin t, -x_1 \sin t + x_2 \cos t)$, the rotation by $-t$. The norm is constant. It is not a gradient flow: the matrix is not symmetric (@prop:mxmn-linear), and $S_t x$ does not converge, which would contradict @prop:mxmn-gradient-flow.
:::

## Exercises

::: solution exr:mxmn-five-maps
On $\mathbb{R}$, a monotone operator is maximal exactly when $\operatorname{ran}(I + A) = \mathbb{R}$, by @thm:mxmn-minty.

(a) The derivative $1 + \cos x$ is at least $0$, so the map is monotone. $2 x + \sin x$ is continuous and tends to $\pm \infty$, so it is onto $\mathbb{R}$. Maximal.

(b) Monotone, since the sign map does not decrease. $\operatorname{ran}(I + A) = (-\infty, -1) \cup \{ 0 \} \cup (1, \infty)$, so it is not maximal. You can add $(0, \frac12)$.

(c) For $x, y > 0$, $(x - y)(-1/x + 1/y) = (x - y)^2/(x y) \ge 0$. The map $x \mapsto x - 1/x$ is continuous on $(0, \infty)$ and goes from $-\infty$ to $+\infty$, so it is onto. Maximal.

(d) $(0 - (-1))(0^2 - (-1)^2) = -1 < 0$. Not monotone.

(e) $N_{[0, 1]} = \partial \iota_{[0, 1]}$ is maximal by @thm:mxmn-subdifferential. Directly: $\operatorname{ran}(I + A) = (-\infty, 0] \cup (0, 1) \cup [1, \infty) = \mathbb{R}$.
:::

::: solution exr:mxmn-matrix-resolvent
$\langle G x, x \rangle = x_1^2 + x_1 x_2 - x_1 x_2 + x_2^2 = \lVert x \rVert^2$. The matrix $I + G$ has rows $(2, 1)$ and $(-1, 2)$, so $J_G = (I + G)^{-1}$ has rows $\frac15 (2, -1)$ and $\frac15 (1, 2)$. Then $G_1 = I - J_G$ has rows $\frac15 (3, 1)$ and $\frac15 (-1, 3)$.

The rows of each matrix are orthogonal with equal length, so $\lVert J_G w \rVert^2 = \frac15 \lVert w \rVert^2$ and $\lVert G_1 w \rVert^2 = \frac25 \lVert w \rVert^2$. @eq:mxmn-firm with $w = x - y$ reads $\frac15 + \frac25 = \frac35 \le 1$. Part (2) of @prop:mxmn-yosida reads $\langle G_1 w, w \rangle = \frac35 \lVert w \rVert^2 \ge \frac25 \lVert w \rVert^2$.
:::

::: solution exr:mxmn-ball-normal-cone
$\lambda N_B = N_B$, so $J_{\lambda A} = P_B$ for every $\lambda$, with $P_B x = x$ for $\lVert x \rVert \le 1$ and $P_B x = x/\lVert x \rVert$ otherwise. So $A_\lambda x = 0$ for $\lVert x \rVert \le 1$ and $A_\lambda x = (1 - 1/\lVert x \rVert) x/\lambda$ otherwise.

(2) $\operatorname{dom} A = B$. For $\lVert x \rVert > 1$, $\lVert A_\lambda x \rVert = (\lVert x \rVert - 1)/\lambda \to \infty$. (3) $J_{\lambda A} x = P_B x$ for all $\lambda$, and the closure of $\operatorname{dom} A$ is $B$.
:::

::: solution exr:mxmn-two-projections
$P_E x = \frac{x_1 + x_2}{2} (1, 1)$, so $T x = (\frac{x_1 + x_2}{2}, 0)$. At $x = (0, 1)$ and $y = 0$: $T x = (\frac12, 0)$ and $x - T x = (-\frac12, 1)$. With $(1 - \alpha)/\alpha = \frac12$, @eq:mxmn-averaged reads $\frac14 + \frac12 \cdot \frac54 = \frac78 \le 1$.

$T$ is not $\frac12$-averaged. By @eq:mxmn-firm, a $\frac12$-averaged linear $T$ has $\lVert T x \rVert^2 \le \langle T x, x \rangle$. At $x = (0, 1)$ this reads $\frac14 \le 0$, which is false.
:::

::: solution exr:mxmn-euler-flow
$J_{h \partial f} x = x/(1 + h)$, so $x_k = (1 + h)^{-k} x$ and $x_n = (1 + t/n)^{-n} x$. Since $n \log(1 + t/n) \to t$, $x_n \to e^{-t} x = S_t x$, by @chk:mxmn-flow.
:::

::: solution exr:mxmn-inverse
The swap $\sigma(x, u) = (u, x)$ maps $\operatorname{gra} A$ onto $\operatorname{gra} A^{-1}$. The expression $\langle x - y, u - v \rangle$ does not change when you swap both pairs. So $\sigma$ maps monotone graphs to monotone graphs, and it keeps inclusions. Hence $\operatorname{gra} A$ is a maximal monotone graph exactly when $\operatorname{gra} A^{-1}$ is one.

The solutions of $u \in A x$ form the set $A^{-1} u$. For maximal $A$, $A^{-1}$ is maximal, and @prop:mxmn-closed-graph shows that $A^{-1} u$ is closed and convex.
:::

::: solution exr:mxmn-moreau-identity
Let $x \in H$ and $p = J_A x$, so $u = x - p \in A p$. Then $p \in A^{-1} u$ and $x = u + p \in u + A^{-1} u$. $A^{-1}$ is maximal by @exr:mxmn-inverse, so $J_{A^{-1}}$ is single-valued, and $J_{A^{-1}} x = u$. Hence $J_A x + J_{A^{-1}} x = p + u = x$.

For $f \in \Gamma_0(H)$, @prop:cvsd-inverse gives $(\partial f)^{-1} = \partial f^*$, and $f^* \in \Gamma_0(H)$. By @thm:mxmn-subdifferential, $J_{\partial f} = \operatorname{prox}_f$ and $J_{\partial f^*} = \operatorname{prox}_{f^*}$. So $\operatorname{prox}_f + \operatorname{prox}_{f^*} = I$.
:::

::: solution exr:mxmn-fitzpatrick-linear
Since $\langle a, M a \rangle = \langle S a, a \rangle$ and $\langle x, M a \rangle = \langle M^\top x, a \rangle$,
$$ F_M(x, u) = \sup_a \bigl( \langle a, w \rangle - \langle S a, a \rangle \bigr) , \qquad w = M^\top x + u . $$
(a) $S$ is positive semidefinite because $M$ is monotone, and it is invertible, so it is positive definite. The concave quadratic has its maximum where $2 S a = w$. The value at $a = \frac12 S^{-1} w$ is $\frac12 \langle S^{-1} w, w \rangle - \frac14 \langle S^{-1} w, w \rangle = \frac14 \langle S^{-1} w, w \rangle$. For $M = I$ this gives $\frac14 \lVert x + u \rVert^2$, as in @chk:mxmn-monotone.

(b) For the rotation $S = 0$, so $F_M(x, u) = \sup_a \langle a, w \rangle$. This is $0$ if $w = 0$ and $+\infty$ otherwise. As $M^\top = -M$, $w = 0$ means $u = M x$. So $F_M = \iota_{\operatorname{gra} M}$. On the graph $\langle x, M x \rangle = 0$, so this agrees with @prop:mxmn-fitzpatrick.
:::

::: solution exr:mxmn-bounded-domain
(a) Let $u \in H$ and $n \ge 1$. The operator $x \mapsto \{ n(v - u) : v \in A x \}$ is maximally monotone, since it multiplies the differences of the values of $A$ by $n$. By @thm:mxmn-minty there are $x_n$ and $v_n \in A x_n$ with $x_n + n(v_n - u) = 0$, that is $v_n = u - x_n/n$. The points $x_n$ lie in the bounded set $\operatorname{dom} A$, so $v_n \to u$ in norm. By @thm:wtop-reflexive-ball a subsequence converges weakly to some $x$, and @prop:mxmn-closed-graph gives $u \in A x$. On $\mathbb{R}$ the zero map $A x = \{ 0 \}$ is maximally monotone by @prop:mxmn-hemicontinuous, and its range is $\{ 0 \}$.

(b) $N_C$ is maximally monotone by @thm:mxmn-subdifferential, so $F + N_C$ is maximally monotone by @lem:mxmn-lipschitz-sum. Its domain is the bounded set $C$. By (a) there is $x$ with $0 \in F(x) + N_C(x)$, which is @eq:mxmn-vi.
:::

::: solution exr:mxmn-linear-bounded
$\operatorname{dom} M = H$, so $0$ is an interior point of the domain. By @thm:mxmn-locally-bounded there are $\delta > 0$ and $K$ with $\lVert M x \rVert \le K$ for $\lVert x \rVert \le \delta$. By linearity $\lVert M x \rVert \le (K/\delta) \lVert x \rVert$ for all $x$.
:::

::: solution exr:mxmn-strongly-monotone
Let $p = J_{\lambda A} x$ and $q = J_{\lambda A} y$. Then $(x - p)/\lambda \in A p$ and $(y - q)/\lambda \in A q$. Monotonicity of $A - \mu I$ gives
$$ \langle (x - p) - (y - q), p - q \rangle \ge \lambda \mu \lVert p - q \rVert^2 , \qquad \text{so} \qquad \langle x - y, p - q \rangle \ge (1 + \lambda \mu) \lVert p - q \rVert^2 . $$
The Cauchy-Schwarz inequality gives $\lVert p - q \rVert \le (1 + \lambda \mu)^{-1} \lVert x - y \rVert$. $J_{\lambda A}$ is defined on $H$ by @thm:mxmn-resolvent, so Banach's theorem (@thm:cmap-banach) gives a fixed point $z$. $J_{\lambda A} z = z$ means $0 \in A z$. If $z'$ is another zero, then $0 = \langle z - z', 0 - 0 \rangle \ge \mu \lVert z - z' \rVert^2$, so $z' = z$. Finally $x_k - z = J_{\lambda_k A} x_{k - 1} - J_{\lambda_k A} z$, so $\lVert x_k - z \rVert \le (1 + \lambda_k \mu)^{-1} \lVert x_{k - 1} - z \rVert$. Induction gives the bound.
:::

::: solution exr:mxmn-subspaces
$T = P_D P_E$ is $\frac23$-averaged by @prop:mxmn-composition. The argument of @ex:mxmn-alternating works in every Hilbert space and gives $\operatorname{Fix} T = D \cap E$, which contains $0$. By @thm:mxmn-krasnoselskii-mann, $x_k \rightharpoonup x$ for some $x \in D \cap E$.

Let $Q = P_{D \cap E}$. The projection onto a closed subspace is linear, and it maps each vector orthogonal to the subspace to $0$. For $y \in H$, $y - P_D y$ is orthogonal to $D$, so also to $D \cap E$. Hence $Q P_D y = Q y$, and in the same way $Q P_E y = Q y$. So $Q x_{k + 1} = Q x_k = \dots = Q x_0$. $Q$ is self-adjoint, so $\langle Q x_k, w \rangle = \langle x_k, Q w \rangle \to \langle x, Q w \rangle = \langle Q x, w \rangle$ for each $w$. So $Q x_0 = Q x = x$.
:::

::: solution exr:mxmn-obstacle
(a) $V$ is a Hilbert space with this inner product (@prop:hilb-h01). For $v \in V$, $\lvert v(x) \rvert \le \int_0^1 \lvert v' \rvert \le \lVert v \rVert_V$. So convergence in $V$ gives uniform convergence, and $K$ is closed. $K$ is convex, and it contains $x (1 - x) = \frac14 - (x - \frac12)^2 \ge \psi(x)$. The inequality says $\langle 0 - u, v - u \rangle_V \le 0$ for all $v \in K$. By @thm:lsp-projection this holds for exactly one $u \in K$, namely $u = P_K 0$.

(b) First, $\psi'(x_0) = -4 (x_0 - \frac12) = 2 - \sqrt2 = m$, and $\psi(x_0) = \frac14 - \frac{6 - 4 \sqrt2}{8} = \frac{\sqrt2 - 1}{2} = m x_0$. So $u$ is continuous, $u'$ is continuous, and $u(0) = u(1) = 0$. Hence $u \in V$. On $[0, x_0]$ the function $m x - \psi(x)$ is convex, and its value and its derivative vanish at $x_0$. So it is at least $0$ there. By symmetry $u \ge \psi$ on $[1 - x_0, 1]$, and so $u \in K$.

Let $v \in K$ and $w = v - u$, so $w(0) = w(1) = 0$. On each of the three intervals $u'$ is smooth, with $u'' = 0$ on the outer ones and $u'' = -4$ on the middle one. Integrate by parts on each interval with @thm:ldiff-ftc. The inner boundary terms cancel because $u'$ is continuous, and the outer ones vanish because $w(0) = w(1) = 0$. So
$$ \int_0^1 u' w' = - \int_0^1 u'' w = 4 \int_{x_0}^{1 - x_0} (v - \psi) \ge 0 . $$
:::

::: solution exr:mxmn-dr-compute
(a) By @ex:mxmn-two-lines, $T$ is multiplication by $\cos \frac{\pi}{3} \, e^{i \pi/3} = \frac12 e^{i \pi/3}$. So $z_1 = (0.5, 0.8660)$, $z_2 = (-0.25, 0.4330)$ and $z_3 = (-0.25, 0)$, with norms $2$, $1$, $0.5$, $0.25$. The shadows are $x_0 = (2, 0)$, $x_1 = (0.5, 0)$, $x_2 = (-0.25, 0)$ and $x_3 = (-0.25, 0)$. You can check $z_1$ by hand: $x_0 = (2, 0)$, $2 x_0 - z_0 = (2, 0)$, and $y_1 = P_{L_{\pi/3}} (2, 0) = (0.5, 0.8660)$. So $z_1 = z_0 + y_1 - x_0 = y_1$.

(b) $x_k = P_{L_0} z_k = (z_{k, 1}, 0)$ and $2 x_k - z_k = (z_{k, 1}, -z_{k, 2})$. Then $y_{k + 1} = (z_{k, 1}, 1)$, and $z_{k + 1} = z_k + (0, 1)$. So $z_k = z_0 + k (0, 1)$ and $\lVert z_k \rVert \to \infty$. The shadow $x_k = (z_{0, 1}, 0)$ does not move. Here $\operatorname{zer}(A + B) = L_0 \cap L = \emptyset$, so @thm:mxmn-douglas-rachford does not apply. The difference $y_{k + 1} - x_k = (0, 1)$ is the shortest vector from $L_0$ to $L$.
:::

::: solution exr:mxmn-admm
(a) In @eq:mxmn-dr put $z = u_k = x_{k + 1} + w_k$, with $J_B = \operatorname{prox}_g$ and $J_A = \operatorname{prox}_f$ by @thm:mxmn-subdifferential. Then $J_B u_k = \operatorname{prox}_g(x_{k + 1} + w_k) = z_{k + 1}$. Next, $2 z_{k + 1} - u_k = z_{k + 1} - (w_k + x_{k + 1} - z_{k + 1}) = z_{k + 1} - w_{k + 1}$, and $J_A$ maps it to $\operatorname{prox}_f(z_{k + 1} - w_{k + 1}) = x_{k + 2}$. The new point is $u_k + x_{k + 2} - z_{k + 1} = x_{k + 2} + w_{k + 1} = u_{k + 1}$.

(b) By @exr:mxmn-moreau-identity, $R_{A^{-1}} = 2 (I - J_A) - I = -R_A$. Next, $(y, v) \in \operatorname{gra} A^\vee$ means $(-v, -y) \in \operatorname{gra} A$. This map of pairs keeps $\langle x - y, u - v \rangle$, so $A^\vee$ is maximal. Solving $x - p \in A^\vee p$ gives $J_{A^\vee} x = -J_{A^{-1}}(-x)$, so $R_{A^\vee} x = -R_{A^{-1}}(-x) = R_A(-x)$. Hence
$$ R_{A^\vee} R_{B^{-1}} z = R_A(-R_{B^{-1}} z) = R_A R_B z . $$
So the method for $(A^\vee, B^{-1})$ has the same map $T$ and the same points $u_k$. Its shadow is $J_{B^{-1}} u_k = u_k - z_{k + 1} = w_{k + 1}$, the scaled multiplier.

For $A = \partial f$, $A^\vee y = -\partial f^*(-y)$, which is $\partial (f^* \circ (-I))(y)$ by the definition of a subgradient. $B^{-1} = \partial g^*$ by @prop:cvsd-inverse. If $0 \in \partial (f^* \circ (-I))(y) + \partial g^*(y)$, then adding the two subgradient inequalities shows that $y$ minimizes $f^*(-y) + g^*(y)$. So ADMM is the Douglas-Rachford method for the dual problem.
:::

::: solution exr:mxmn-odd
$T 0 = -T 0$, so $T 0 = 0$ and $0 \in \operatorname{Fix} T$. By @thm:mxmn-krasnoselskii-mann, $\lVert x_k \rVert$ does not increase, say to $r$, and $x_k - x_{k + 1} \to 0$. $T^p$ is odd and nonexpansive, so
$$ \lVert x_{n + m + p} + x_{n + p} \rVert = \lVert T^p x_{n + m} - T^p(-x_n) \rVert \le \lVert x_{n + m} + x_n \rVert . $$
Also $\lVert x_{n + m + p} + x_{n + p} \rVert \ge 2 \lVert x_{n + p} \rVert - \sum_{i < m} \lVert x_{n + p + i + 1} - x_{n + p + i} \rVert$. As $p \to \infty$ the right side tends to $2 r$. So $\lVert x_{n + m} + x_n \rVert \ge 2 r$ for all $n, m$. The parallelogram law and $\lVert x_{n + m} \rVert \le \lVert x_n \rVert$ give
$$ \lVert x_{n + m} - x_n \rVert^2 = 2 \lVert x_{n + m} \rVert^2 + 2 \lVert x_n \rVert^2 - \lVert x_{n + m} + x_n \rVert^2 \le 4 \lVert x_n \rVert^2 - 4 r^2 , $$
which tends to $0$ uniformly in $m$. So $(x_k)$ is a Cauchy sequence with a limit $x$, and $x = T x$ because $T$ is continuous.
:::

::: solution exr:mxmn-interior
(a) For $\lVert w \rVert \le 1$ the point $z + r w$ lies in $S$, so $\lVert x_{k + 1} - z - r w \rVert^2 \le \lVert x_k - z - r w \rVert^2$. Expand both sides. The terms $r^2 \lVert w \rVert^2$ cancel, and
$$ 2 r \langle x_k - x_{k + 1}, w \rangle \le \lVert x_k - z \rVert^2 - \lVert x_{k + 1} - z \rVert^2 . $$
Take $w = (x_k - x_{k + 1})/\lVert x_k - x_{k + 1} \rVert$ when $x_k \ne x_{k + 1}$. The sum over $k$ telescopes, so $\sum_k \lVert x_k - x_{k + 1} \rVert \le \lVert x_0 - z \rVert^2/(2 r)$. Hence $(x_k)$ is a Cauchy sequence, and it converges in norm.

(b) $N_D$ and $N_E$ are maximal by @thm:mxmn-subdifferential. By the proof of @thm:mxmn-douglas-rachford, $\operatorname{Fix} T$ contains $x + 0$ for each $x \in D \cap E$, so it contains a ball. The sequence $(z_k)$ is Fejér monotone with respect to $\operatorname{Fix} T$ by @thm:mxmn-krasnoselskii-mann, so by (a) it converges in norm to some $\bar z$. The shadow $x_k = P_E z_k$ converges in norm to $P_E \bar z$, since $P_E$ is nonexpansive.
:::

::: solution exr:mxmn-flow-rate
(a) $A$ has exactly one zero $z$ by @exr:mxmn-strongly-monotone. Let $u(t) = S_t x$ and $\varphi(t) = \lVert u(t) - z \rVert^2$. On each $[0, T]$, $\varphi$ is Lipschitz, because $u$ is Lipschitz and bounded. Where $u$ is differentiable,
$$ \varphi(t + h) - \varphi(t) = 2 \langle u(t + h) - u(t), u(t) - z \rangle + \lVert u(t + h) - u(t) \rVert^2 , $$
so $\varphi'(t) = 2 \langle u'(t), u(t) - z \rangle$. Since $-u'(t) \in A u(t)$ and $0 \in A z$, monotonicity of $A - \mu I$ gives $\varphi'(t) \le -2 \mu \varphi(t)$ for almost every $t$. The function $e^{2 \mu t} \varphi(t)$ is Lipschitz on $[0, T]$, with derivative $e^{2 \mu t} (\varphi' + 2 \mu \varphi) \le 0$ almost everywhere. By @thm:ldiff-ftc it does not increase. So $\varphi(t) \le e^{-2 \mu t} \varphi(0)$.

(b) The rotation is maximal by @prop:mxmn-linear, with $\operatorname{dom} A = \mathbb{R}^2$. The curve $u(t) = (x_1 \cos t + x_2 \sin t, -x_1 \sin t + x_2 \cos t)$ has $u' = (u_2, -u_1) = -A u$, and it is $\lVert x \rVert$-Lipschitz. By uniqueness in @thm:mxmn-flow, $S_t x = u(t)$. Its norm is $\lVert x \rVert$. Since $u(2 \pi n) = x$ and $u(2 \pi n + \pi) = -x$, it has no limit for $x \ne 0$.
:::

::: solution exr:mxmn-kirszbraun
Let $F = \frac12 (I + T)$ on $D$. For $x, y \in D$ put $a = F x - F y$ and $d = x - y$. Then $\lVert T x - T y \rVert^2 = \lVert 2 a - d \rVert^2 = 4 \lVert a \rVert^2 - 4 \langle a, d \rangle + \lVert d \rVert^2 \le \lVert d \rVert^2$, so $\langle a, d - a \rangle \ge 0$. Hence the operator $A_0$ with $\operatorname{gra} A_0 = \{ (F x, x - F x) : x \in D \}$ is monotone.

The monotone operators whose graphs contain $\operatorname{gra} A_0$ form a family ordered by inclusion of graphs. The union of a chain is monotone, because any two of its pairs lie in one member. Zorn's lemma gives a maximal member $A$. Each monotone extension of $A$ lies in the family, so $A$ is maximally monotone.

By @thm:mxmn-resolvent, $J_A$ is defined on $H$, single-valued and firmly nonexpansive. For $x \in D$, $(F x, x - F x) \in \operatorname{gra} A$ means $x \in F x + A(F x)$, so $J_A x = F x$. By @eq:mxmn-firm, $2 J_A - I$ is nonexpansive on $H$, and on $D$ it equals $2 F - I = T$.
:::

::: solution exr:mxmn-lean
Write $a = p - q$ and $b = u - v$. Then $(p + u) - (q + v) = a + b$, and $\lVert a + b \rVert^2 = \lVert a \rVert^2 + 2 \langle a, b \rangle + \lVert b \rVert^2 \ge \lVert a \rVert^2$. Both norms are at least $0$, so $\lVert a \rVert \le \lVert a + b \rVert$.

```lean
import Mathlib

open scoped RealInnerProductSpace

example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] (p q u v : E)
    (h : 0 ≤ ⟪p - q, u - v⟫) : ‖p - q‖ ≤ ‖(p + u) - (q + v)‖ := by
  have e : (p + u) - (q + v) = (p - q) + (u - v) := by abel
  rw [e]
  have s := norm_add_sq_real (p - q) (u - v)
  nlinarith [norm_nonneg (p - q), norm_nonneg ((p - q) + (u - v)), sq_nonneg ‖u - v‖]
```

If $p = J_A x$ and $q = J_A y$, then $u = x - p \in A p$ and $v = y - q \in A q$. Monotonicity gives the hypothesis, and the conclusion is $\lVert J_A x - J_A y \rVert \le \lVert x - y \rVert$.
:::
