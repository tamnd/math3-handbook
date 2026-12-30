---
title: Facial reduction
---

In @sec:cdfr-opening the constraint $X_{22} = 0$ of (P) is $\langle A_2, X \rangle = 0$ with $-A_2 = E_{22} \succeq 0$. The matrix $E_{22}$ is a combination of the constraint matrices, it lies in the dual cone, and its inner product with each feasible $X$ is fixed at $0$. So it exposes a face that contains all feasible points. This section shows that such a vector exists whenever no feasible point lies in $\operatorname{ri} K$.

::: theorem thm:cdfr-facial-reduction (Theorem of Borwein and Wolkowicz) {lean="none: Mathlib has no conic programs and no relative interior of a cone"}
Let $K \subseteq E$ be a closed convex cone, and let the system $A x = b$, $x \in K$ have a solution. Then exactly one of these holds.

1. The system has a solution in $\operatorname{ri} K$.
2. Some $y \in F$ has $z = A^* y \in K^*$, $z \notin K^\perp$ and $\langle b, y \rangle = 0$.

In case 2, all solutions lie in the face $K \cap z^\perp$, and $K \cap z^\perp \ne K$.
:::

::: proof
For each solution $x$, $\langle z, x \rangle = \langle y, A x \rangle = \langle b, y \rangle = 0$, so the solutions lie in the face $K \cap z^\perp$. Since $z \notin K^\perp$, some point of $K$ is not in $z^\perp$. If a solution lay in $\operatorname{ri} K$, part 2 of @lem:cdfr-face-facts with $D = K$ would give $K \subseteq z^\perp$. So 1 and 2 do not both hold.

Let no solution lie in $\operatorname{ri} K$, let $x_0$ be a solution, and fix $f \in \operatorname{ri} K$. For $x' \in K$ and $t > 0$, the point $x' + t f$ lies in $\operatorname{ri} K$, by the segment principle (@lem:cvxs-segment) in $\operatorname{span} K$. Consider the program
$$ \inf \{ -t : A x' + t A f = b , \ (x', t) \in K \times \mathbb{R} \} . $$
A feasible point with $t > 0$ would give the solution $x' + t f \in \operatorname{ri} K$. So $t \le 0$ on the feasible set, and $(x_0, 0)$ shows that the value is $0$. The point $(x_0 + f, -1)$ is feasible and lies in $\operatorname{ri}(K \times \mathbb{R}) = \operatorname{ri} K \times \mathbb{R}$. By part 1 of @thm:cdfr-conic-duality the dual has a solution $w$ with $\langle b, w \rangle = 0$. The adjoint of $(x', t) \mapsto A x' + t A f$ is $w \mapsto (A^* w, \langle f, A^* w \rangle)$, and the dual cone of $K \times \mathbb{R}$ is $K^* \times \{ 0 \}$. So dual feasibility says $-A^* w \in K^*$ and $-1 - \langle f, A^* w \rangle = 0$. Then $y = -w$ gives $z = A^* y \in K^*$, $\langle f, z \rangle = 1$, so $z \notin K^\perp$, and $\langle b, y \rangle = 0$.
:::

Such a $z$ is an exposing vector for the system. Now repeat. Let $F_0 = K$. If the system has no solution in $\operatorname{ri} F_i$, apply @thm:cdfr-facial-reduction to the cone $F_i$, which is closed by @lem:cdfr-face-facts. It gives $y_{i+1}$ with $z_{i+1} = A^* y_{i+1} \in F_i^*$, $z_{i+1} \notin F_i^\perp$ and $\langle b, y_{i+1} \rangle = 0$, and we put $F_{i+1} = F_i \cap z_{i+1}^\perp$. This is **facial reduction**. Each $F_i$ is a face of $K$, by part 1 of @lem:cdfr-face-facts. Each $F_{i+1}$ is a face of $F_i$ other than $F_i$, so it has smaller dimension, by part 3 of @lem:cdfr-face-facts. All solutions lie in each $F_i$.

So the process stops, at a face $F_k$ that contains all solutions and has a solution in its relative interior. By @prop:cdfr-minimal-face, $F_k$ is the minimal face $F_{\min}$ of the feasible set. The faces $F_0 \supsetneq F_1 \supsetneq \dots \supsetneq F_k$ form a chain (@fig:cdfr-reduction), so $k$ is less than the largest number of faces in a chain of nonempty faces of $K$. For $\mathbb{S}^n_+$, @thm:cdfr-faces-psd turns a chain of faces into a chain of subspaces of $\mathbb{R}^n$, which has at most $n + 1$ members. So $k \le n$, and $k \le n - 1$ if $F_{\min} \ne \{ 0 \}$, since then the chain ends at a subspace of dimension at least $1$. For a polyhedral cone a single step is enough (@exr:cdfr-polyhedral-nice).

::: corollary cor:cdfr-reduced-dual (The reduced dual) {lean="none: Mathlib has no conic programs"}
Let (P) be feasible, let $F_{\min}$ be the minimal face of its feasible set, and let
$$ d_F = \sup \{ \langle b, y \rangle : c - A^* y \in F_{\min}^* \} . $$
Then $d \le d_F = p$. If $p$ is finite, the supremum $d_F$ is attained. If $p = -\infty$, no $y$ has $c - A^* y \in F_{\min}^*$.
:::

::: proof
The program (P) with $F_{\min}$ in place of $K$ has the same feasible set and the value $p$. Its feasible set meets $\operatorname{ri} F_{\min}$ by @prop:cdfr-minimal-face, and $F_{\min}$ is a closed convex cone. Part 1 of @thm:cdfr-conic-duality gives the claims on $d_F$. Since $F_{\min} \subseteq K$, $K^* \subseteq F_{\min}^*$, and so $d \le d_F$.
:::

::: definition def:cdfr-singularity-degree (Singularity degree) {lean="none: Mathlib has no conic programs"}
Let the system $A x = b$, $x \in K$ have a solution. The **singularity degree** of the system is the least number $k$ of steps of facial reduction, over all choices of the vectors $y_1, \dots, y_k$, after which $F_k$ has a solution in its relative interior.
:::

The singularity degree is $0$ if and only if the system has a solution in $\operatorname{ri} K$. Drusvyatskiy and Wolkowicz use the same definition [@drusvyatskiywolkowicz2017, Definition 4.2.1].

::: example ex:cdfr-opening-reduced (The opening in one step)
For (P) of @sec:cdfr-opening take $y = (0, -1)$. Then $z = A^* y = -A_2 = E_{22} \succeq 0$ and $\langle b, y \rangle = 0$. So $F_1 = \mathbb{S}^3_+ \cap E_{22}^\perp = \mathcal{F}$. The feasible set is the set of matrices $\left[\begin{smallmatrix} a & 0 & e \\ 0 & 0 & 0 \\ e & 0 & 1 \end{smallmatrix}\right]$ with $a \ge e^2$, and $a = 1$, $e = 0$ gives a point of $\operatorname{ri} \mathcal{F}$. So one step reaches $F_{\min} = \mathcal{F}$, and the singularity degree is $1$. By @prop:cdfr-psd-nice with $Q = [e_1 \ e_3]$, $\mathcal{F}^*$ is the set of $S$ whose submatrix in the rows and columns $1$ and $3$ is positive semidefinite. For $M(y)$ this submatrix is $\operatorname{diag}(0, 1 + y_1)$. So $d_F = \sup \{ -y_1 : y_1 \ge -1 \} = 1 = p$, attained at $y = (-1, 0)$.
:::

::: example ex:cdfr-two-steps (Two steps)
In $\mathbb{S}^3$ take the constraints $X_{11} = 0$ and $X_{33} - 2 X_{12} = 0$, with $A_1 = E_{11}$, $A_2 = E_{33} - E_{12} - E_{21}$ and $b = 0$. The first constraint gives $X_{12} = X_{13} = 0$, then $X_{33} = 0$ and $X_{23} = 0$. So the solutions are the matrices $t E_{22}$ with $t \ge 0$. The first step uses $y_1 = (1, 0)$ and $z_1 = E_{11}$, so $F_1 = \{ X \succeq 0 : X e_1 = 0 \}$. In $F_1$ all solutions have $X_{33} = 0$, so none lies in $\operatorname{ri} F_1$. The second step uses $y_2 = (0, 1)$ and $z_2 = A_2$. Its submatrix in the rows and columns $2$ and $3$ is $\operatorname{diag}(0, 1) \succeq 0$, so $z_2 \in F_1^*$ by @prop:cdfr-psd-nice, and $\langle z_2, E_{33} \rangle = 1$. Then $F_2 = \{ t E_{22} : t \ge 0 \}$, and $E_{22}$ lies in its relative interior. One step is not enough: $z = y_1 E_{11} + y_2 A_2 \succeq 0$ has the entry $0$ at $(2, 2)$, so $y_2 = 0$, and $z = y_1 E_{11}$ gives only $F_1$. So the singularity degree is $2$.
:::

Facial reduction applies to matrix completion. Given some entries of a matrix, we look for $X \succeq 0$ with these entries. The constraints are $X_{ij} = a_{ij}$ for the given pairs, so $\operatorname{range} A^*$ is the set of symmetric matrices that vanish off the given pairs.

::: example ex:cdfr-completion (A completion on a path)
Let the entries of $X \in \mathbb{S}^4$ on the diagonal be $1$, and let $X_{12} = 1$, $X_{23} = \frac12$ and $X_{34} = 1$. The matrix
$$ Z = (e_1 - e_2)(e_1 - e_2)^{\mathsf T} + (e_3 - e_4)(e_3 - e_4)^{\mathsf T} $$
vanishes off the given pairs, so it lies in $\operatorname{range} A^*$. It is positive semidefinite, and its inner product with each completion is $X_{11} + X_{22} - 2 X_{12} + X_{33} + X_{44} - 2 X_{34} = 0$. So $Z$ is an exposing vector, and each completion has its range in $\ker Z = \operatorname{span}(u, v)$ with $u = e_1 + e_2$ and $v = e_3 + e_4$. Then $X = \alpha u u^{\mathsf T} + \gamma (u v^{\mathsf T} + v u^{\mathsf T}) + \beta v v^{\mathsf T}$, and the given entries force $\alpha = \beta = 1$ and $\gamma = \frac12$. So the only completion is
$$ X = \begin{bmatrix} 1 & 1 & \frac12 & \frac12 \\ 1 & 1 & \frac12 & \frac12 \\ \frac12 & \frac12 & 1 & 1 \\ \frac12 & \frac12 & 1 & 1 \end{bmatrix} , $$
whose range is $\ker Z$. It lies in the relative interior of the face, so the singularity degree is $1$. The entry $X_{12} = 1 = (X_{11} X_{22})^{1/2}$ forces the first two columns to be equal, and $Z$ records this.
:::

::: figure fig:cdfr-reduction {fig=c17-cdfr-reduction width=0.6}
A chain of faces $K \supsetneq F_1 \supsetneq F_2$. The exposing vector $z_1 \in K^*$ cuts out the facet $F_1$, and $z_2 \in F_1^*$ cuts out the edge $F_2$ of $F_1$. The feasible set, drawn thick, lies in $F_2$ and meets its relative interior.
:::

::: check chk:cdfr-reduction
1. For the system $X_{11} = 0$ in $\mathbb{S}^2$, give $y$, the exposing vector and the face $F_1$. Is $F_1$ minimal?
2. In @ex:cdfr-completion, write $Z = A^* y$ for the constraint matrices $E_{ii}$ and $\frac12 (E_{ij} + E_{ji})$, and check $\langle b, y \rangle = 0$.
3. Why is $\langle z_2, X \rangle = 0$ for each solution $X$ in @ex:cdfr-two-steps, although $z_2$ is not positive semidefinite?
:::
