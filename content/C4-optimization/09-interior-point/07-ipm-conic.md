---
title: Cone programs
---

A linear program asks $x \ge 0$, that is $x \in \mathbb{R}^n_+$. Replace the orthant by a closed convex cone $K$. The problem "minimize $\langle c, x \rangle$ subject to $Ax = b$ and $x \in K$" has the dual "maximize $\langle b, y \rangle$ subject to $c - A^{\mathsf T} y \in K^*$", with the dual cone of @def:cvxs-dual-cone. Weak duality holds by the same line as for linear programs: $\langle c, x \rangle - \langle b, y \rangle = \langle x, c - A^{\mathsf T} y \rangle \ge 0$. The second-order cone $\mathcal{Q}_n$ of @eq:cvxs-soc and the cone $\mathbb{S}^n_+$ are self-dual (@prop:cvxs-self-dual), and @fig:ipm-cones shows both.

::: figure fig:ipm-cones {fig=c4-ipm-cones width=1}
(a) The second-order cone $\mathcal{Q}_2$, cut at $t = 1$. (b) The cone of positive semidefinite matrices $\left[\begin{smallmatrix} x & y \\ y & z \end{smallmatrix}\right]$, drawn in the coordinates $(x, y, z)$ and cut at $x + z = 2$. With $u = \frac12 (x + z)$ and $v = \frac12 (x - z)$ the conditions $x, z \ge 0$ and $xz \ge y^2$ read $v^2 + y^2 \le u^2$ with $u \ge 0$, so the cone (b) is the cone (a) turned by $45$ degrees.
:::

## Semidefinite programs

::: definition def:ipm-sdp (Semidefinite program)
Let $C, A_1, \dots, A_m \in \mathbb{S}^n$ and $b \in \mathbb{R}^m$, with $\langle X, Y \rangle = \operatorname{tr}(XY)$. A **semidefinite program** is the problem
$$ \text{minimize } \langle C, X \rangle \quad \text{subject to} \quad \langle A_i, X \rangle = b_i \ (i = 1, \dots, m) , \quad X \succeq 0 , $$ {#eq:ipm-sdp}
and its dual is
$$ \text{maximize } \langle b, y \rangle \quad \text{subject to} \quad S = C - \sum_{i=1}^m y_i A_i \succeq 0 . $$ {#eq:ipm-sdp-dual}
:::

::: lean def:ipm-sdp
:::

A linear program is the case of diagonal matrices. The dual form says that an affine function of $y$ takes values in $\mathbb{S}^n_+$, a linear matrix inequality.

::: theorem thm:ipm-sdp-duality (Duality for semidefinite programs) {lean="none: the second part needs strong duality for semidefinite programs, which Mathlib does not have"}
1. If $X$ is feasible for @eq:ipm-sdp and $y$ for @eq:ipm-sdp-dual, then $\langle C, X \rangle - \langle b, y \rangle = \langle X, S \rangle \ge 0$.
2. If both problems have strictly feasible points, with $X \succ 0$ and $S \succ 0$, then both have solutions and their values are equal.
:::

::: proof
1. $\langle b, y \rangle = \sum_i y_i \langle A_i, X \rangle$, so the difference is $\langle C - \sum_i y_i A_i, X \rangle = \operatorname{tr}(SX)$. With the square root of @thm:spec-square-root, $\operatorname{tr}(SX) = \operatorname{tr}(S^{1/2} X S^{1/2}) \ge 0$, since $S^{1/2} X S^{1/2}$ is positive semidefinite. 2. This is a case of the strong duality of conic programs under a condition of Slater's kind [@boyd2004, Section 5.9]; see also [@vandenberghe1996].
:::

Without strict feasibility the values can differ, or a value may not be attained, which never happens for linear programs. Two examples show the range of the class. The largest eigenvalue of $A \in \mathbb{S}^n$ is the value of "minimize $t$ subject to $tI - A \succeq 0$", whose dual is "maximize $\operatorname{tr}(AX)$ subject to $\operatorname{tr} X = 1$, $X \succeq 0$" (@exr:ipm-lambda-max-dual). The dual @eq:ldual-partition-dual of the partition problem of Chapter 4 is "maximize $-\sum_i \nu_i$ subject to $W + \operatorname{diag} \nu \succeq 0$". This is @eq:ipm-sdp-dual with $y = \nu$, $b = -e$, $C = W$ and $A_i = -e_i e_i^{\mathsf T}$, so its dual is
$$ \text{minimize } \langle W, X \rangle \quad \text{subject to} \quad X_{ii} = 1 \ (i = 1, \dots, n) , \quad X \succeq 0 . $$
For each $x \in \{ -1, 1 \}^n$ the matrix $X = x x^{\mathsf T}$ is feasible with $\langle W, X \rangle = \langle x, Wx \rangle$. So this program is the partition problem without the condition that $X$ has rank $1$. Both programs are strictly feasible, with $X = I$ and with a large $\nu$, and so the value of each is the $d^* \approx -95.45$ of Chapter 4. The theta number of L. Lovász, which bounds the Shannon capacity of a graph, is also the value of a semidefinite program [@lovasz1979a].

## Second-order cone programs

A **second-order cone program** minimizes a linear function subject to linear equations and constraints $\lVert A_i x + b_i \rVert \le \langle c_i, x \rangle + d_i$. Each such constraint puts an affine image of $x$ in a cone $\mathcal{Q}_{k}$. A linear program is the case $A_i = 0$, and a convex quadratic constraint can be written in this form. Least squares with an uncertain matrix is an example. Let the matrix $A$ be known up to an error $\Delta$ with $\lVert \Delta \rVert \le \rho$ in the spectral norm, and minimize the worst residual. For $Ax \ne b$ and $x \ne 0$,
$$ \max_{\lVert \Delta \rVert \le \rho} \lVert (A + \Delta) x - b \rVert = \lVert Ax - b \rVert + \rho \lVert x \rVert . $$
The triangle inequality gives "$\le$", and $\Delta = \rho \, u x^{\mathsf T} / \lVert x \rVert$ with $u = (Ax - b)/\lVert Ax - b \rVert$ gives equality. The problem is then "minimize $t_1 + \rho t_2$ subject to $\lVert Ax - b \rVert \le t_1$ and $\lVert x \rVert \le t_2$", a second-order cone program.

## Barriers for cones

The barrier of $\mathbb{R}^n_+$ is $-\sum_j \log x_j$. The other two cones have barriers of the same kind.

::: proposition prop:ipm-socp-barrier (Barriers of the two cones) {lean="none: Mathlib has no convexity result for the logarithm of the determinant"}
1. The function $\varphi(x, t) = -\log (t^2 - \lVert x \rVert^2)$ is convex on the interior of $\mathcal{Q}_n$, and $\varphi(sx, st) = \varphi(x, t) - 2 \log s$ for $s > 0$.
2. The function $\varphi(X) = -\log \det X$ is convex on the positive definite matrices, and $\varphi(sX) = \varphi(X) - n \log s$.
:::

::: proof
1. Write $t^2 - \lVert x \rVert^2 = t \, (t - \lVert x \rVert^2/t)$. The function $\lVert x \rVert^2/t$ is the perspective of $\lVert x \rVert^2$, which is convex by @prop:cvxf-perspective. So $t - \lVert x \rVert^2/t$ is concave and positive, and $-\log$ of it is convex by @prop:cvxf-composition, since $-\log$ is convex and decreasing. Add the convex $-\log t$. 2. The convexity is @exr:ipm-logdet-self-concordant. In both parts the scaling rule follows from $\det(sX) = s^n \det X$ and $(st)^2 - \lVert sx \rVert^2 = s^2 (t^2 - \lVert x \rVert^2)$.
:::

A barrier with $\varphi(s x) = \varphi(x) - \vartheta \log s$ has the parameter $\vartheta$: it is $n$ for $\mathbb{R}^n_+$, $2$ for $\mathcal{Q}_n$ and $n$ for $\mathbb{S}^n_+$. Differentiating at $s = 1$ gives $\langle \nabla \varphi(x), x \rangle = -\vartheta$. At a point $x^*(t)$ of the central path of a cone program, the optimality condition reads $t(c - A^{\mathsf T} y) = -\nabla \varphi(x)$ for some $y$. For the three cones, $-\nabla \varphi(x)$ lies in $K^*$: it is $X^{-1} e$, $X^{-1}$, or $2(-x, t)/(t^2 - \lVert x \rVert^2)$. So $y$ is dual feasible, and the gap is
$$ \langle x, c - A^{\mathsf T} y \rangle = -\frac{\langle x, \nabla \varphi(x) \rangle}{t} = \frac{\vartheta}{t} . $$
For a product of cones the parameters add, and $\vartheta$ plays the part of $m$ in @thm:ipm-central-path-gap. The three barriers are self-concordant, and the path-following methods carry over with the bound $O(\sqrt \vartheta \log(1/\varepsilon))$ on the number of Newton steps [@nesterov1994].

::: check chk:ipm-conic
Show that $\left[\begin{smallmatrix} t & -1 \\ -1 & t \end{smallmatrix}\right] \succeq 0$ exactly when $t \ge 1$, and so the largest eigenvalue of $A = \left[\begin{smallmatrix} 0 & 1 \\ 1 & 0 \end{smallmatrix}\right]$ is $1$. Find a matrix $X \succeq 0$ with $\operatorname{tr} X = 1$ and $\operatorname{tr}(AX) = 1$, and so a certificate of this value.
:::
