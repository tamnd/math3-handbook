---
title: Primal and dual together
---

The method of @sec:pfol-milestone works with the primal program only. Its dual point $y_i = 1/(t s_i)$ in @sec:pfol-opening came for free, and it was not exactly feasible. For [[conic-program|conic programs]] the dual point is exact, and it gives a certificate at every step.

From now on $K \subset \mathbb{R}^N$ is a proper cone (@def:cprg-proper-cone) and $\varphi$ is a $\nu$-log-homogeneous self-concordant barrier for $K$ (@def:scbr-log-homogeneous). So $\varphi(\tau x) = \varphi(x) - \nu \log \tau$. Then $\varphi$ is a $\nu$-barrier, and $\langle \varphi'(x), x \rangle = - \nu$ (@prop:scbr-homogeneous). The primal and dual programs (@def:cprg-conic-program) are
$$ \text{(P)} \ \min \{ \langle c, x \rangle : A x = b, \ x \in K \} , \qquad \text{(D)} \ \max \{ \langle b, y \rangle : s = c - A^* y \in K^* \} , $$
where the linear map $A$ is onto. We assume that both programs are strictly feasible: some $\hat x \in \operatorname{int} K$ has $A \hat x = b$, and some $\hat y$ has $\hat s = c - A^* \hat y \in \operatorname{int} K^*$.

::: lemma lem:pfol-dual-interior (The gradient points into the dual cone) {lean="none: self-concordant barriers are not in Mathlib"}
For every $x \in \operatorname{int} K$, $\varphi''(x)$ is positive definite and $- \varphi'(x) \in \operatorname{int} K^*$.
:::

::: proof
In the proof of @lem:pfol-distance (a), the boundedness of $Q$ served only to give the chord $x + J h$ an end on the boundary. A proper cone contains no line, so every chord has an end, and $\varphi''(x)$ is positive definite. Let $y \in K$. For $\tau > 0$ the point $x + \tau y$ lies in $\operatorname{int} K$, and @prop:scbr-semiboundedness gives $\tau \langle \varphi'(x), y \rangle \le \nu$. So $\langle - \varphi'(x), y \rangle \ge 0$, at every $x \in \operatorname{int} K$. Suppose $\langle \varphi'(x), y \rangle = 0$ with $y \ne 0$. The function $g(\tau) = \langle \varphi'(x + \tau y), y \rangle$ has $g(0) = 0$ and $g'(0) = \lVert y \rVert_x^2 > 0$, so $g(\tau) > 0$ for small $\tau > 0$. This contradicts what we proved above at $x + \tau y$. So $\langle - \varphi'(x), y \rangle > 0$ on the compact set of $y \in K$ with $\lvert y \rvert = 1$. Its minimum $\delta$ there is positive, and every $s$ with $\lvert s + \varphi'(x) \rvert < \delta$ lies in $K^*$.
:::

::: theorem thm:pfol-conic-path (The primal-dual central path) {lean="none: self-concordant barriers are not in Mathlib"}
For every $t > 0$ the function $t \langle c, x \rangle + \varphi(x)$ has a unique minimizer $x(t)$ on the set of $x \in \operatorname{int} K$ with $A x = b$. There is a unique $y(t)$ with
$$ t \, s(t) = - \varphi'(x(t)) , \qquad s(t) = c - A^* y(t) , $$ {#eq:pfol-conic-centrality}
and $s(t) \in \operatorname{int} K^*$. The [[duality-gap|duality gap]] is exactly
$$ \langle c, x(t) \rangle - \langle b, y(t) \rangle = \langle s(t), x(t) \rangle = \frac{\nu}{t} . $$
:::

::: proof
For feasible $x$ we have $\langle c, x \rangle = \langle \hat s, x \rangle + \langle b, \hat y \rangle$. Since $\hat s \in \operatorname{int} K^*$, compactness gives $\delta > 0$ with $\langle \hat s, x \rangle \ge \delta \lvert x \rvert$ on $K$. Write $x = \rho z$ with $\rho = \langle \hat s, x \rangle$. Then $z$ lies in the compact set $\{ z \in K : \langle \hat s, z \rangle = 1 \}$, where the convex function $\varphi$ is bounded below by an affine function, so by some constant $m$. Log-homogeneity gives
$$ t \langle c, x \rangle + \varphi(x) \ge t \rho - \nu \log \rho + m + t \langle b, \hat y \rangle . $$
The right side tends to $+\infty$ as $\rho \to 0$ and as $\rho \to \infty$, and $\varphi$ tends to $+\infty$ at the boundary of $K$. So the sublevel sets on the feasible set are compact, and a minimizer exists. It is unique, since $\varphi''$ is positive definite by @lem:pfol-dual-interior.

At the minimizer the gradient $t c + \varphi'(x(t))$ vanishes on the kernel of $A$, so it lies in the range of $A^*$. Since $A$ is onto, $A^*$ is one to one, and there is a unique $y(t)$ with $t c + \varphi'(x(t)) = t A^* y(t)$. This is @eq:pfol-conic-centrality, and $s(t) \in \operatorname{int} K^*$ by @lem:pfol-dual-interior. Finally $\langle c, x \rangle - \langle b, y \rangle = \langle c - A^* y, x \rangle = \langle s, x \rangle$ for feasible $x$, and $\langle s(t), x(t) \rangle = - \langle \varphi'(x(t)), x(t) \rangle / t = \nu / t$.
:::

The curve $t \mapsto (x(t), y(t), s(t))$ is the **central path of a conic program**. For $K = \mathbb{R}^n_+$ with $\varphi(x) = - \sum_i \log x_i$, @eq:pfol-conic-centrality says $x_i(t) s_i(t) = 1/t$ for each $i$. For $K = \mathbb{S}^n_+$ with $\varphi(X) = - \log \det X$ it says $X(t) S(t) = I/t$. In both cases $\nu = n$. A method that follows this path knows the exact gap $\nu/t$ at its points, and near the path it has a feasible dual point.

::: example ex:pfol-sdp-path (A semidefinite path)
Maximize $2 x_{12}$ over the matrices $X \in \mathbb{S}^2_+$ with $x_{11} = x_{22} = 1$. In the form (P), $C = - \left( \begin{smallmatrix} 0 & 1 \\ 1 & 0 \end{smallmatrix} \right)$ and $S = C - \operatorname{Diag}(y)$. Write $x = x_{12}$. The off-diagonal entry of $S = X^{-1}/t$ gives $x = t (1 - x^2)$, so
$$ x(t) = \frac{\sqrt{1 + 4 t^2} - 1}{2 t} , \qquad S(t) = \begin{pmatrix} 1/x & -1 \\ -1 & 1/x \end{pmatrix} , $$
and $\langle S, X \rangle = 2/x - 2x = 2/t$. As $t \to \infty$, $X(t)$ tends to the matrix $X^*$ of ones and $S(t)$ to $S^* = \left( \begin{smallmatrix} 1 & -1 \\ -1 & 1 \end{smallmatrix} \right)$. Both have rank $1$, and $X^* + S^* = 2I$. So the limit is a [[strict-complementarity|strictly complementary]] pair: $X^* S^* = 0$, as complementary slackness requires (@prop:cdfr-slackness), and $X^* + S^*$ is positive definite.
:::

## The limit of the path

For linear and [[semidefinite-program|semidefinite programs]] the path has a limit point that is better than an arbitrary solution. Write $\preceq$ for the order of $\mathbb{S}^n$, and treat a vector $x \ge 0$ as the diagonal matrix with entries $x_i$.

::: theorem thm:pfol-limit (The limit of the central path) {lean="none: the central path is not in Mathlib"}
Let (P) be a linear program in standard form or a semidefinite program, both strictly feasible, with $\nu = n$. (a) The path is bounded for $t \ge 1$. Every limit point $(X^*, S^*)$ as $t \to \infty$ is a pair of optimal solutions with $X' \preceq n X^*$ and $S' \preceq n S^*$ for all optimal $X'$ and $S'$. So $X^*$ has the largest rank among optimal solutions, and the pair is strictly complementary when some optimal pair is. (b) For a linear program the path converges. Let $B$ be the set of $i$ with $x'_i > 0$ for some optimal $x'$. Then $x^*$ is the unique maximizer of $\prod_{i \in B} x_i$ on the optimal face, and $s^*$ has the same property for the dual.
:::

::: proof
(a) For feasible $X'$ and $S'$, $X(t) - X'$ lies in the kernel of $A$ and $S(t) - S'$ in the range of $A^*$. These spaces are orthogonal, so $\langle X(t) - X', S(t) - S' \rangle = 0$, that is,
$$ \langle X', S(t) \rangle + \langle X(t), S' \rangle = \frac{n}{t} + \langle X', S' \rangle . $$ {#eq:pfol-orthogonal}
With $X' = \hat X$ and $S' = \hat S$, the term $\langle X(t), \hat S \rangle$ is bounded, and $\langle X, \hat S \rangle \ge \delta \lvert X \rvert$ on $K$ bounds $X(t)$. The same argument bounds $S(t)$. A limit point is feasible with $\langle X^*, S^* \rangle = 0$, so both parts are optimal by weak duality (@prop:cprg-weak-duality). Now let $X'$ and $S'$ be optimal. Both programs are strictly feasible, so their optimal values agree (@thm:cdfr-conic-duality) and $\langle X', S' \rangle = 0$. Both terms on the left of @eq:pfol-orthogonal are nonnegative. Since $S(t) = X(t)^{-1}/t$, this gives $\operatorname{tr} \big( X(t)^{-1/2} X' X(t)^{-1/2} \big) \le n$. A positive semidefinite matrix is at most its trace times $I$, so $X' \preceq n X(t)$, and in the limit $X' \preceq n X^*$. If $X^* v = 0$, then $v^{\mathsf{T}} X' v = 0$ and $X' v = 0$. So the kernel of $X^*$ lies in that of $X'$. The bound for $S'$ is symmetric. If $X' + S'$ is positive definite, so is $X^* + S^* \succeq (X' + S')/n$.

(b) By (a) and the theorem of Goldman and Tucker (@thm:lpcx-goldman-tucker), each limit point has $x^*_i > 0$ exactly for $i \in B$ and $s^*_i > 0$ exactly for $i \notin B$. Fix a limit point $(x^*, s^*)$ along $t_k \to \infty$, and let $x'$ be optimal. Put $S' = s^*$ in @eq:pfol-orthogonal and multiply by $t$. Since $t x_i(t) s_i(t) = 1$,
$$ \sum_i \frac{x'_i}{x_i(t)} + \sum_i \frac{s^*_i}{s_i(t)} = n . $$
As $t = t_k \to \infty$, the second sum tends to $n - \lvert B \rvert$, and $x'_i = 0$ for $i \notin B$. So $\sum_{i \in B} x'_i / x^*_i = \lvert B \rvert$. By the inequality of the arithmetic and geometric means, $\prod_{i \in B} x'_i / x^*_i \le 1$, with equality only if $x'_B = x^*_B$. So $x^*$ is the unique maximizer, and every limit point has the same $x^*$. Since the path is bounded, it converges. The dual part is symmetric.
:::

So the path of a linear program ends at the analytic centre of the optimal face, for the logarithmic barrier of the coordinates in $B$. For the program of the volume the dual prices $p = (2 - 3 \tau, \tau, 1 + 2 \tau)$, $0 \le \tau \le 2/3$, form the optimal face (@ex:lpcx-volume-program). The maximizer of $(2 - 3\tau) \tau (1 + 2\tau)$ solves $9 \tau^2 - \tau - 1 = 0$, so $\tau = (1 + \sqrt{37})/18$ and $p = (0.8195, 0.3935, 1.7870)$. The program of this chapter finds these numbers at $t = 10^7$. @fig:pfol-elliptope shows a path that ends at a matrix of rank $2$.

::: figure fig:pfol-elliptope {fig=c17-pfol-elliptope width=0.85}
The central path of $\min \{ 2 a + 2 b + 4 c \}$ over the correlation matrices with entries $a$, $b$, $c$ above the diagonal. It runs inside the body, so it is dashed, from the analytic centre $I$ at the origin to the unique solution $(-1/4, -1/4, -7/8)$, a matrix of rank $2$ on the boundary.
:::

Strictly feasible points need not be known. Ye, Todd and Mizuno place a linear program and its dual inside one larger self-dual program [@yetoddmizuno1994]. Their method needs no assumption about feasible or interior points, and it detects infeasibility of at least one of the two programs when there is no solution. @exr:pfol-embedding works out a small case.

::: check chk:pfol-primal-dual
(a) For $K = \mathbb{R}^n_+$, compute $- \varphi'(x)$ and check @lem:pfol-dual-interior directly. (b) In @ex:pfol-sdp-path compute $x(1)$ and the gap at $t = 1$. (c) Why does @thm:pfol-limit (b) need the theorem of Goldman and Tucker, and not only part (a)?
:::
