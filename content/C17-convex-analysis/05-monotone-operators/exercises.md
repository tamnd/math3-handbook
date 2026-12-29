---
title: Exercises
---

::: exercise exr:mxmn-five-maps {level=1}
Decide for each operator on $\mathbb{R}$ below whether it is monotone, and whether it is maximally monotone. Operator (a) is $x \mapsto x + \sin x$, and (b) is the sign map with value $0$ at $0$. Operator (c) is $x \mapsto -1/x$ on $(0, \infty)$, with empty values for $x \le 0$. Operators (d) and (e) are $x \mapsto x^2$ and $N_{[0, 1]}$.
:::

::: exercise exr:mxmn-matrix-resolvent {level=1}
Let $G$ be the matrix with rows $(1, 1)$ and $(-1, 1)$. Show that $\langle G x, x \rangle = \lVert x \rVert^2$. Compute $J_G$ and the Yosida approximation $G_1$, and check @eq:mxmn-firm for $J_G$ and part (2) of @prop:mxmn-yosida for $G_1$.
:::

::: exercise exr:mxmn-ball-normal-cone {level=1}
Let $B$ be the closed unit ball of $H$ and $A = N_B$. Find $J_{\lambda A}$ and $A_\lambda$ for every $\lambda > 0$. Check parts (2) and (3) of @thm:mxmn-yosida-limit.
:::

::: exercise exr:mxmn-two-projections {level=1}
Let $D = \{ x \in \mathbb{R}^2 : x_2 = 0 \}$ and $E = \{ x \in \mathbb{R}^2 : x_1 = x_2 \}$. Find $T = P_D P_E$, and check @eq:mxmn-averaged with $\alpha = \frac23$ at $x = (0, 1)$ and $y = 0$. Is $T$ also $\frac12$-averaged?
:::

::: exercise exr:mxmn-euler-flow {level=1}
Let $f(x) = \frac12 x^2$ on $\mathbb{R}$, and let $h = t/n$. Compute the $n$ implicit Euler steps $x_k = J_{h \partial f} x_{k - 1}$ from $x_0 = x$. Show that $x_n \to S_t x$ as $n \to \infty$.
:::

::: exercise exr:mxmn-inverse {level=2}
Show that $A$ is maximally monotone if and only if $A^{-1}$ is maximally monotone. Deduce that for maximal $A$ and each $u \in H$, the set of solutions $x$ of $u \in A x$ is closed and convex.
:::

::: exercise exr:mxmn-moreau-identity {level=2}
Let $A$ be maximally monotone. Show that $J_A + J_{A^{-1}} = I$. Deduce that $\operatorname{prox}_f + \operatorname{prox}_{f^*} = I$ for $f \in \Gamma_0(H)$.
:::

::: exercise exr:mxmn-fitzpatrick-linear {level=2}
Let $M \colon \mathbb{R}^n \to \mathbb{R}^n$ be linear and monotone, and let $S = \frac12 (M + M^\top)$. (a) If $S$ is invertible, show that $F_M(x, u) = \frac14 \langle S^{-1} (M^\top x + u), M^\top x + u \rangle$. (b) For the rotation $M x = (-x_2, x_1)$, show that $F_M$ is the indicator function of $\operatorname{gra} M$.
:::

::: exercise exr:mxmn-bounded-domain {level=2}
(a) Let $A$ be maximally monotone, and let $\operatorname{dom} A$ be bounded. Show that $\operatorname{ran} A = H$. Begin with points $x_n$ that satisfy $u - x_n/n \in A x_n$. Find a maximally monotone operator on $\mathbb{R}$ that is not onto. (b) Let $C$ be nonempty, bounded, closed and convex, and let $F \colon H \to H$ be monotone and Lipschitz. Show that the variational inequality @eq:mxmn-vi has a solution.
:::

::: exercise exr:mxmn-linear-bounded {level=2}
Let $M \colon H \to H$ be linear and monotone. Show that $M$ is bounded.
:::

::: exercise exr:mxmn-strongly-monotone {level=2}
Let $\mu > 0$, and let $A$ be maximally monotone with $A - \mu I$ monotone. Show that $J_{\lambda A}$ is $(1 + \lambda \mu)^{-1}$-Lipschitz, that $A$ has exactly one zero $z$, and that the proximal point algorithm satisfies $\lVert x_k - z \rVert \le \prod_{j \le k} (1 + \lambda_j \mu)^{-1} \lVert x_0 - z \rVert$.
:::

::: exercise exr:mxmn-subspaces {level=2}
Let $D$ and $E$ be closed linear subspaces of $H$, let $x_0 \in H$ and $x_{k + 1} = P_D P_E x_k$. Show that $x_k \rightharpoonup P_{D \cap E} x_0$. Use that $P_{D \cap E} P_D = P_{D \cap E} P_E = P_{D \cap E}$.
:::

::: exercise exr:mxmn-obstacle {level=2}
Let $V = H^1_0(0, 1)$ with $\langle u, v \rangle_V = \int_0^1 u' v'$, let $\psi(x) = \frac14 - 2 (x - \frac12)^2$, and let $K = \{ v \in V : v \ge \psi \}$. (a) Show that there is exactly one $u \in K$ with $\int_0^1 u' (v - u)' \ge 0$ for all $v \in K$. (b) Let $x_0 = \sqrt{2}/4$ and $m = 2 - \sqrt{2}$. Show that the solution is $u(x) = m x$ on $[0, x_0]$, $u = \psi$ on $[x_0, 1 - x_0]$ and $u(x) = m (1 - x)$ on $[1 - x_0, 1]$.
:::

::: exercise exr:mxmn-dr-compute {level=2 compute=true}
(a) Run @eq:mxmn-dr for the lines $L_0$ and $L_{\pi/3}$ of @ex:mxmn-two-lines from $z_0 = (2, 0)$, for three steps. (b) Run it for $B = N_{L_0}$ and $A = N_L$ with the parallel line $L = \{ x : x_2 = 1 \}$. Show that $z_k = z_0 + k (0, 1)$, and describe the shadow sequence.
:::

::: exercise exr:mxmn-admm {level=2}
Let $f, g \in \Gamma_0(H)$. The scaled form of [[admm|ADMM]] with parameter $1$ for the problem $\min f(x) + g(z)$ with $x = z$ has the steps $x_{k + 1} = \operatorname{prox}_f(z_k - w_k)$, $z_{k + 1} = \operatorname{prox}_g(x_{k + 1} + w_k)$ and $w_{k + 1} = w_k + x_{k + 1} - z_{k + 1}$. (a) Show that $u_k = x_{k + 1} + w_k$ is the sequence @eq:mxmn-dr for $B = \partial g$ and $A = \partial f$, with $x_k$ there equal to $z_{k + 1}$ here. (b) Put $A^\vee = (-I) A^{-1} (-I)$. Show that $R_{A^{-1}} = -R_A$, that $R_{A^\vee} R_{B^{-1}} = R_A R_B$, and that each point of $\operatorname{zer}(A^\vee + B^{-1})$ solves the dual problem $\min_y f^*(-y) + g^*(y)$.
:::

::: exercise exr:mxmn-odd {level=3}
Let $T \colon H \to H$ be $\alpha$-averaged and odd, that is $T(-x) = -T x$. Show that the iterates $x_k = T^k x_0$ converge in norm to a fixed point. Begin with $\lVert x_{n + m} + x_n \rVert \ge \lVert x_{n + m + p} + x_{n + p} \rVert$.
:::

::: exercise exr:mxmn-interior {level=3}
(a) Let $(x_k)$ be Fejér monotone with respect to $S$, and let the closed ball about $z$ with radius $r > 0$ lie in $S$. Show that $2 r \lVert x_k - x_{k + 1} \rVert \le \lVert x_k - z \rVert^2 - \lVert x_{k + 1} - z \rVert^2$, so that $(x_k)$ converges in norm. (b) Let $D$ and $E$ be closed convex sets with $\operatorname{int}(D \cap E) \ne \emptyset$. Show that the Douglas-Rachford sequence for $A = N_D$ and $B = N_E$ and its shadow converge in norm.
:::

::: exercise exr:mxmn-flow-rate {level=3}
(a) Let $A$ be maximally monotone with $A - \mu I$ monotone for some $\mu > 0$, and let $z$ be its zero. Show that $\lVert S_t x - z \rVert \le e^{-\mu t} \lVert x - z \rVert$ for $x \in \operatorname{dom} A$. (b) For the rotation $A x = (-x_2, x_1)$, show that $S_t x$ has constant norm, and that for $x \ne 0$ it does not converge as $t \to \infty$.
:::

::: exercise exr:mxmn-kirszbraun {level=3}
Let $D \subseteq H$ be nonempty and $T \colon D \to H$ nonexpansive. Show that $T$ extends to a nonexpansive map from $H$ to $H$. Use Zorn's lemma to extend a monotone operator to a maximal one, and use @thm:mxmn-resolvent.
:::

::: exercise exr:mxmn-lean {level=2 lean=true}
In Lean with Mathlib, let $E$ be a real inner product space and $p, q, u, v \in E$ with $0 \le \langle p - q, u - v \rangle$. Prove that $\lVert p - q \rVert \le \lVert (p + u) - (q + v) \rVert$. This says that the resolvent of a monotone operator is nonexpansive.
:::

## Talk about it

- The implicit step converges for every maximal operator, and the explicit step can spiral out. What does the implicit step cost in a real problem, and when is the cost worth it?
- Weak convergence is the best general result, by @thm:mxmn-guler and @thm:mxmn-baillon. Which hypotheses in this chapter give norm convergence, and how would you check them in an application?
- In @ex:mxmn-two-lines the step $\gamma$ has no effect, because $\gamma N_L = N_L$. For which pairs of operators does the step change the speed of the Douglas-Rachford method?
