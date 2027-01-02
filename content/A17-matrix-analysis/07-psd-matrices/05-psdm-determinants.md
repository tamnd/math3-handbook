---
title: Inequalities for determinants
---

For a positive semidefinite $2 \times 2$ matrix, $\det M = m_{11}m_{22} - |m_{12}|^2 \le m_{11}m_{22}$. The determinant is at most the product of the diagonal entries, and the off-diagonal entries can only lower it. This section proves four inequalities of this kind. The block test of Section 7.2 gives the first two, and the Schur product theorem gives the third.

## Fischer and Hadamard

::: theorem thm:psdm-fischer (Fischer's and Hadamard's inequalities) {lean="none: Mathlib does not have these inequalities for positive semidefinite matrices"}
Let the matrix $M = \begin{pmatrix} A & B \\ B^* & C \end{pmatrix}$ of @eq:psdm-block be positive semidefinite.

1. $\det M \le \det A \det C$. If $M \succ 0$, equality holds if and only if $B = 0$.
2. $\det M \le m_{11}m_{22} \cdots m_{nn}$, where $n = p + q$. If $M \succ 0$, equality holds if and only if $M$ is diagonal.
:::

::: proof
Part 1. First let $A$ be singular, and let $Ax = 0$ with $x \neq 0$. Then $B^*x = 0$ by @cor:psdm-block-cs. So the vector $(x, 0)$ lies in the kernel of $M$, and $\det M = 0 = \det A \det C$.

Now let $A \succ 0$, and let $S = C - B^*A^{-1}B$ be the Schur complement. Then $\det M = \det A \det S$ by @eq:psdm-factor, and $S \succeq 0$ by @thm:psdm-block. Also $S \preceq C$, since $B^*A^{-1}B \succeq 0$. We show $\det S \le \det C$. If $C$ is singular, let $Cy = 0$ with $y \neq 0$. Then $0 \le y^*Sy \le y^*Cy = 0$, so $Sy = 0$ by part 4 of @lem:psdm-basics, and $\det S = 0$. If $C \succ 0$, put $Z = C^{-1/2}SC^{-1/2}$. Then $Z \succeq 0$ and $I - Z = C^{-1/2}(C - S)C^{-1/2} \succeq 0$ by part 2 of @lem:psdm-basics. So the eigenvalues of $Z$ lie in $[0, 1]$, and
$$ \frac{\det S}{\det C} = \det Z \le 1 . $$
This proves $\det M \le \det A \det C$.

Let $M \succ 0$. Then $A$, $C$ and $S$ are positive definite, and equality holds if and only if $\det Z = 1$. All eigenvalues of $Z$ lie in $(0, 1]$, so $\det Z = 1$ means that all of them are $1$. This holds if and only if $Z = I$, that is, $S = C$. Now $C - S = B^*A^{-1}B = (A^{-1/2}B)^*(A^{-1/2}B)$, and this is $0$ if and only if $A^{-1/2}B = 0$, that is, $B = 0$.

Part 2. We use induction on $n$. For $n = 1$ there is nothing to prove. For $n \ge 2$ apply part 1 with $p = 1$. It gives $\det M \le m_{11}\det M'$, where $M'$ is the principal submatrix in the rows and columns $2, \dots, n$. The matrix $M'$ is positive semidefinite, and by induction $\det M' \le m_{22} \cdots m_{nn}$. If $M \succ 0$ and equality holds, then both steps are equalities. So the first row of $M$ is $0$ off the diagonal by part 1, and $M'$ is diagonal by induction. A diagonal $M$ gives equality.
:::

Hadamard's inequality is also @lem:pert-hadamard of Chapter 6. A matrix $X$ with the columns $x_1, \dots, x_n$ gives the positive semidefinite matrix $M = X^*X$ with $\det M = |\det X|^2$ and $m_{jj} = \lvert x_j \rvert^2$. So part 2 of @thm:psdm-fischer is the square of the inequality $|\det X| \le \lvert x_1 \rvert \cdots \lvert x_n \rvert$. The proof here also gives the case of equality.

The condition $M \succ 0$ is needed for the cases of equality. The $3 \times 3$ matrix $M$ with all entries $1$ is positive semidefinite. With $p = 2$ it has $\det M = 0 = \det A \det C$, and $B \neq 0$.

For the matrix of @ex:psdm-elimination, Fischer's inequality with $A = (4)$ reads $16 \le 4 \cdot 14 = 56$, and Hadamard's inequality reads $16 \le 4 \cdot 5 \cdot 3 = 60$.

## Oppenheim's inequality

Hadamard's inequality is the case $B = I$ of the next theorem, **Oppenheim's inequality**, since $A \circ I$ is the diagonal part of $A$.

::: theorem thm:psdm-oppenheim (Oppenheim's inequality) {lean="none: Mathlib does not have this inequality"}
Let $A, B \in M_n$ be positive semidefinite. Then
$$ \det(A \circ B) \ge \det A \cdot b_{11}b_{22} \cdots b_{nn} . $$ {#eq:psdm-oppenheim}
:::

::: proof
The matrix $A \circ B$ is positive semidefinite by @thm:psdm-schur-product, so its determinant is at least $0$. If $\det A = 0$, the claim follows. Let $A \succ 0$. We use induction on $n$, and $n = 1$ gives equality. Let $n \ge 2$ and split off the first row and column,
$$ A = \begin{pmatrix} a_{11} & a^* \\ a & A_{22} \end{pmatrix} , \qquad B = \begin{pmatrix} b_{11} & b^* \\ b & B_{22} \end{pmatrix} . $$
The corner $A_{22}$ is positive definite. Move the first coordinate to the end. The matrix $\begin{pmatrix} A_{22} & a \\ a^* & a_{11} \end{pmatrix}$ has the same determinant as $A$, and the Schur complement of $A_{22}$ in it is $s = a_{11} - a^*A_{22}^{-1}a$. By @eq:psdm-factor, $\det A = \det A_{22} \cdot s$, so $s > 0$. Put $\hat A = A - sE_{11}$, where $E_{11}$ has the entry $1$ in the place $(1, 1)$ and zeros elsewhere. After the same move, the Schur complement of $A_{22}$ in $\hat A$ is $a_{11} - s - a^*A_{22}^{-1}a = 0$. So $\hat A \succeq 0$ by part 1 of @thm:psdm-block, and $\hat A \circ B \succeq 0$ by @thm:psdm-schur-product.

Now $A \circ B = \hat A \circ B + sb_{11}E_{11}$. The determinant is linear in the entry $(1, 1)$: expansion along the first row gives $\det(X + tE_{11}) = \det X + t\det X'$, where $X'$ deletes the first row and column of $X$. Here $X = \hat A \circ B$ and $X' = A_{22} \circ B_{22}$. So
$$ \det(A \circ B) = \det(\hat A \circ B) + sb_{11}\det(A_{22} \circ B_{22}) \ge sb_{11}\det(A_{22} \circ B_{22}) . $$
By induction, $\det(A_{22} \circ B_{22}) \ge \det A_{22} \cdot b_{22} \cdots b_{nn}$. Since $s\det A_{22} = \det A$, this gives @eq:psdm-oppenheim.
:::

::: corollary cor:psdm-oppenheim-det (The determinant of a Schur product) {lean="none: Mathlib does not have this inequality"}
If $A, B \in M_n$ are positive semidefinite, then $\det(A \circ B) \ge \det A \det B$.
:::

::: proof
By Hadamard's inequality (@thm:psdm-fischer), $b_{11} \cdots b_{nn} \ge \det B$. Use it in @eq:psdm-oppenheim, where $\det A \ge 0$.
:::

For $A = B = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$ we get $A \circ B = \begin{pmatrix} 4 & 1 \\ 1 & 1 \end{pmatrix}$. The three numbers are $\det(A \circ B) = 3$, $\det A \cdot b_{11}b_{22} = 2$ and $\det A \det B = 1$.

## Minkowski's inequality

::: theorem thm:psdm-minkowski (Minkowski's determinant inequality) {lean="none: Mathlib does not have this inequality"}
Let $A, B \in M_n$ be positive semidefinite. Then
$$ \det(A + B)^{1/n} \ge (\det A)^{1/n} + (\det B)^{1/n} . $$ {#eq:psdm-minkowski}
:::

::: proof
We use the inequality of the arithmetic and the geometric mean: for numbers $t_1, \dots, t_n \ge 0$,
$$ (t_1t_2 \cdots t_n)^{1/n} \le \frac{t_1 + \dots + t_n}{n} . $$
If some $t_i$ is $0$, the left side is $0$. Otherwise apply Jensen's inequality (@prop:jensen-finite) to the convex function $-\log$ on $(0, \infty)$ with equal weights $1/n$, and take the exponential.

First let $A \succ 0$. Put $C = A^{-1/2}BA^{-1/2}$, with the eigenvalues $\mu_1, \dots, \mu_n \ge 0$. Then $A + B = A^{1/2}(I + C)A^{1/2}$, so
$$ \det(A + B) = \det A \prod_{i = 1}^n (1 + \mu_i) , \qquad \det B = \det A \prod_{i = 1}^n \mu_i . $$
Apply the mean inequality to the numbers $1/(1 + \mu_i)$ and to the numbers $\mu_i/(1 + \mu_i)$, and add:
$$ \prod_{i = 1}^n \Bigl(\frac{1}{1 + \mu_i}\Bigr)^{1/n} + \prod_{i = 1}^n \Bigl(\frac{\mu_i}{1 + \mu_i}\Bigr)^{1/n} \le \frac1n \sum_{i = 1}^n \frac{1 + \mu_i}{1 + \mu_i} = 1 . $$
Multiply by $\prod_i (1 + \mu_i)^{1/n}$. This gives $1 + \prod_i \mu_i^{1/n} \le \prod_i (1 + \mu_i)^{1/n}$. Multiply by $(\det A)^{1/n}$ to get @eq:psdm-minkowski.

If $A$ is singular and $B \succ 0$, exchange $A$ and $B$. If both are singular, the right side is $0$, and the left side is at least $0$, since $A + B \succeq 0$.
:::

For $A = B$ both sides of @eq:psdm-minkowski are $2(\det A)^{1/n}$. For $0 \le t \le 1$ apply the theorem to $tA$ and $(1 - t)B$, and use $\det(tA)^{1/n} = t(\det A)^{1/n}$. So $A \mapsto (\det A)^{1/n}$ is concave on the positive semidefinite matrices. An exercise proves that $\log\det$ is concave on the positive definite matrices.

::: check chk:psdm-determinants
1. Verify Fischer's inequality for $M = \begin{pmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{pmatrix}$ with $p = 1$.
2. Use @cor:psdm-block-cs to explain why a positive semidefinite matrix with a singular corner $A$ is singular.
3. Check Minkowski's inequality for $A = \operatorname{diag}(1, 4)$ and $B = \operatorname{diag}(4, 1)$.
:::
