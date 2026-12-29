---
title: Three types
---

The four cones of @sec:gcmx-opening are the three cases of a theorem that holds in every size. This section proves it with the theorem of Perron and Frobenius from A2.

For vectors $v, w \in \mathbb{R}^n$ we write $v \ge w$ if $v_i \ge w_i$ for each $i$, and $v > w$ if $v_i > w_i$ for each $i$. So $v > 0$ means that all entries are positive, and $v < 0$ that all entries are negative. A vector $v \ge 0$ with $v \ne 0$ need not satisfy $v > 0$.

::: lemma lem:gcmx-positive (Positive vectors) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Let $A$ be indecomposable, and let $v \ge 0$ with $Av \ge 0$. Then $v > 0$ or $v = 0$.
:::

::: proof
Suppose that $v_k = 0$ for some $k$. Then $(Av)_k = \sum_{j \ne k} a_{kj} v_j \ge 0$, and each term $a_{kj} v_j$ is at most $0$. So each term is $0$, and $v_j = 0$ for each neighbour $j$ of $k$. Repeat this from the neighbours. The diagram is connected, so $v_j = 0$ for all $j$.
:::

::: definition def:gcmx-types (The three types) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Let $A$ be an indecomposable generalized Cartan matrix of size $n$.

1. $A$ is of *finite type* if $\det A \ne 0$, some $u > 0$ has $Au > 0$, and $Av \ge 0$ implies $v > 0$ or $v = 0$.
2. $A$ is of *affine type* if $A$ has rank $n - 1$, some $\delta > 0$ has $A\delta = 0$, and $Av \ge 0$ implies $Av = 0$. An **affine Cartan matrix** is a matrix of affine type.
3. $A$ is of **indefinite type** if some $u > 0$ has $Au < 0$, and $Av \ge 0$ with $v \ge 0$ implies $v = 0$.

A decomposable matrix is of finite type if each of its indecomposable blocks is of finite type, and of affine type if each block is of affine type.
:::

::: theorem thm:gcmx-trichotomy (Three types) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Let $A$ be an indecomposable generalized Cartan matrix of size $n$. Put $r = 0$ if $n = 1$, and let $r$ be the [[perron-root|Perron root]] of $N = 2I - A$ if $n \ge 2$. Then:

1. $A$ is of exactly one of the three types: finite if $r < 2$, affine if $r = 2$, and indefinite if $r > 2$;
2. $A^T$ is of the same type as $A$;
3. if $A$ is of finite type, then $\det A > 0$.
:::

::: proof
Plan: the Perron vector $v$ of $N$ has $Av = (2 - r)v$, and its sign gives the positive vector of each type; the left Perron vector $u$ tests the other inequalities.

First, the three types exclude each other. A matrix of affine type has $\det A = 0$, so it is not of finite type. If $u > 0$ and $Au < 0$, then $A(-u) \ge 0$ and $-u$ is neither positive nor $0$, so $A$ is not of finite type; and $A(-u) \ne 0$, so $A$ is not of affine type.

Let $n = 1$. Then $A = (2)$ has $\det A = 2$, $u = 1$ gives $Au = 2 > 0$, and $2v \ge 0$ means $v \ge 0$. So $A$ is of finite type, and $A^T = A$.

Let $n \ge 2$. Then $N$ is nonnegative and irreducible (@sec:gcmx-matrices). By @thm:man-perron-frobenius, $r > 0$ is an eigenvalue of $N$ with a vector $v > 0$, $Nv = rv$, and $r$ has algebraic multiplicity $1$. The matrix $N^T$ is irreducible too, and it has the same characteristic polynomial, so it has the same Perron root and a vector $u > 0$ with $u^T N = r u^T$. From $A = 2I - N$ we get

$$ Av = (2 - r) v, \qquad u^T A = (2 - r) u^T . $$ {#eq:gcmx-perron}

*Case $r < 2$.* Then $Av > 0$. Let $Aw \ge 0$. Suppose that $w_i < 0$ for some $i$. Let $c$ be the largest of the numbers $-w_i / v_i$, so $c > 0$, and put $x = w + cv$. Then $x \ge 0$, and $x_k = 0$ for an index $k$ where $c$ is attained. On one side, $(Ax)_k = (Aw)_k + c(2 - r) v_k > 0$. On the other side, $(Ax)_k = 2 x_k + \sum_{j \ne k} a_{kj} x_j \le 0$, since $x_k = 0$, $a_{kj} \le 0$ and $x_j \ge 0$. This is a contradiction, so $w \ge 0$, and @lem:gcmx-positive gives $w > 0$ or $w = 0$. If $Aw = 0$, then $A w \ge 0$ and $A(-w) \ge 0$, so both $w$ and $-w$ are positive or $0$, which leaves $w = 0$. So $\det A \ne 0$, and $A$ is of finite type.

*Case $r = 2$.* Then $Av = 0$, and $\delta = v$ is a positive vector in the kernel. Let $Aw \ge 0$. By @eq:gcmx-perron, $u^T (Aw) = (u^T A) w = 0$. A sum of products of the positive numbers $u_i$ with the numbers $(Aw)_i \ge 0$ is $0$ only if each $(Aw)_i = 0$. So $Aw = 0$. The kernel of $A$ is the eigenspace of $N$ for the eigenvalue $2 = r$. Its dimension is at most the algebraic multiplicity, which is $1$. So $A$ has rank $n - 1$, and $A$ is of affine type.

*Case $r > 2$.* Then $Av < 0$. Let $Aw \ge 0$ and $w \ge 0$. By @eq:gcmx-perron, $u^T (Aw) = (2 - r) u^T w$. The left side is at least $0$, and the right side is at most $0$, since $u^T w \ge 0$. So $u^T w = 0$, and with $u > 0$ and $w \ge 0$ this forces $w = 0$. So $A$ is of indefinite type.

The three cases cover all values of $r$, and the types exclude each other. This proves part 1. The matrix $A^T$ is indecomposable, and $2I - A^T = N^T$ has the same Perron root $r$. So part 1 gives the same type, which proves part 2.

For part 3, let $r < 2$. Each eigenvalue $\mu$ of $A$ is $2 - \lambda$ for an eigenvalue $\lambda$ of $N$, and $|\lambda| \le r < 2$ (@def:man-spectral-radius). So each real eigenvalue of $A$ is positive. The other eigenvalues come in pairs $\mu, \bar{\mu}$ with $\mu \bar{\mu} > 0$, since $A$ is real. The determinant is the product of all eigenvalues, so $\det A > 0$.
:::

@fig:gcmx-trichotomy puts the Perron roots of the matrices of size $2$ on a line. For $A = \begin{pmatrix} 2 & -a \\ -b & 2 \end{pmatrix}$ with $a, b \ge 1$, the matrix $N$ has the characteristic polynomial $t^2 - ab$, so $r = \sqrt{ab}$. The type is finite for $ab \le 3$, affine for $ab = 4$, and indefinite for $ab \ge 5$. The matrices $P_1, P_2, P_3, P_4$ of @eq:gcmx-four have $r = 1, 2, 2, 3$.

::: figure fig:gcmx-trichotomy {fig=a20-gcmx-trichotomy width=0.9}
The Perron root $r = \sqrt{ab}$ of $2I - A$ for the matrices of size $2$ with $a_{12} = -a$ and $a_{21} = -b$, for $ab = 1, \dots, 9$. The point $2$ splits the line: finite type on the left, affine type at $2$, indefinite type on the right.
:::

The proof gives a practical test, since one positive vector is often easy to guess.

::: corollary cor:gcmx-vector-test (Test with one vector) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Let $A$ be indecomposable, and let $v > 0$.

1. If $Av \ge 0$ and $Av \ne 0$, then $A$ is of finite type.
2. If $Av = 0$, then $A$ is of affine type.
3. If $Av \le 0$ and $Av \ne 0$, then $A$ is of indefinite type.
:::

::: proof
In case 1, $Av \ge 0$ with $Av \ne 0$ rules out the affine type, and $v \ne 0$ rules out the indefinite type. In case 2, $\det A = 0$ rules out the finite type, and $v \ne 0$ rules out the indefinite type. In case 3, $A(-v) \ge 0$ and $-v$ is neither positive nor $0$, which rules out the finite type, and $A(-v) \ne 0$ rules out the affine type. @thm:gcmx-trichotomy says that one type remains.
:::

::: example ex:gcmx-types-three (Two matrices of size three)
For the matrix of @ex:gcmx-not-symmetrizable and $v = (1, 1, 1)$ we get $Av = (-1, 0, 0)$. So this matrix is of indefinite type by part 3. For our matrix of type $B_3$, $v = (1, 1, 1)$ gives $Av = (1, 0, 0)$, so it is of finite type by part 1.
:::

To find the type by a program, we do not need the Perron vector. The Perron root is the largest real root of the characteristic polynomial $p(t) = \det(tI - N)$, which has integer coefficients. `TypeByPerron` computes $p$ with exact fractions, divides out the factors $t - 2$, and counts the real roots above $2$ with Sturm sequences.

```go file=examples/A20/cartan/cartan.go region=perron
two := big.NewRat(2, 1)
p, atTwo := CharPolyN(a), 0
for p.eval(two).Sign() == 0 {
    p, atTwo = p.divLinear(two), atTwo+1
}
switch {
case rootsAbove(p, two) > 0:
    return Indefinite
case atTwo > 0:
    return Affine
}
return Finite
```

The test suite sorts all 4864 indecomposable matrices of size $3$ with entries at least $-4$ in two ways: by the Perron root, and by the principal minors. The second way says finite when all principal minors are positive, affine when the proper ones are positive and $\det A = 0$, and indefinite in all other cases. This rule is in [@kac1990, Chapter 4], and @exr:gcmx-minors proves a part of it. Both ways give 15 matrices of finite type, 25 of affine type and 4824 of indefinite type, and each matrix has the same type as its transpose.

::: check chk:gcmx-trichotomy

1. Find the type of $\begin{pmatrix} 2 & -1 \\ -5 & 2 \end{pmatrix}$ and of $\begin{pmatrix} 2 & -1 \\ -4 & 2 \end{pmatrix}$. Give a vector $v > 0$ for each that proves it.
2. Let $A$ be the matrix of size $3$ whose diagram is a triangle with single lines. Show with $v = (1, 1, 1)$ that $A$ is of affine type.
3. For $G_2 = \begin{pmatrix} 2 & -3 \\ -1 & 2 \end{pmatrix}$, check that $v = (5, 3)$ has $Av > 0$, but $A^T v$ is not $\ge 0$. Why does this not contradict part 2 of @thm:gcmx-trichotomy?
:::
