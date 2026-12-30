---
title: The conic duality theorem
---

For $K = \mathbb{R}^n_+$ the pair @eq:cprg-pair is a linear program in standard form and its dual. There, feasibility of both sides is enough for equal values. For a general cone we need more: a feasible point in the [[relative-interior|relative interior]] of the cone. A cone with an interior point has $\operatorname{ri} K = \operatorname{int} K$, and the condition is the [[slater-condition|Slater condition]]. But a cone such as $\mathbb{R}^2_+ \times \{ 0 \}$ has no interior and still has a relative interior.

::: theorem thm:cdfr-conic-duality (Conic duality theorem) {lean="none: Mathlib has no relative interior of a convex cone and no conic programs"}
Let $K \subseteq E$ be a closed convex cone, and let $A$, $b$, $c$ and (P), (D) be as in @eq:cprg-pair.

1. If (P) has a feasible point in $\operatorname{ri} K$, then $p = d$. If $p$ is finite, then (D) has a solution. If $p = -\infty$, then (D) has no feasible point.
2. If some $y$ has $c - A^* y \in \operatorname{ri} K^*$, then $p = d$. If $d$ is finite, then (P) has a solution. If $d = +\infty$, then (P) has no feasible point.
:::

The cone $K$ need not be pointed or have interior points, and $A$ need not be onto. This is the **conic duality theorem**.

::: proof
Part 1. Let $V = \{ x : A x = b \}$, and let $f = \langle c, \cdot \rangle + \iota_K$ and $g = \iota_V$. These are proper convex functions on $E$, and $p = \inf (f + g)$. The function $g$ is polyhedral, since $V$ is given by finitely many linear equations. Also $\operatorname{dom} f = K$, so a point of $V \cap \operatorname{ri} K$ is a point of $\operatorname{ri} \operatorname{dom} f \cap \operatorname{dom} g$. By part 2 of @prop:frdl-relative-interior,
$$ p = \max_u \big( -f^*(u) - g^*(-u) \big) . $$
We compute both conjugates. Since $K$ is a cone, $f^*(u) = \sup_{x \in K} \langle u - c, x \rangle$ is $0$ if $c - u \in K^*$ and $+\infty$ otherwise. Fix $x_0 \in V$. Then $V = x_0 + \ker A$, so $g^*(-u) = -\langle u, x_0 \rangle + \sup_{h \in \ker A} \langle -u, h \rangle$. This is $-\langle u, x_0 \rangle$ if $u \in (\ker A)^\perp = \operatorname{range} A^*$, and $+\infty$ otherwise. For $u = A^* y$ we have $\langle u, x_0 \rangle = \langle y, A x_0 \rangle = \langle b, y \rangle$. So $-f^*(u) - g^*(-u)$ is $\langle b, y \rangle$ when $u = A^* y$ with $c - A^* y \in K^*$, and $-\infty$ for all other $u$. The supremum over $u$ is therefore $d$, and $p = d$. If $p$ is finite, the maximum is attained at some $u = A^* y$, and this $y$ solves (D). If $p = -\infty$, each $u$ gives $-\infty$, so no $y$ is feasible for (D).

Part 2. We write (D) in the form (P). Let $E' = E \times F$, $K' = K^* \times F$, $A'(s, y) = s + A^* y$, $b' = c$ and $c' = (0, -b)$. Then (D) is $-\inf \{ \langle c', x' \rangle : A' x' = b', \ x' \in K' \}$, so this program (P$'$) has the value $p' = -d$. The adjoint is $A'^* x = (x, A x)$, and $(K')^* = K^{**} \times \{ 0 \} = K \times \{ 0 \}$, since $K$ is closed (@prop:cvxs-bidual-cone). So the dual (D$'$) asks for $x$ with $(-x, -b - A x) \in K \times \{ 0 \}$, and it maximizes $\langle c, x \rangle$. With $w = -x$ this is $\sup \{ -\langle c, w \rangle : w \in K, \ A w = b \} = -p$. The point $(c - A^* y, y)$ is feasible for (P$'$) and lies in $\operatorname{ri} K' = \operatorname{ri} K^* \times F$. Part 1 gives $-d = -p$. If $d$ is finite, (D$'$) has a solution, which gives a solution of (P). If $d = +\infty$, then $p' = -\infty$, so (D$'$) and (P) have no feasible points.
:::

::: proposition prop:cdfr-slackness (Complementary slackness) {lean="none: Mathlib has no conic programs; the Lean exercise of this chapter proves the inequality"}
Let $x$ be feasible for (P), and let $y$ be feasible for (D).

1. $\langle c, x \rangle - \langle b, y \rangle = \langle c - A^* y, x \rangle \ge 0$. If $\langle c - A^* y, x \rangle = 0$, then $x$ solves (P), $y$ solves (D), and $p = d$.
2. If $p = d$ is finite, $x$ solves (P) and $y$ solves (D), then $\langle c - A^* y, x \rangle = 0$.
3. For $K = \mathbb{S}^n_+$ and $X, S \succeq 0$, $\langle S, X \rangle = 0$ if and only if $S X = 0$.
:::

::: proof
Part 1 is @prop:cprg-weak-duality: if the gap of one pair is $0$, then $\langle c, x' \rangle \ge \langle b, y \rangle = \langle c, x \rangle$ for each feasible $x'$, and the same for (D). For part 2, $\langle c - A^* y, x \rangle = p - d = 0$. For part 3, write $X = \sum_i \lambda_i v_i v_i^{\mathsf T}$ with $\lambda_i \ge 0$ and orthonormal $v_i$ (@thm:spectral-real). Then $\langle S, X \rangle = \sum_i \lambda_i v_i^{\mathsf T} S v_i$, and each term is $\ge 0$. If the sum is $0$, then $v_i^{\mathsf T} S v_i = 0$ when $\lambda_i > 0$. For such $v = v_i$ and each $w$ and $t \in \mathbb{R}$, $0 \le (v + t w)^{\mathsf T} S (v + t w) = 2 t \, w^{\mathsf T} S v + t^2 w^{\mathsf T} S w$, so $w^{\mathsf T} S v = 0$. So $S v_i = 0$ for these $i$, and $S X = \sum_i \lambda_i S v_i v_i^{\mathsf T} = 0$. Conversely, $S X = 0$ gives $\operatorname{tr}(S X) = 0$.
:::

Part 2 needs both values attained and equal. In the opening, $X = E_{33}$ and $y = 0$ are solutions, but $\langle M(0), E_{33} \rangle = 1$.

::: example ex:cdfr-not-attained (A value that is not attained)
Maximize $-y_1$ subject to
$$ \begin{bmatrix} y_1 & 1 \\ 1 & y_2 \end{bmatrix} \succeq 0 . $$
This is (D) with $C = E_{12} + E_{21}$, $A_1 = -E_{11}$, $A_2 = -E_{22}$ and $b = (-1, 0)$. The matrix is positive semidefinite if and only if $y_1 > 0$ and $y_1 y_2 \ge 1$. So $d = 0$, and it is not attained. The point $y = (1, 2)$ gives a positive definite matrix, so part 2 of @thm:cdfr-conic-duality applies. It says that $p = 0$ and that (P) has a solution. Indeed (P) is $\inf \{ 2 X_{12} : X_{11} = 1 , \ X_{22} = 0 , \ X \succeq 0 \}$. Its only feasible point is $E_{11}$, with the value $0$. The strict point is on the side whose value is not attained. Each feasible $X$ is singular, so (P) has no strict point.
:::

::: check chk:cdfr-duality
1. For $K = \mathbb{R}^n_+$, what is $\operatorname{ri} K$? Which strict point does part 1 of @thm:cdfr-conic-duality ask for?
2. In @ex:cdfr-not-attained, give a feasible $y$ with $-y_1 = -\frac{1}{100}$.
3. Why does neither part of @thm:cdfr-conic-duality apply to the program of @sec:cdfr-opening?
:::
