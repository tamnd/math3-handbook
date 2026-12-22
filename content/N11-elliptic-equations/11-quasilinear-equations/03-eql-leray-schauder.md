---
title: A fixed point with an estimate
---

## From a bound to a solution

To solve $Qu = 0$ we freeze the coefficients. Take a function $v$ and solve the *linear* problem
$$ - \sum_{i,j} a_{ij}(\nabla v) \, \partial_{ij} u = 0 \ \text{ in } U , \qquad u = g \ \text{ on } \partial U . $$ {#eq:eql-frozen-problem}
Call the solution $Tv$. A solution of our problem is a fixed point $u = Tu$. Schauder's theorem (@thm:fred-schauder-fixed-point) needs a closed bounded convex set that $T$ maps to itself. Such a set is hard to find: if $v$ is steep, then the ellipticity of the linear problem is weak, and $Tv$ can be steeper than $v$. The next theorem asks for much less.

::: theorem thm:eql-leray-schauder (Leray-Schauder theorem)
Let $X$ be a Banach space, and let $T \colon X \to X$ be continuous and such that $T(D)$ is relatively compact for each bounded set $D$. Suppose that there is a number $M$ with
$$ x \in X , \ t \in [0, 1] , \ x = t \, T(x) \quad \Longrightarrow \quad \lVert x \rVert \le M . $$ {#eq:eql-a-priori}
Then $T$ has a fixed point.
:::

This is the **Leray-Schauder theorem**. In words: if all possible solutions of all problems $x = tT(x)$ lie in one ball, then there is a solution for $t = 1$. The bound is needed for the solutions only, and not for other elements $x$. @fig:eql-homotopy has two examples on the line.

::: proof
Let $R = M + 1$ and $D = \{ x \in X : \lVert x \rVert \le R \}$. The map $\rho(y) = y$ for $\lVert y \rVert \le R$ and $\rho(y) = \frac{R}{\lVert y \rVert} \, y$ for $\lVert y \rVert > R$ is continuous from $X$ to $D$. Let $T^* = \rho \circ T$. It is continuous and maps $D$ to itself. The set $T^*(D)$ is a subset of $\rho \big( \overline{T(D)} \big)$, which is compact as the continuous image of a compact set. So @thm:fred-schauder-fixed-point gives $x \in D$ with $x = T^*(x)$.

If $\lVert T(x) \rVert \le R$, then $x = T(x)$ and we are done. If $\lVert T(x) \rVert > R$, then $x = t \, T(x)$ with $t = \frac{R}{\lVert T(x) \rVert} < 1$, and $\lVert x \rVert = R > M$. This contradicts @eq:eql-a-priori.
:::

::: figure fig:eql-homotopy {fig=n11-eql-homotopy width=0.95}
The solutions of $x = t \, T(x)$ on the line, with $t$ on the horizontal axis. (a) $T(x) = 2 \cos x$. All solutions lie in the strip $|x| \le 2$, and the curve from $(0, 0)$ reaches $t = 1$. (b) $T(x) = x + 1$. The solutions $x = \frac{t}{1 - t}$ have no common bound, and there is none for $t = 1$.
:::

The parameter $t$ joins the problem $x = 0$, which we can solve, to the problem that we want to solve. The method of continuity in @thm:esc-continuity did the same for linear problems. There the step from $t$ to $t + \varepsilon$ used that the operators have inverses. Here no inverse is needed, and there can be several solutions for one $t$. What is needed is compactness, and elliptic equations have it: the solution operator gains derivatives.

## The Dirichlet problem

::: theorem thm:eql-reduction (A bound for the gradient is enough)
Let $U$ be smooth, let $Q$ be as in @def:eql-quasilinear, and let $g \in C^\infty(\bar U)$. Suppose that there are $\gamma \in (0, 1)$ and $M$ such that for each $t \in [0, 1]$ and each $u \in C^2(\bar U)$
$$ Qu = 0 \ \text{ in } U , \quad u = tg \ \text{ on } \partial U \quad \Longrightarrow \quad \lVert u \rVert_{C^{1,\gamma}(\bar U)} \le M . $$ {#eq:eql-gradient-bound}
Then the problem $Qu = 0$ in $U$, $u = g$ on $\partial U$ has exactly one solution $u \in C^2(U) \cap C(\bar U)$, and $u \in C^\infty(\bar U)$.
:::

::: proof
*Plan.* We apply @thm:eql-leray-schauder in $X = C^{1,\gamma}(\bar U)$ to the map $T$ of the linear problem @eq:eql-frozen-problem.

*The map $T$.* Let $v \in X$ with $\lVert v \rVert_X \le R$. The values of $\nabla v$ lie in the ball $|p| \le R$. There the functions $a_{ij}$ are Lipschitz, and the least eigenvalue of $(a_{ij}(p))$ has a positive lower bound. So the coefficients $a_{ij}(\nabla v)$ are in $C^{0,\gamma}(\bar U)$, and their bounds $a_0$ and $\Lambda$ depend only on $R$. By @thm:esc-solvability there is exactly one solution $u = Tv \in C^{2,\gamma}(\bar U)$, and $\lVert u \rVert_{C^{2,\gamma}} \le C(R) \, \lVert g \rVert_{C^{2,\gamma}}$.

*Compactness.* So $T$ maps the ball of radius $R$ in $X$ to a bounded set of $C^{2,\gamma}(\bar U)$. By @prop:esc-compact each sequence in this set has a subsequence that converges in $C^2(\bar U)$. Convergence in $C^2(\bar U)$ implies convergence in $W^{2,p}(U)$ for each $p$, and so in $X$ by @thm:esm-embedding with $p \ge \frac{n}{1 - \gamma}$, $p > n$. Hence the set is relatively compact in $X$.

*Continuity.* Let $v_j \to v$ in $X$ and $u_j = T v_j$. A subsequence of $u_j$ converges in $C^2(\bar U)$ and in $X$ to a function $u$. By @prop:esc-rules $u \in C^{2,\gamma}(\bar U)$. In the limit $u$ solves @eq:eql-frozen-problem for $v$. The solution is unique, so $u = Tv$. Since each subsequence of $u_j$ has a further subsequence with this limit, $T v_j \to T v$ in $X$.

*The bound.* Let $u = t \, Tu$ with $t \in [0, 1]$. Then $u \in C^{2,\gamma}(\bar U)$, $- \sum a_{ij}(\nabla u) \, \partial_{ij} u = 0$ and $u = tg$ on $\partial U$. This says $Qu = 0$. By @eq:eql-gradient-bound $\lVert u \rVert_X \le M$. So $T$ has a fixed point $u$, and $u$ is a solution in $C^{2,\gamma}(\bar U)$. By @cor:eql-unique it is the only one.

*Smoothness.* Let $k \ge 1$ and $u \in C^{k+1,\gamma}(\bar U)$. For $k = 1$ this is known. Then the coefficients $a_{ij}(\nabla u)$ are in $C^{k,\gamma}(\bar U)$. By @thm:esc-higher, part 2, $u \in C^{k+2,\gamma}(\bar U)$. So $u \in C^\infty(\bar U)$ by induction.
:::

The problem with $tg$ in place of $g$ is of the same kind. So an a priori estimate that depends only on the size of $g$ holds for all $t$ at once.

::: example ex:eql-one-step (One step for a flat wire)
Let $U$ be the unit disc and $g = \varepsilon (x^2 - y^2)$ with a small $\varepsilon$. For the minimal surface equation in the form @eq:eql-lagrange we compute $u = Tg$, the first step from $v = g$. With $g_x = 2 \varepsilon x$ and $g_y = -2 \varepsilon y$ the linear problem is
$$ \Delta u + 4 \varepsilon^2 \big( y^2 u_{xx} + 2xy \, u_{xy} + x^2 u_{yy} \big) = 0 \ \text{ in } U , \qquad u = g \ \text{ on } \partial U . $$
Put $u = g + \varepsilon^3 \psi$. The terms of order $\varepsilon^3$ give $\Delta \psi = 8 (x^2 - y^2)$ with $\psi = 0$ on the circle. For a harmonic polynomial $q$ of degree $2$ in the plane $\Delta (|x|^2 q) = 4q + 8q = 12q$. So $\psi = - \frac23 (1 - |x|^2)(x^2 - y^2)$, and
$$ Tg = g \, \Big( 1 - \tfrac23 \varepsilon^2 \, (1 - |x|^2) \Big) + O(\varepsilon^5) . $$ {#eq:eql-one-step}
The film is a little flatter than the harmonic function in the middle. For $\varepsilon = 0.1$ the change is at most $0.17$ percent of $\varepsilon$.
:::

::: check chk:eql-leray-schauder
1. Which condition of @thm:eql-leray-schauder fails for $T(x) = x + 1$ on $\mathbb{R}$?
2. Let $T$ be as in the theorem and $T(X)$ bounded. Why is there always a fixed point?
3. Why does the proof take $R = M + 1$ and not $R = M$?
4. Where does the proof of @thm:eql-reduction use that $U$ is smooth?
:::
