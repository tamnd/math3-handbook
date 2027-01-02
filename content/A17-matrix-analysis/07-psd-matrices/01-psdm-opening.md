---
title: An inequality that squaring breaks
---

Chapter 4 met the pair
$$ A = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix} , \qquad B = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix} $$ {#eq:psdm-pair}
in @sec:shor-trace-functions. The difference $B - A = \operatorname{diag}(1, 0)$ is positive semidefinite, so $A \preceq B$. The squares are $A^2 = 2A$ and
$$ B^2 = \begin{pmatrix} 5 & 3 \\ 3 & 2 \end{pmatrix} , \qquad B^2 - A^2 = \begin{pmatrix} 3 & 1 \\ 1 & 0 \end{pmatrix} . $$
The determinant of $B^2 - A^2$ is $-1$, so one of its eigenvalues is negative. For $x = (1, -3)$ we get $x^*(B^2 - A^2)x = 3 - 6 = -3$. So $A \preceq B$ holds and $A^2 \preceq B^2$ fails.

The square roots behave better. From $A^2 = 2A$ we get $(A/\sqrt 2)^2 = A$. The matrix $A/\sqrt 2$ is positive semidefinite, so it is the positive square root $A^{1/2}$ by @thm:spec-square-root. For $B$ we use @lem:psdm-root-two below with $\det B = 1$ and $\operatorname{tr} B = 3$. It gives $B^{1/2} = (B + I)/\sqrt 5$, and
$$ B^{1/2} - A^{1/2} = \frac{1}{\sqrt 5}\begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix} - \frac{1}{\sqrt 2}\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix} . $$
This matrix has the trace $\sqrt 5 - \sqrt 2 \approx 0.822$ and the determinant $1 - 3/\sqrt{10} \approx 0.051$. Both numbers are positive, so both eigenvalues are positive, and $A^{1/2} \preceq B^{1/2}$. Section 7.3 proves that the square root always keeps the order. The opening figure of the chapter (@fig:psdm-opening) draws the four matrices.

Which operations keep the order, and which break it? This section fixes the words and collects the facts that the rest of the chapter uses.

## Words and powers

All matrices are complex. A matrix $A \in M_n$ is [[positive-semidefinite|positive semidefinite]], and we write $A \succeq 0$, when $A$ is Hermitian and $x^*Ax \ge 0$ for all $x \in \mathbb{C}^n$. It is [[positive-definite|positive definite]], and we write $A \succ 0$, when also $x^*Ax > 0$ for all $x \neq 0$. These are the positive and the positive definite operators on $\mathbb{C}^n$ of A2 (@def:spec-positive-operator). A1 has the real case (@def:positive-definite, @def:positive-semidefinite). As in Chapter 2, $A \preceq B$ means $B - A \succeq 0$ for $A, B \in H_n$, and $B \succeq A$ means the same. We do not use the sign $\prec$ between matrices.

For a set $S \subseteq \{1, \dots, n\}$ we write $A[S]$ for the principal submatrix of $A$ with the rows and the columns in $S$. This is the matrix $A[S, S]$ of Chapter 5 (@sec:uinv-compound).

Let $A \succeq 0$ with an orthonormal basis of eigenvectors $u_1, \dots, u_n$ and eigenvalues $\lambda_1, \dots, \lambda_n \ge 0$. For $r > 0$ we put
$$ A^r = \sum_{i = 1}^n \lambda_i^r u_iu_i^* . $$ {#eq:psdm-power}
On the eigenspace of an eigenvalue $\lambda$ of $A$ this matrix acts as $\lambda^r$ times the identity, so it does not depend on the choice of the eigenvectors. It is the matrix $f(A)$ of @sec:shor-trace-functions for $f(t) = t^r$ on $[0, \infty)$. We put $A^0 = I$, also when $A$ is singular. For $A \succ 0$ the formula defines $A^r$ for every real $r$, and $A^{-1}$ is the inverse of $A$. The usual rules hold for $r, s \ge 0$, and for all real $r, s$ when $A \succ 0$: $A^rA^s = A^{r + s}$, $(A^r)^s = A^{rs}$, all powers of $A$ commute, $A^r \succeq 0$, and $(UAU^*)^r = UA^rU^*$ for a unitary $U$. Each rule holds for the numbers $\lambda_i$, and the matrices have the same eigenvectors $u_i$. In particular $A^{1/2}$ is positive semidefinite with square $A$, so it is the positive square root of @thm:spec-square-root. For $A \succ 0$ we have $A^{-1/2} = (A^{1/2})^{-1}$.

For $2 \times 2$ matrices the square root has a closed form.

::: lemma lem:psdm-root-two (The square root of a $2 \times 2$ matrix) {lean="none: Mathlib has the positive square root, but not this formula"}
Let $Y \in M_2$ with $Y \succeq 0$ and $Y \neq 0$. Put $d = \det Y$ and $t = \operatorname{tr} Y$. Then $t + 2\sqrt d > 0$ and
$$ Y^{1/2} = \frac{Y + \sqrt d \, I}{\sqrt{t + 2\sqrt d}} . $$ {#eq:psdm-root-two}
:::

::: proof
Let $\mu_1, \mu_2 \ge 0$ be the eigenvalues of $Y$, and put $R = Y^{1/2}$. The eigenvalues of $R$ are $\sqrt{\mu_1}$ and $\sqrt{\mu_2}$. So $\det R = \sqrt{\mu_1\mu_2} = \sqrt d$, and $s = \operatorname{tr} R = \sqrt{\mu_1} + \sqrt{\mu_2}$ is positive, since $Y \neq 0$. By the theorem of Cayley and Hamilton, $R^2 - sR + \sqrt d \, I = 0$, so $Y + \sqrt d \, I = sR$. Finally $s^2 = \mu_1 + \mu_2 + 2\sqrt{\mu_1\mu_2} = t + 2\sqrt d$. Divide by $s = \sqrt{t + 2\sqrt d}$.
:::

## Basic facts

The next lemma collects the facts on one positive semidefinite matrix that we use without comment later.

::: lemma lem:psdm-basics (Basic facts) {lean="none: Mathlib has most parts for matrices over an ordered field, but not in this form"}
Let $A \in H_n$.

1. $A \succeq 0$ if and only if all eigenvalues of $A$ are at least $0$. This holds if and only if $A = X^*X$ for some $X \in M_{k, n}$ and some $k$. Also $A \succ 0$ if and only if all eigenvalues are positive. This holds if and only if $A \succeq 0$ and $A$ is invertible, and if and only if $A = X^*X$ with $X \in M_{k, n}$ of rank $n$.
2. If $A \succeq 0$ and $X \in M_{n, k}$, then $X^*AX \succeq 0$. If $A \succ 0$ and $X$ has rank $k$, then $X^*AX \succ 0$. In particular each principal submatrix $A[S]$ of a positive semidefinite (definite) matrix is positive semidefinite (definite).
3. If $A \succeq 0$, then $|a_{ij}|^2 \le a_{ii}a_{jj}$ for all $i, j$. If also $a_{ii} = 0$, then the row $i$ and the column $i$ of $A$ are zero.
4. If $A \succeq 0$ and $x^*Ax = 0$, then $Ax = 0$.
5. If $A, B \succeq 0$, then $\operatorname{tr}(AB) \ge 0$, with equality if and only if $AB = 0$. A matrix $H \in H_n$ is positive semidefinite if and only if $\operatorname{tr}(HB) \ge 0$ for all $B \succeq 0$.
6. For $X \in M_{m, n}$, $\lVert X \rVert \le 1$ if and only if $X^*X \preceq I$. For $H \in H_n$ and $c \ge 0$, $\lVert H \rVert \le c$ if and only if $-cI \preceq H \preceq cI$.
:::

::: proof
Part 1. The first two conditions are equivalent by @thm:spec-square-root, and the same theorem gives $A = R^*R$ with $R = A^{1/2}$. Conversely, $A = X^*X$ gives $x^*Ax = \lvert Xx \rvert^2 \ge 0$. For the definite case, expand $x$ in an orthonormal basis of eigenvectors, $x = \sum_i c_iu_i$. Then $x^*Ax = \sum_i \lambda_i|c_i|^2$, and this is positive for all $x \neq 0$ exactly when all $\lambda_i > 0$. All $\lambda_i > 0$ means that they are $\ge 0$ and that $0$ is not an eigenvalue. If $X$ has rank $n$, then $Xx \neq 0$ for $x \neq 0$, so $x^*X^*Xx > 0$. Conversely, $X = A^{1/2}$ has rank $n$ when $A \succ 0$.

Part 2. The matrix $X^*AX$ is Hermitian, and $y^*X^*AXy = (Xy)^*A(Xy) \ge 0$. If $X$ has rank $k$ and $y \neq 0$, then $Xy \neq 0$, and $A \succ 0$ makes the number positive. For $A[S]$ take for $X$ the columns $e_i$ with $i \in S$.

Part 3. By part 2 with $S = \{i, j\}$, the matrix $\begin{pmatrix} a_{ii} & a_{ij} \\ \bar a_{ij} & a_{jj} \end{pmatrix}$ is positive semidefinite. Its determinant is the product of its two eigenvalues, so $a_{ii}a_{jj} - |a_{ij}|^2 \ge 0$. If $a_{ii} = 0$, this gives $a_{ij} = 0$ for every $j$, and $a_{ji} = \bar a_{ij} = 0$.

Part 4. Put $R = A^{1/2}$. Then $0 = x^*Ax = x^*R^*Rx = \lvert Rx \rvert^2$, so $Rx = 0$ and $Ax = R(Rx) = 0$.

Part 5. The trace is unchanged under cyclic shifts, so $\operatorname{tr}(AB) = \operatorname{tr}(A^{1/2}BA^{1/2})$. The matrix $C = A^{1/2}BA^{1/2}$ is positive semidefinite by part 2, so its trace, the sum of its eigenvalues, is at least $0$. If the trace is $0$, then all eigenvalues of $C$ are $0$, and $C = 0$ by the spectral theorem. Now $C = Z^*Z$ with $Z = B^{1/2}A^{1/2}$, and $\operatorname{tr}(Z^*Z) = \sum_{i, j} |z_{ij}|^2 = 0$ gives $Z = 0$. So $BA = B^{1/2}ZA^{1/2} = 0$ and $AB = (BA)^* = 0$. Conversely $AB = 0$ gives the trace $0$. For the last claim, one direction is the first claim. For the other, take $B = xx^*$, which is positive semidefinite by part 1. Then $\operatorname{tr}(Hxx^*) = x^*Hx \ge 0$ for all $x$.

Part 6. By @def:man-operator-norm, $\lVert X \rVert \le 1$ means $\lvert Xx \rvert^2 \le \lvert x \rvert^2$ for all $x$. This is $x^*(I - X^*X)x \ge 0$ for all $x$, that is, $X^*X \preceq I$. For $H \in H_n$ with eigenvalues $\lambda_i$ and $c > 0$, apply this to $X = H/c$. So $\lVert H \rVert \le c$ if and only if $c^2I - H^2 \succeq 0$. The matrix $c^2I - H^2$ has the eigenvalues $c^2 - \lambda_i^2$, and $cI - H$ and $cI + H$ have the eigenvalues $c - \lambda_i$ and $c + \lambda_i$. By part 1 all three conditions say $|\lambda_i| \le c$ for each $i$. The case $c = 0$ says $H = 0$ on both sides.
:::

Part 3 gives a fast test in one direction. The matrix $\begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$ is not positive semidefinite, since $|a_{12}|^2 = 4 > 1 = a_{11}a_{22}$.

## The order and its cone

::: proposition prop:psdm-cone (The cone and the order) {lean="none: Mathlib has the partial order on Hermitian matrices by positive semidefinite differences, but not all parts here"}
1. The positive semidefinite matrices in $H_n$ form a closed convex cone. So $sA + tB \succeq 0$ for $A, B \succeq 0$ and $s, t \ge 0$, and a limit of positive semidefinite matrices is positive semidefinite. If $A \succeq 0$ and $-A \succeq 0$, then $A = 0$.
2. The relation $\preceq$ is a partial order on $H_n$. If $A \preceq B$, then $A + C \preceq B + C$ for $C \in H_n$ and $tA \preceq tB$ for $t \ge 0$. If $A_k \preceq B_k$ for all $k$, $A_k \to A$ and $B_k \to B$, then $A \preceq B$.
3. For $A \in H_n$ we have $\lambda_n(A)I \preceq A \preceq \lambda_1(A)I$. If $A \succeq 0$ and $\varepsilon > 0$, then $A + \varepsilon I \succ 0$.
:::

::: proof
Part 1. For each $x$, $x^*(sA + tB)x = s\,x^*Ax + t\,x^*Bx \ge 0$. If $A_k \to A$ entry by entry, then $A$ is Hermitian and $x^*A_kx \to x^*Ax$, so $x^*Ax \ge 0$. If $A \succeq 0$ and $-A \succeq 0$, then all eigenvalues of $A$ are $0$ by @lem:psdm-basics, and $A = 0$ by the spectral theorem.

Part 2. $A \preceq A$ since $0 \succeq 0$. If $A \preceq B$ and $B \preceq A$, then $B - A$ and $A - B$ are positive semidefinite, so $A = B$ by part 1. If $A \preceq B \preceq C$, then $C - A = (C - B) + (B - A) \succeq 0$. The two rules hold since $(B + C) - (A + C) = B - A$ and $tB - tA = t(B - A)$. The last claim is part 1 for $B_k - A_k$.

Part 3. The matrices $A - \lambda_n(A)I$ and $\lambda_1(A)I - A$ have the eigenvalues $\lambda_i(A) - \lambda_n(A)$ and $\lambda_1(A) - \lambda_i(A)$, which are at least $0$. The eigenvalues of $A + \varepsilon I$ are $\lambda_i(A) + \varepsilon > 0$.
:::

The order is not total. Chapter 2 gave the matrices $\operatorname{diag}(1, 0)$ and $\operatorname{diag}(0, 1)$, and neither difference is positive semidefinite. For real $2 \times 2$ matrices we can draw the cone. Write a real symmetric matrix as
$$ \begin{pmatrix} u + v & w \\ w & u - v \end{pmatrix} $$
with real numbers $u$, $v$ and $w$. Its trace is $2u$ and its determinant is $u^2 - v^2 - w^2$. Both eigenvalues are at least $0$ exactly when the trace and the determinant are at least $0$. So the matrix is positive semidefinite if and only if $u \ge \sqrt{v^2 + w^2}$, and the cone is a round cone around the axis of the multiples of $I$. @fig:psdm-cone shows it with two matrices of the opening.

::: figure fig:psdm-cone {fig=a17-psdm-cone width=0.7}
The real symmetric matrix with the entries $u + v$, $w$, $w$ and $u - v$ is the point $(v, w, u)$. The positive semidefinite matrices form the round cone $u \ge \sqrt{v^2 + w^2}$. The point $B - A = \operatorname{diag}(1, 0)$ of the opening is $(\tfrac12, 0, \tfrac12)$, on the surface of the cone. The point $B^2 - A^2$ is $(\tfrac32, 1, \tfrac32)$, and it lies outside, since $\sqrt{13}/2 > 3/2$.
:::

In the picture, $A \preceq B$ says that $B - A$ lies in the cone $\mathcal{C}$. In other words, $B$ lies in the copy $A + \mathcal{C}$ of the cone with its tip moved to $A$. The copy with its tip at $A^2$ does not contain $B^2$.

::: check chk:psdm-opening
1. Square $A/\sqrt 2$ for the matrix $A$ of @eq:psdm-pair, and explain why the result proves $A^{1/2} = A/\sqrt 2$.
2. Use @lem:psdm-root-two to find the square root of $\begin{pmatrix} 5 & 4 \\ 4 & 5 \end{pmatrix}$, and check your answer by squaring it.
3. Show with @lem:psdm-basics that $\begin{pmatrix} 1 & 0 & 1 \\ 0 & 0 & 1 \\ 1 & 1 & 2 \end{pmatrix}$ is not positive semidefinite.
:::
