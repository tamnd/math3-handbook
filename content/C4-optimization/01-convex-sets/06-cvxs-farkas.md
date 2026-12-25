---
title: Farkas's lemma and theorems of the alternative
---

A system of linear equations $Ax = b$ either has a solution, or there is a vector $y$ with $A^{\mathsf T} y = 0$ and $b^{\mathsf T} y \ne 0$: a combination of the equations that reads $0 = c$ with a number $c \ne 0$. This is the statement of A1 that $b$ is in the column space exactly when it is orthogonal to the null space of $A^{\mathsf T}$. Farkas's lemma is the same statement for equations with the condition $x \ge 0$. The proof is the separation of @thm:cvxs-separation, applied to the cone of the columns.

## Farkas's lemma

::: theorem thm:cvxs-farkas (Farkas's lemma) {lean="none: Mathlib has no matrix form of the Farkas lemma and no proof that a finitely generated cone is closed"}
Let $A$ be an $m \times k$ matrix and $b \in \mathbb{R}^m$. Exactly one of the following two systems has a solution.

1. $Ax = b$ and $x \ge 0$, with $x \in \mathbb{R}^k$.
2. $A^{\mathsf T} y \ge 0$ and $b^{\mathsf T} y < 0$, with $y \in \mathbb{R}^m$.
:::

::: proof
Both cannot have solutions: if $x$ solves the first and $y$ the second, then
$$ 0 \le (A^{\mathsf T} y)^{\mathsf T} x = y^{\mathsf T} A x = y^{\mathsf T} b < 0 , $$
since $A^{\mathsf T} y \ge 0$ and $x \ge 0$. Now let the first system have no solution. Then $b$ is not in the cone $K = \{ Ax : x \ge 0 \}$ of the columns of $A$. This cone is convex, and it is closed by @prop:cvxs-cone-closed. Let $p = P_K(b)$ and $y = p - b \ne 0$. By @lem:cvxs-cone-projection, $\langle y, z \rangle \ge 0$ for all $z \in K$, and $\langle y, p \rangle = 0$. With $z = a_i$, the columns of $A$, this gives $A^{\mathsf T} y \ge 0$. And $b^{\mathsf T} y = \langle p - y, y \rangle = 0 - \lVert y \rVert^2 < 0$.
:::

This is **Farkas's lemma** [@farkas1902]. A statement of this kind, in which exactly one of two systems has a solution, is a **theorem of the alternative**. Its value is the certificate. To show that $Ax = b$, $x \ge 0$ has a solution, one shows a solution $x$. To show that it has none, one shows a vector $y$ of the second system, and anyone can check the two conditions $A^{\mathsf T} y \ge 0$ and $b^{\mathsf T} y < 0$ with a few multiplications. A search over all $x$ is never needed.

In the language of cones, @eq:cvxs-dual-finite says that $A^{\mathsf T} y \ge 0$ means $y \in K^*$. So the lemma says: either $b \in K$, or some $y \in K^*$ has $\langle y, b \rangle < 0$. The hyperplane $\{ z : \langle y, z \rangle = 0 \}$ through 0 has the cone on one side and $b$ strictly on the other. @fig:cvxs-farkas shows both cases.

::: figure fig:cvxs-farkas {fig=c4-cvxs-farkas width=0.95}
The two cases of @thm:cvxs-farkas for the columns $a_1 = (1, 0)$, $a_2 = (1, 1)$ and $a_3 = (0, 1)$, whose cone is the quadrant. (a) $b = (2, 3)$ lies in the cone, and $Ax = b$ has the solution $x = (0, 2, 1) \ge 0$. (b) $b = (1, -1)$ lies outside it. Its projection onto the cone is $p = (1, 0)$, and $y = p - b = (0, 1)$ is a certificate: $A^{\mathsf T} y = (0, 1, 1) \ge 0$ and $\langle b, y \rangle = -1 < 0$. The line $\langle y, z \rangle = 0$ separates $b$ from the cone.
:::

Example: let the columns of $A$ be $(1, 0)$, $(1, 1)$ and $(0, 1)$, which generate the quadrant $\mathbb{R}^2_+$. For $b = (2, 3)$ the first system has the solution $x = (0, 2, 1)$, and many others. For $b = (1, -1)$ it has none, since every point of the cone has a nonnegative second coordinate. The certificate is $y = (0, 1)$: $A^{\mathsf T} y = (0, 1, 1) \ge 0$ and $b^{\mathsf T} y = -1 < 0$.

The proof finds the certificate by projecting $b$ onto the cone of the columns. The projection is a least squares problem with the condition $x \ge 0$:
$$ \text{minimize } \lVert Ax - b \rVert \quad \text{subject to } x \ge 0 . $$ {#eq:cvxs-nnls}
By @lem:cvxs-cone-projection, with $z = Aw$ for $w \ge 0$, a point $x \ge 0$ solves @eq:cvxs-nnls exactly when the residual $r = b - Ax$ satisfies $A^{\mathsf T} r \le 0$ and $x^{\mathsf T} A^{\mathsf T} r = 0$. Each term $x_j (A^{\mathsf T} r)_j$ of the last sum is $\le 0$, so each is 0: a column with $x_j > 0$ has $(A^{\mathsf T} r)_j = 0$. The method of C. Lawson and R. Hanson keeps a set $P$ of the columns in use. It adds the column $j$ with the largest $(A^{\mathsf T} r)_j > 0$, the direction in which $\lVert Ax - b \rVert$ falls fastest [@lawson1974]. Then it solves a least squares problem on the columns of $P$, and steps back to the boundary of $x \ge 0$ when a weight would become negative.

::: algorithm alg:cvxs-nnls-cone (Projection onto a finitely generated cone by nonnegative least squares) {lean="none: the routine is an iterative method on floating point numbers, and Mathlib has no specification for its output"}
1. $x \leftarrow 0$, $P \leftarrow \emptyset$
2. repeat
3. | $r \leftarrow b - Ax$, $w \leftarrow A^{\mathsf T} r$
4. | if $w_j \le \text{tol}$ for all $j \notin P$: stop
5. | add to $P$ the $j \notin P$ with the largest $w_j$
6. | repeat
7. | | $z \leftarrow$ the least squares solution on the columns of $P$, with $z_j = 0$ for $j \notin P$
8. | | if $z_j > \text{tol}$ for all $j \in P$: $x \leftarrow z$, and leave this loop
9. | | $\alpha \leftarrow \min \{ x_j / (x_j - z_j) : j \in P , \ z_j \le \text{tol} \}$, $x \leftarrow x + \alpha (z - x)$
10. | | remove from $P$ each $j$ with $x_j \le \text{tol}$, and set $x_j \leftarrow 0$
11. return $x$ and $r = b - Ax$; if $r \ne 0$, then $y = -r$ is a certificate of @thm:cvxs-farkas
:::

The function `NNLS` of the package `convex` runs the algorithm, and `Farkas` returns either a solution $x$ or the certificate $y = -r = p - b$. The least squares step uses the normal equations, which is safe for the small examples of this chapter; C3, Chapter 4, gives the stable methods with the QR factorization. The test `TestNNLSConditions` checks $x \ge 0$, $A^{\mathsf T} r \le 0$ and $x_j (A^{\mathsf T} r)_j = 0$ on 200 random problems, and the test `TestFarkasCertificate` finds the certificate $y = (0, 1)$ of the example above.

## Inequalities

Most systems in this volume are inequalities $Ax \le b$ with $x$ free. They reduce to the lemma.

::: corollary cor:cvxs-farkas-inequalities (Farkas's lemma for inequalities) {lean="none: the proof needs the Farkas lemma, which Mathlib does not have in this form"}
Let $A$ be an $m \times n$ matrix and $b \in \mathbb{R}^m$. Exactly one of the following two systems has a solution.

1. $Ax \le b$, with $x \in \mathbb{R}^n$.
2. $u \ge 0$, $A^{\mathsf T} u = 0$ and $b^{\mathsf T} u < 0$, with $u \in \mathbb{R}^m$.
:::

::: proof
Write $x = x^+ - x^-$ with $x^+, x^- \ge 0$, and add a slack $s = b - Ax \ge 0$. Then the first system has a solution exactly when $A x^+ - A x^- + s = b$ has a solution with $x^+, x^-, s \ge 0$. This is the first system of @thm:cvxs-farkas for the matrix $[A, \ -A, \ I]$. Its second system asks for $u$ with $A^{\mathsf T} u \ge 0$, $-A^{\mathsf T} u \ge 0$, $u \ge 0$ and $b^{\mathsf T} u < 0$, which is the second system here.
:::

The vector $u$ says how to add the inequalities: $u^{\mathsf T} A x \le u^{\mathsf T} b$ holds for every solution $x$, because $u \ge 0$. With $A^{\mathsf T} u = 0$ and $b^{\mathsf T} u < 0$ it reads $0 \le$ a negative number. So no solution exists. The corollary says that every system with no solution can be refuted in this one way.

Example: add to the diet problem of @eq:cvxs-diet a budget. The farm can spend at most 6 a day, so $3x + 2y \le 6$. In the form $Ax \le b$ the six rows are
$$ -2x - y \le -4 , \quad -x - y \le -3 , \quad -x - 3y \le -6 , \quad 3x + 2y \le 6 , \quad -x \le 0 , \quad -y \le 0 . $$
The vector $u = (1, 1, 0, 1, 0, 0)$ is $\ge 0$, and $A^{\mathsf T} u = (-2 - 1 + 3, \ -1 - 1 + 2) = (0, 0)$ and $b^{\mathsf T} u = -4 - 3 + 6 = -1 < 0$. In words: the first two demands add up to $3x + 2y \ge 7$, and the budget says $3x + 2y \le 6$. This is the bound of the opening read the other way. The test `TestDietBudgetCertificate` checks $u$, and finds a certificate with `Farkas` from the system $A^{\mathsf T} u = 0$, $b^{\mathsf T} u = -1$, $u \ge 0$.

## Gordan's theorem

Strict inequalities need one more step: $Ax < 0$ has a solution exactly when $Ax \le -\mathbf{1}$ has one, where $\mathbf{1}$ is the vector of ones. Indeed, if $Ax < 0$, then $tx$ satisfies $A(tx) \le -\mathbf{1}$ for a large $t > 0$.

::: corollary cor:cvxs-gordan (Gordan's theorem) {lean="none: the proof needs the Farkas lemma, which Mathlib does not have in this form"}
Let $A$ be an $m \times n$ matrix. Exactly one of the following two systems has a solution.

1. $Ax < 0$, with $x \in \mathbb{R}^n$.
2. $y \ge 0$, $y \ne 0$ and $A^{\mathsf T} y = 0$, with $y \in \mathbb{R}^m$.
:::

::: proof
The first system has a solution exactly when $Ax \le -\mathbf{1}$ has one. By @cor:cvxs-farkas-inequalities with $b = -\mathbf{1}$, this fails exactly when some $y \ge 0$ has $A^{\mathsf T} y = 0$ and $-\mathbf{1}^{\mathsf T} y < 0$. For $y \ge 0$ the last condition says $y \ne 0$.
:::

P. Gordan proved this in 1873, before Farkas [@gordan1873]. In Chapter 3 it gives the condition of Fritz John. At a local minimum with inequality constraints, some nonnegative combination of the gradients of the objective and of the active constraints, not all of its weights 0, is zero. T. Motzkin joined strict and weak inequalities in one theorem of the same kind [@motzkin1936].

::: check chk:cvxs-farkas
1. Show that $x_1 + 2x_2 = -1$, $x \ge 0$ has no solution, and give a certificate $y$.
2. Find a certificate that $x \le 1$ and $-x \le -2$ have no common solution, and explain it in words.
3. Use Gordan's theorem to decide whether the system $x_1 - x_2 < 0$, $x_2 - x_1 < 0$ has a solution.
:::
