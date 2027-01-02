---
title: Means of two matrices
---

For positive numbers $a$ and $b$ the harmonic, the geometric and the arithmetic mean satisfy
$$ \frac{2ab}{a + b} \le \sqrt{ab} \le \frac{a + b}{2} . $$
For matrices the arithmetic mean $(A + B)/2$ is clear. The product $AB$ need not be Hermitian, so $\sqrt{AB}$ does not give a geometric mean. This section defines the geometric mean and the parallel sum of two positive definite matrices, and it proves the inequality of the three means.

## The geometric mean

::: definition def:psdm-geometric-mean (Geometric mean) {lean="none: Mathlib has no geometric mean of two matrices"}
Let $A, B \in M_n$ be positive definite. The **geometric mean of two matrices** $A$ and $B$ is
$$ A \mathbin{\#} B = A^{1/2}\bigl(A^{-1/2}BA^{-1/2}\bigr)^{1/2}A^{1/2} . $$ {#eq:psdm-geometric-mean}
:::

For numbers, $a \mathbin{\#} b = a^{1/2}(b/a)^{1/2}a^{1/2} = \sqrt{ab}$. Also $A \mathbin{\#} A = A$, and $A \mathbin{\#} I = A^{1/2}$. The formula does not show that $A \mathbin{\#} B = B \mathbin{\#} A$. The next theorem gives a description of $A \mathbin{\#} B$ in which the symmetry is clear.

::: theorem thm:psdm-geometric-mean (The geometric mean as a largest matrix) {lean="none: Mathlib has no geometric mean of two matrices"}
Let $A, B, A', B' \in M_n$ be positive definite, and put $G = A \mathbin{\#} B$.

1. $G \succ 0$, and $\begin{pmatrix} A & G \\ G & B \end{pmatrix} \succeq 0$. If $X \in H_n$ and $\begin{pmatrix} A & X \\ X & B \end{pmatrix} \succeq 0$, then $X \preceq G$.
2. $A \mathbin{\#} B = B \mathbin{\#} A$.
3. $T^*(A \mathbin{\#} B)T = (T^*AT) \mathbin{\#} (T^*BT)$ for every invertible $T \in M_n$.
4. If $A \preceq A'$ and $B \preceq B'$, then $A \mathbin{\#} B \preceq A' \mathbin{\#} B'$.
5. For $0 \le t \le 1$, $(tA + (1 - t)A') \mathbin{\#} (tB + (1 - t)B') \succeq t(A \mathbin{\#} B) + (1 - t)(A' \mathbin{\#} B')$.
6. If $AB = BA$, then $A \mathbin{\#} B = A^{1/2}B^{1/2}$, and this is $(AB)^{1/2}$.
7. $\det(A \mathbin{\#} B) = (\det A \det B)^{1/2}$.
:::

::: proof
Part 1. Put $C = A^{-1/2}BA^{-1/2}$. It is positive definite by @lem:psdm-basics, and so are $C^{1/2}$ and $G = A^{1/2}C^{1/2}A^{1/2}$. For $X \in H_n$ put $Y = A^{-1/2}XA^{-1/2}$. The congruence with $A^{-1/2} \oplus A^{-1/2}$ gives
$$ \begin{pmatrix} A & X \\ X & B \end{pmatrix} \succeq 0 \iff \begin{pmatrix} I & Y \\ Y & C \end{pmatrix} \succeq 0 \iff Y^2 \preceq C , $$
where the second step is part 1 of @thm:psdm-block. For $X = G$ we get $Y = C^{1/2}$ and $Y^2 = C$, so the first claim holds. Now let $Y^2 \preceq C$. Then $(Y^2)^{1/2} \preceq C^{1/2}$ by @prop:psdm-root-monotone. The matrix $(Y^2)^{1/2}$ has the eigenvectors of $Y$ and the eigenvalues $|y_i|$, where $y_i$ are the eigenvalues of $Y$. Since $y_i \le |y_i|$, we get $Y \preceq (Y^2)^{1/2} \preceq C^{1/2}$. Part 1 of @prop:psdm-order-rules with $A^{1/2}$ gives $X \preceq A^{1/2}C^{1/2}A^{1/2} = G$.

Part 2. Exchange the two groups of coordinates. Then $\begin{pmatrix} A & X \\ X & B \end{pmatrix} \succeq 0$ if and only if $\begin{pmatrix} B & X \\ X & A \end{pmatrix} \succeq 0$. So the pairs $(A, B)$ and $(B, A)$ have the same matrices $X$ in part 1. By part 1 both $A \mathbin{\#} B$ and $B \mathbin{\#} A$ are the largest of them, and a partial order has at most one largest element.

Part 3. Congruence with $T \oplus T$ shows that $X$ fits the pair $(A, B)$ in part 1 if and only if $T^*XT$ fits the pair $(T^*AT, T^*BT)$. The map $X \mapsto T^*XT$ is a bijection of $H_n$, and it keeps the order in both directions by @prop:psdm-order-rules. So it maps the largest matrix to the largest matrix.

Part 4. Add $(A' - A) \oplus (B' - B) \succeq 0$ to the matrix of part 1. So $G$ fits the pair $(A', B')$, and $G \preceq A' \mathbin{\#} B'$.

Part 5. Put $G' = A' \mathbin{\#} B'$. The sum of $t$ times the matrix of part 1 and $1 - t$ times the same matrix for $(A', B')$ is positive semidefinite. It has the corners $tA + (1 - t)A'$ and $tB + (1 - t)B'$ and the block $tG + (1 - t)G'$. By part 1, this block is at most the geometric mean of the corners.

Part 6. By @thm:spec-commuting, commuting Hermitian matrices have a common orthonormal basis of eigenvectors. In this basis $A$ and $B$ are $\operatorname{diag}(a_i)$ and $\operatorname{diag}(b_i)$, and all matrices in @eq:psdm-geometric-mean are diagonal. So $A \mathbin{\#} B = \operatorname{diag}(\sqrt{a_ib_i}) = A^{1/2}B^{1/2} = (AB)^{1/2}$.

Part 7. $\det G = \det A \cdot (\det C)^{1/2}$ and $\det C = \det B/\det A$.
:::

::: example ex:psdm-geometric-mean (A geometric mean by hand)
Let $A = \operatorname{diag}(1, 4)$ and $B = \begin{pmatrix} 5 & 4 \\ 4 & 5 \end{pmatrix}$. Then $A^{-1/2} = \operatorname{diag}(1, \tfrac12)$ and
$$ C = A^{-1/2}BA^{-1/2} = \begin{pmatrix} 5 & 2 \\ 2 & \tfrac54 \end{pmatrix} , \qquad \det C = \tfrac94 , \quad \operatorname{tr} C = \tfrac{25}{4} . $$
By @lem:psdm-root-two, $\operatorname{tr} C + 2\sqrt{\det C} = \tfrac{37}{4}$ and
$$ C^{1/2} = \frac{2}{\sqrt{37}}\Bigl(C + \tfrac32 I\Bigr) = \frac{1}{\sqrt{37}}\begin{pmatrix} 13 & 4 \\ 4 & \tfrac{11}{2} \end{pmatrix} , \qquad A \mathbin{\#} B = \frac{1}{\sqrt{37}}\begin{pmatrix} 13 & 8 \\ 8 & 22 \end{pmatrix} . $$
The last step multiplies by $A^{1/2} = \operatorname{diag}(1, 2)$ on both sides. The check of part 7: $\det(A \mathbin{\#} B) = (286 - 64)/37 = 6$, and $(\det A \det B)^{1/2} = (4 \cdot 9)^{1/2} = 6$.
:::

The geometric mean of positive semidefinite matrices can be defined by a limit. For $A, B \succeq 0$ and $\varepsilon > 0$ put $G_\varepsilon = (A + \varepsilon I) \mathbin{\#} (B + \varepsilon I)$. By part 4, $G_\varepsilon$ decreases as $\varepsilon$ decreases, and $G_\varepsilon \succ 0$. So for each $x$ the number $x^*G_\varepsilon x$ decreases and stays at least $0$, and it has a limit as $\varepsilon \to 0$. The identity $4y^*Gx = \sum_{k = 0}^{3} i^k(x + i^ky)^*G(x + i^ky)$ for Hermitian $G$ then gives a limit of each entry. The limit is positive semidefinite, since the cone is closed. For $A, B \succ 0$ it is $A \mathbin{\#} B$, since the inverse and the square root are continuous on the positive definite matrices. We do not use this extension.

## The parallel sum

::: definition def:psdm-parallel-sum (Parallel sum) {lean="none: Mathlib has no parallel sum of matrices"}
Let $A, B \in M_n$ be positive definite. Their **parallel sum** is $A : B = (A^{-1} + B^{-1})^{-1}$.
:::

For numbers, $a : b = ab/(a + b)$. This is the resistance of two resistors with the resistances $a$ and $b$ in parallel, and it explains the name. The harmonic mean of $A$ and $B$ is $2(A : B)$. The parallel sum is symmetric, $A : B = B : A$, and it is positive definite.

::: proposition prop:psdm-parallel-sum (The parallel sum as a minimum) {lean="none: Mathlib has no parallel sum of matrices"}
Let $A, B, A', B' \in M_n$ be positive definite.

1. $A : B = A - A(A + B)^{-1}A$, and for every $x \in \mathbb{C}^n$
$$ x^*(A : B)x = \min_{y + z = x} \bigl(y^*Ay + z^*Bz\bigr) . $$ {#eq:psdm-parallel-min}
The minimum is attained at $y_0 = (A + B)^{-1}Bx$ and $z_0 = x - y_0$.
2. $A : B \preceq A$ and $A : B \preceq B$.
3. If $A \preceq A'$ and $B \preceq B'$, then $A : B \preceq A' : B'$.
4. For $0 \le t \le 1$, $(tA + (1 - t)A') : (tB + (1 - t)B') \succeq t(A : B) + (1 - t)(A' : B')$.
:::

::: proof
Part 1. First, $A - A(A + B)^{-1}A = A(A + B)^{-1}\bigl((A + B) - A\bigr) = A(A + B)^{-1}B$. Its inverse is $B^{-1}(A + B)A^{-1} = A^{-1} + B^{-1}$, so it equals $A : B$. By the symmetry, also $A : B = B - B(A + B)^{-1}B$. For $y \in \mathbb{C}^n$ and $z = x - y$, expand and complete the square:
$$ y^*Ay + z^*Bz = (y - y_0)^*(A + B)(y - y_0) + x^*\bigl(B - B(A + B)^{-1}B\bigr)x . $$
The first term is at least $0$, and it is $0$ for $y = y_0$. The second term is $x^*(A : B)x$.

Part 2. Take $y = x$ and $z = 0$ in @eq:psdm-parallel-min. Then $x^*(A : B)x \le x^*Ax$ for all $x$. The choice $y = 0$ gives the second claim.

Part 3. For each splitting $x = y + z$, $y^*Ay + z^*Bz \le y^*A'y + z^*B'z$. Take the minimum over all splittings on both sides.

Part 4. For each splitting $x = y + z$, the form of the mixed pair is $t(y^*Ay + z^*Bz) + (1 - t)(y^*A'y + z^*B'z)$. This is at least $t\,x^*(A : B)x + (1 - t)\,x^*(A' : B')x$ by part 1. Take the minimum over the splittings.
:::

The formula @eq:psdm-parallel-min is a principle of physics. A current $x$ splits into the currents $y$ and $z$ through two resistors. It splits so that the power $y^2a + z^2b$ is as small as possible. @fig:psdm-parallel shows the two resistors.

::: figure fig:psdm-parallel {fig=a17-psdm-parallel width=0.8}
Left: two resistors with the resistances $a$ and $b$ in parallel. A current $x$ splits into $y$ and $z = x - y$. The power $ay^2 + bz^2$ is least at $y_0 = bx/(a + b)$, and there it equals $x^2 \cdot ab/(a + b) = x^2(a : b)$. Right: the power for $a = 1$, $b = 2$ and $x = 1$. Its least value $2/3$ is the combined resistance $1 : 2$.
:::

## Three means

::: corollary cor:psdm-means (Harmonic, geometric and arithmetic mean) {lean="none: Mathlib has no geometric mean of two matrices"}
Let $A, B \in M_n$ be positive definite. Then
$$ 2(A : B) \preceq A \mathbin{\#} B \preceq \tfrac12(A + B) . $$ {#eq:psdm-means}
:::

::: proof
Put $G = A \mathbin{\#} B$. For the right inequality, test the positive semidefinite matrix of part 1 of @thm:psdm-geometric-mean with the vector $(x, -x)$:
$$ 0 \le x^*Ax - 2x^*Gx + x^*Bx . $$

For the left inequality, put $H = 2(A : B)$, $P = A^{-1}$ and $Q = B^{-1}$, so that $H = 2(P + Q)^{-1}$. By part 1 of @thm:psdm-geometric-mean and part 1 of @thm:psdm-block, it suffices to show $HA^{-1}H \preceq B$. The congruence with $P + Q$ turns this into the equivalent claim
$$ 4P \preceq (P + Q)Q^{-1}(P + Q) = PQ^{-1}P + 2P + Q . $$
The difference is $PQ^{-1}P - 2P + Q = Z^*Z$ with $Z = Q^{-1/2}P - Q^{1/2}$, which is positive semidefinite.
:::

For the matrices of @ex:psdm-geometric-mean the three means are ordered as their ellipses in @fig:psdm-means show.

::: figure fig:psdm-means {fig=a17-psdm-means width=0.8}
The ellipses $E(M)$ of $A = \operatorname{diag}(1, 4)$, of $B = \begin{pmatrix} 5 & 4 \\ 4 & 5 \end{pmatrix}$ and of their three means. By @prop:psdm-ellipsoids and @cor:psdm-means, the ellipse of the harmonic mean $2(A : B)$ lies inside the ellipse of $A \mathbin{\#} B$, and this one lies inside the ellipse of $\tfrac12(A + B)$.
:::

::: check chk:psdm-means
1. Compute $A \mathbin{\#} B$ for $A = \operatorname{diag}(1, 4)$ and $B = \operatorname{diag}(9, 1)$.
2. Compute $1 : 1$, and explain the answer with two equal resistors.
3. Why is $A \mathbin{\#} A = A$? Use @eq:psdm-geometric-mean.
:::
