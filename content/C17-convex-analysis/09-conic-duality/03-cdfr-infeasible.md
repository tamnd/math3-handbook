---
title: No solution, strongly or weakly
---

The matrix
$$ \begin{bmatrix} 0 & 1 \\ 1 & y \end{bmatrix} $$
is never positive semidefinite, since it has a zero on the diagonal and a nonzero entry in the same row. But its eigenvalues are $\big( y \pm \sqrt{y^2 + 4} \big)/2$, and the negative one is $-2/\big( y + \sqrt{y^2 + 4} \big)$. This goes to $0$ as $y \to \infty$. So the distance of the matrix to $\mathbb{S}^2_+$ goes to $0$, and the line of these matrices comes as close to the cone as we like without meeting it (@fig:cdfr-weak). No certificate can show that a program has no feasible point if a small change of the data gives one. This section separates the two cases.

::: figure fig:cdfr-weak {fig=c17-cdfr-weak width=0.6}
The plane of the matrices $\left[\begin{smallmatrix} a & 1 \\ 1 & c \end{smallmatrix}\right]$. The cone $\mathbb{S}^2_+$ meets it in the shaded region $a c \ge 1$, $a > 0$. The line $a = 0$ of the matrices of the opening paragraph, with $c = y$, does not meet the region, but its distance to it goes to $0$.
:::

::: theorem thm:cdfr-alternative (Conic Farkas lemma) {lean="none: Mathlib has ProperCone.hyperplane_separation' but no form with the closure of the image"}
Let $K \subseteq E$ be a closed convex cone, $A \colon E \to F$ linear and $b \in F$. Consider the systems
$$ \text{(I)} \ \ A x = b , \ x \in K ; \qquad \text{(II)} \ \ A^* y \in K^* , \ \langle b, y \rangle < 0 . $$

1. At most one of (I) and (II) has a solution.
2. (II) has no solution if and only if $b \in \operatorname{cl} A(K)$.
3. If $A(K)$ is closed, exactly one of (I) and (II) has a solution.
:::

::: proof
1. If $x$ solves (I) and $A^* y \in K^*$, then $\langle b, y \rangle = \langle x, A^* y \rangle \ge 0$.
2. By @thm:csep-farkas, $b \in \operatorname{cl} A(K)$ if and only if $\langle b, y \rangle \ge 0$ for each $y$ with $A^* y \in K^*$. This says that (II) has no solution.
3. If $A(K)$ is closed and (II) has no solution, then $b \in A(K)$ by part 2, so (I) has a solution. With part 1 this gives exactly one.
:::

Closedness is used only in part 3. @ex:csep-image-not-closed gives a Lorentz cone and a map with $b \in \operatorname{cl} A(K) \setminus A(K)$, so that neither system has a solution.

::: lemma lem:cdfr-distance (Distance and closure) {lean="none: Mathlib has no statement on the distance of an affine subspace to a cone"}
Let $V = \{ x : A x = b \}$ be nonempty. Then $\inf \{ \lVert v - k \rVert : v \in V , \ k \in K \} = 0$ if and only if $b \in \operatorname{cl} A(K)$.
:::

::: proof
If $v_j - k_j \to 0$ with $v_j \in V$ and $k_j \in K$, then $A k_j = b - A(v_j - k_j) \to b$. Conversely, let $A k_j \to b$ with $k_j \in K$. The map $A$ is a bijection from $(\ker A)^\perp$ onto $\operatorname{range} A$. Let $A^+$ be its inverse, a linear map with $\lVert A^+ u \rVert \le \gamma \lVert u \rVert$ for some $\gamma$. Since $V \ne \emptyset$, $b \in \operatorname{range} A$. Then $v_j = k_j + A^+ (b - A k_j)$ lies in $V$, and $\lVert v_j - k_j \rVert \le \gamma \lVert b - A k_j \rVert \to 0$.
:::

We write $\operatorname{dist}(V, K)$ for this infimum, with $\operatorname{dist}(\emptyset, K) = +\infty$.

::: definition def:cdfr-weak-infeasibility (Weak and strong infeasibility) {lean="none: Mathlib has no conic programs"}
Let the system (I) have no solution. It is **weakly infeasible** if $\operatorname{dist}(V, K) = 0$, and *strongly infeasible* if $\operatorname{dist}(V, K) > 0$, where $V = \{ x : A x = b \}$ may be empty. The program (P) has the same name as its system (I). The program (D) is weakly or strongly infeasible when $(c + \operatorname{range} A^*) \cap K^* = \emptyset$ and $\operatorname{dist}(c + \operatorname{range} A^*, K^*)$ is $0$ or positive.
:::

If $V = \emptyset$, then $b \notin \operatorname{range} A$, and $\operatorname{range} A$ is closed and contains $A(K)$. With @lem:cdfr-distance, (I) is strongly infeasible exactly when $b \notin \operatorname{cl} A(K)$, and weakly infeasible exactly when $b \in \operatorname{cl} A(K) \setminus A(K)$. So weak infeasibility needs an image that is not closed.

::: corollary cor:cdfr-certificate (Certificates of strong infeasibility) {lean="none: Mathlib has no conic programs"}
1. The system (I) is strongly infeasible if and only if (II) has a solution $y$. Then $A^* y \ne 0$ or $V = \emptyset$, and $\operatorname{dist}(V, K) \ge -\langle b, y \rangle / \lVert A^* y \rVert$ when $A^* y \ne 0$.
2. The program (D) is strongly infeasible if and only if some $x \in K$ has $A x = 0$ and $\langle c, x \rangle < 0$.
:::

::: proof
1. The equivalence follows from part 2 of @thm:cdfr-alternative and the remark above. Let $y$ solve (II). If $v \in V$, then $\langle v, A^* y \rangle = \langle b, y \rangle < 0$, so $A^* y \ne 0$. For $v \in V$ and $k \in K$, $\langle v - k, A^* y \rangle = \langle b, y \rangle - \langle k, A^* y \rangle \le \langle b, y \rangle$. By the Cauchy-Schwarz inequality, $\lVert v - k \rVert \, \lVert A^* y \rVert \ge -\langle b, y \rangle$.
2. Let $N = \ker A = (\operatorname{range} A^*)^\perp$, and let $P_N \colon E \to N$ be the orthogonal projection. Then $c + \operatorname{range} A^* = \{ s : P_N s = P_N c \}$. So (D) is the system (I) for the cone $K^*$, the map $P_N$ and the point $P_N c$. The adjoint of $P_N$ is the inclusion of $N$ in $E$, and $K^{**} = K$. So (II) for this system asks for $x \in N \cap K$ with $\langle P_N c, x \rangle = \langle c, x \rangle < 0$. Part 1 gives the claim.
:::

::: example ex:cdfr-weak (A weakly infeasible system)
The matrices of the opening paragraph are $C - y A_1$ with $C = E_{12} + E_{21}$ and $A_1 = -E_{22}$, so this is the constraint of (D). We saw that it is infeasible with distance $0$, so it is weakly infeasible. Part 2 of @cor:cdfr-certificate agrees: a certificate would be $X \succeq 0$ with $X_{22} = 0$ and $2 X_{12} < 0$, and $X_{22} = 0$ forces $X_{12} = 0$.
:::

The program (P) is of one of four kinds. It is F if it has feasible points and $p$ is finite, and U if it has feasible points and $p = -\infty$. It is W if it is weakly infeasible, and S if it is strongly infeasible. The program (D) has the same four kinds, with U for $d = +\infty$.

::: proposition prop:cdfr-kinds (The kinds of a pair) {lean="none: Mathlib has no conic programs"}
Of the $16$ pairs of kinds of (P) and (D), the five pairs (F, U), (U, F), (U, U), (S, F) and (F, S) never occur. Each of the other $11$ pairs occurs for some closed convex cone.
:::

::: proof
If both sides are feasible, then $p \ge d$ by weak duality, so $p$ and $d$ are finite. This excludes (F, U), (U, F) and (U, U). Let (P) be strongly infeasible, with a solution $y'$ of (II), and let $y_0$ be feasible for (D). Then $c - A^*(y_0 - t y') = (c - A^* y_0) + t A^* y' \in K^*$ for $t \ge 0$, and $\langle b, y_0 - t y' \rangle \to +\infty$. So (D) is of kind U, which excludes (S, F). In the same way, a point $x'$ of part 2 of @cor:cdfr-certificate and a feasible $x_0$ give the feasible points $x_0 + t x'$ with values that go to $-\infty$. This excludes (F, S).

For the $11$ other pairs we give examples. Take first $K = \mathbb{R}_+$ and $E = F = \mathbb{R}$.

1. $A = 1$, $b = 1$, $c = 1$ gives (F, F), with $p = d = 1$.
2. $A = 0$, $b = 1$: then $V = \emptyset$. With $c = -1$, (D) asks $-1 \ge 0$, so it is strongly infeasible, and the pair is (S, S). With $c = 1$ each $y$ is feasible, and the pair is (S, U).
3. $A = 0$, $b = 0$, $c = -1$ gives (U, S).

Now let $K = \mathbb{L}^3 = \{ x \in \mathbb{R}^3 : x_3 \ge (x_1^2 + x_2^2)^{1/2} \}$, which is self-dual.

4. Let $A x = (x_3 - x_1, x_2)$ and $b = (0, 1)$. By @ex:csep-image-not-closed, $b \in \operatorname{cl} A(K) \setminus A(K)$, so (P) is weakly infeasible. Here $c - A^* y = c + (y_1, -y_2, -y_1)$. For $c = 0$, this lies in $K$ only if $y_1 \le 0$ and $y_1^2 \ge y_1^2 + y_2^2$, so $y_2 = 0$ and $d = 0$: the pair is (W, F). For $c = e_3$, the condition is $1 - 2 y_1 \ge y_2^2$, and $y_1 \to -\infty$ gives $d = +\infty$: the pair is (W, U).
5. Let $F = \mathbb{R}$, $A x = -x_2 - x_3$ and $c = e_1$. Then $c - A^* y = (1, y, y)$, which is never in $K$. Its distance to the point $(1, y, (1 + y^2)^{1/2})$ of $K$ goes to $0$, so (D) is weakly infeasible. For $b = 0$, a feasible $x$ has $x_3 = -x_2$, so $x_3 \ge (x_1^2 + x_3^2)^{1/2}$ forces $x_1 = 0$, and $p = 0$: the pair is (F, W). For $b = -1$, the points with $x_2 = 1 - x_3$ and $2 x_3 - 1 \ge x_1^2$ are feasible, so $p = -\infty$: the pair is (U, W).
6. For two pairs on cones $K_1$ and $K_2$, take $K_1 \times K_2$, $A = A_1 \times A_2$, $b = (b_1, b_2)$ and $c = (c_1, c_2)$. The square of the distance of $V_1 \times V_2$ to $K_1 \times K_2$ is the sum of the squares of the two distances. So the kind of the product is S if one factor is S, otherwise W if one is W, otherwise U if one is U, and F otherwise. The same holds for (D). The products of the pairs (W, F) and (F, W), (W, F) and (U, S), and (F, W) and (S, U) give (W, W), (W, S) and (S, W).
:::

The table collects the result. The rows are the kinds of (P), the columns the kinds of (D), and a number refers to an example in the proof.

| (P), (D) | F | U | W | S |
|---|---|---|---|---|
| F | 1 | no | 5 | no |
| U | no | no | 5 | 3 |
| W | 4 | 4 | 6 | 6 |
| S | no | 2 | 6 | 2 |

::: check chk:cdfr-infeasible
1. Compute the distance of $\left[\begin{smallmatrix} 0 & 1 \\ 1 & 3 \end{smallmatrix}\right]$ to $\mathbb{S}^2_+$ in the norm $\lVert X \rVert = \langle X, X \rangle^{1/2}$.
2. Give a solution of (II) for the system $x \in \mathbb{R}^2_+$, $x_1 + x_2 = -1$, and the bound of @cor:cdfr-certificate.
3. In example 4 with $c = 0$, which $y$ are the solutions of (D)?
:::
