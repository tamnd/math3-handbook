---
title: Eigenspaces
---

Take the matrix
$$ B = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix} . $$
Each row adds up to 4, so $B(1, 1, 1) = (4, 4, 4)$, and $(1, 1, 1)$ is an eigenvector with the eigenvalue 4. Now take any $\mathbf{x} = (x, y, z)$ with $x + y + z = 0$. Row 1 of $B\mathbf{x}$ is $2x + y + z = x + (x + y + z) = x$, and in the same way rows 2 and 3 give $y$ and $z$. So $B\mathbf{x} = \mathbf{x}$ for every vector in the plane $x + y + z = 0$. The eigenvalue 1 has a whole plane of eigenvectors, and the eigenvalue 4 has a line. This section names these sets and shows how they fit together.

## The definition

For a fixed eigenvalue $\lambda$, the eigenvectors are the nonzero solutions of $(A - \lambda I)\mathbf{v} = \mathbf{0}$. The solutions of a homogeneous system form the [[null-space|null space]], which is a [[subspace]]. The zero vector is in it, although it is not an eigenvector.

::: definition def:eigenspace (Eigenspace)
Let $\lambda$ be an eigenvalue of the $n \times n$ matrix $A$. The **eigenspace** of $A$ for $\lambda$ is
$$ E_\lambda(A) = N(A - \lambda I) = \{ \mathbf{v} \in \mathbb{R}^n : A\mathbf{v} = \lambda\mathbf{v} \} . $$ {#eq:eig-eigenspace}
It is the set of the eigenvectors for $\lambda$ together with $\mathbf{0}$. When the matrix is clear, we write $E_\lambda$.
:::

::: lean def:eigenspace
:::

Since $E_\lambda$ is a null space, it is a subspace of $\mathbb{R}^n$, and the methods of Chapter 5 find a basis. Reduce $A - \lambda I$ to the reduced echelon form and read off one special solution for each free variable. Its dimension is the number of free variables, which is $n - \operatorname{rank}(A - \lambda I)$ by @thm:rank-nullity. Because $\lambda$ is an eigenvalue, the dimension is at least 1.

::: example ex:eig-eigenspaces-b (The eigenspaces of $B$)
For the matrix $B$ above, @prop:eig-charpoly-coefficients gives $\operatorname{tr} B = 6$, principal minors of size 2 equal to $3, 3, 3$ with the sum 9, and $\det B = 4$. So $p_B(\lambda) = \lambda^3 - 6\lambda^2 + 9\lambda - 4 = (\lambda - 1)^2(\lambda - 4)$, and the eigenvalues are 1 and 4.

For $\lambda = 1$, the matrix $B - I$ has three rows $(1, 1, 1)$. Its reduced echelon form has one pivot and the row $(1, 1, 1)$, so $y$ and $z$ are free. The special solutions are $(-1, 1, 0)$ and $(-1, 0, 1)$, and
$$ E_1 = \operatorname{span}\{(-1, 1, 0), (-1, 0, 1)\} , $$
the plane $x + y + z = 0$, of dimension 2.

For $\lambda = 4$,
$$ B - 4I = \begin{bmatrix} -2 & 1 & 1 \\ 1 & -2 & 1 \\ 1 & 1 & -2 \end{bmatrix} \longrightarrow \begin{bmatrix} 1 & 0 & -1 \\ 0 & 1 & -1 \\ 0 & 0 & 0 \end{bmatrix} . $$
Here $z$ is free, the special solution is $(1, 1, 1)$, and $E_4$ is the line through $(1, 1, 1)$. The line is perpendicular to the plane, as @fig:eigenspace-plane shows. Each vector of the plane stays where it is, and each vector of the line stretches by 4.
:::

::: figure fig:eigenspace-plane {fig=a1-eigenspace-plane width=0.65}
The two eigenspaces of $B$. The shaded plane $x + y + z = 0$ is $E_1$, where $B$ fixes each vector. The line through $(1, 1, 1)$ is $E_4$, where $B$ stretches by 4. The arrows show a vector $\mathbf{u}$ of the plane, which stays, and the vector $\mathbf{w} = (1, 1, 1)/2$ with its image $B\mathbf{w} = 4\mathbf{w}$.
:::

::: example ex:eig-eigenspaces-shear (A small eigenspace)
For the shear $S = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ the only eigenvalue is 1, a double root of $p_S(\lambda) = (\lambda - 1)^2$. But $S - I = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ has rank 1, so $E_1$ has dimension $2 - 1 = 1$. It is the $x$-axis. A double root does not promise a plane of eigenvectors. @sec:multiplicities studies this gap.
:::

::: example ex:eig-not-eigenspace (A non-example)
The set of all eigenvectors of $B$, with $\mathbf{0}$ added, is not a subspace. It is the union of the plane $E_1$ and the line $E_4$. The vectors $(-1, 1, 0)$ and $(1, 1, 1)$ are in it, but their sum $(0, 2, 1)$ is not, since $B(0, 2, 1) = (3, 5, 4)$ is not a multiple of $(0, 2, 1)$. Each eigenspace is a subspace. Their union is not.
:::

## Eigenvectors for different eigenvalues

The plane $E_1$ and the line $E_4$ of $B$ meet only at $\mathbf{0}$. This is true in general: a nonzero vector $\mathbf{v}$ cannot be in $E_\lambda$ and $E_\mu$ for $\lambda \neq \mu$, since then $\lambda\mathbf{v} = A\mathbf{v} = \mu\mathbf{v}$ and $(\lambda - \mu)\mathbf{v} = \mathbf{0}$. The next theorem says much more. Eigenvectors for different eigenvalues point in independent directions.

::: theorem thm:eigenvectors-independent (Distinct eigenvalues give independent eigenvectors)
Let $\mathbf{v}_1, \dots, \mathbf{v}_k$ be eigenvectors of $A$ for the eigenvalues $\lambda_1, \dots, \lambda_k$, and let these eigenvalues be distinct. Then $\mathbf{v}_1, \dots, \mathbf{v}_k$ are linearly independent.
:::

::: proof
We use induction on $k$. For $k = 1$, the list $\mathbf{v}_1$ is independent because $\mathbf{v}_1 \neq \mathbf{0}$.

Let $k \ge 2$, and let the statement hold for $k - 1$ eigenvectors. Suppose that
$$ c_1\mathbf{v}_1 + c_2\mathbf{v}_2 + \dots + c_k\mathbf{v}_k = \mathbf{0} . $$ {#eq:eig-indep-1}
Multiply by $A$. Since $A\mathbf{v}_i = \lambda_i\mathbf{v}_i$,
$$ c_1\lambda_1\mathbf{v}_1 + c_2\lambda_2\mathbf{v}_2 + \dots + c_k\lambda_k\mathbf{v}_k = \mathbf{0} . $$
Subtract $\lambda_k$ times @eq:eig-indep-1. The last term cancels:
$$ c_1(\lambda_1 - \lambda_k)\mathbf{v}_1 + \dots + c_{k-1}(\lambda_{k-1} - \lambda_k)\mathbf{v}_{k-1} = \mathbf{0} . $$
By the induction hypothesis, $\mathbf{v}_1, \dots, \mathbf{v}_{k-1}$ are independent, so each coefficient $c_i(\lambda_i - \lambda_k)$ is 0. The eigenvalues are distinct, so $\lambda_i - \lambda_k \neq 0$ and $c_i = 0$ for $i < k$. Then @eq:eig-indep-1 becomes $c_k\mathbf{v}_k = \mathbf{0}$, and $c_k = 0$ because $\mathbf{v}_k \neq \mathbf{0}$. All the coefficients are 0.
:::

::: lean thm:eigenvectors-independent
:::

The theorem talks about one eigenvector for each eigenvalue. When an eigenspace has dimension 2 or more, we want to use a whole basis of it. The next proposition allows this.

::: proposition prop:eig-union-independent (Bases of eigenspaces combine)
Let $\lambda_1, \dots, \lambda_k$ be distinct eigenvalues of $A$, and for each $i$ let $\mathcal{B}_i$ be a basis of $E_{\lambda_i}$. Then the list of all vectors in $\mathcal{B}_1, \dots, \mathcal{B}_k$ is linearly independent. So $\dim E_{\lambda_1} + \dots + \dim E_{\lambda_k} \le n$.
:::

::: proof
Take a linear combination of all the vectors that equals $\mathbf{0}$. Group the terms by eigenspace: let $\mathbf{w}_i$ be the part of the combination that uses the vectors of $\mathcal{B}_i$. Then $\mathbf{w}_i$ is in $E_{\lambda_i}$, and
$$ \mathbf{w}_1 + \mathbf{w}_2 + \dots + \mathbf{w}_k = \mathbf{0} . $$
Suppose some $\mathbf{w}_i$ are not zero. Each of them is an eigenvector for $\lambda_i$, and their sum is $\mathbf{0}$. This is a dependence among eigenvectors for distinct eigenvalues, with all coefficients equal to 1, which @thm:eigenvectors-independent forbids. So every $\mathbf{w}_i = \mathbf{0}$. Now $\mathbf{w}_i$ is a combination of the basis $\mathcal{B}_i$ that equals $\mathbf{0}$, so its coefficients are 0. All the coefficients are 0.

An independent list in $\mathbb{R}^n$ has at most $n$ vectors, which gives the inequality.
:::

::: lean prop:eig-union-independent
:::

For the matrix $B$ the bases $\{(-1, 1, 0), (-1, 0, 1)\}$ and $\{(1, 1, 1)\}$ combine into three independent vectors, a basis of $\mathbb{R}^3$. In the language of Chapter 5, the sum $E_{\lambda_1} + \dots + E_{\lambda_k}$ is a [[direct-sum|direct sum]]. When the dimensions add up to $n$, as for $B$, the matrix has a basis of eigenvectors, and @sec:diagonalization shows what this basis is good for.

## Method

To find all eigenvalues and eigenspaces of a small matrix $A$:

1. Compute $p_A(\lambda)$, for example with @eq:eig-charpoly-small, and find its roots. These are the eigenvalues.
2. For each eigenvalue $\lambda$, reduce $A - \lambda I$ to the reduced echelon form. It must have at least one free variable. If it has none, the root is wrong.
3. Read off one special solution for each free variable. They form a basis of $E_\lambda$.
4. Check one vector of each basis: $A\mathbf{v}$ must equal $\lambda\mathbf{v}$.

::: example ex:eig-method (The method on a $3 \times 3$ matrix)
Let $C = \begin{bmatrix} 3 & 0 & 0 \\ 1 & 2 & 0 \\ 0 & 0 & 2 \end{bmatrix}$. It is lower triangular, so by @prop:eig-triangular the eigenvalues are 3, 2 and 2, and $p_C(\lambda) = (\lambda - 3)(\lambda - 2)^2$.

For $\lambda = 3$: $C - 3I = \begin{bmatrix} 0 & 0 & 0 \\ 1 & -1 & 0 \\ 0 & 0 & -1 \end{bmatrix}$. The rows give $x = y$ and $z = 0$, so $E_3$ is the line through $(1, 1, 0)$. Check: $C(1, 1, 0) = (3, 3, 0)$.

For $\lambda = 2$: $C - 2I = \begin{bmatrix} 1 & 0 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}$ has rank 1. It gives $x = 0$, with $y$ and $z$ free, so $E_2$ is the plane spanned by $(0, 1, 0)$ and $(0, 0, 1)$. Check: $C(0, 1, 0) = (0, 2, 0)$.

The three vectors $(1, 1, 0)$, $(0, 1, 0)$ and $(0, 0, 1)$ form a basis of $\mathbb{R}^3$.
:::

::: pitfall pit:eig-eigenspace-basis
A basis of $E_\lambda$ is not unique. For $E_1$ of $B$, the vectors $(1, -1, 0)$ and $(0, 1, -1)$ form another basis of the same plane. Two people who find different eigenvectors may both be right. Compare the spans, not the lists.
:::

::: pitfall pit:eig-wrong-root
If $A - \lambda I$ reduces to $I$, then $\lambda$ is not an eigenvalue, and $E_\lambda$ is not "the zero space". There is an arithmetic error in $p_A$ or in its roots. Go back to step 1.
:::

::: check chk:eig-eigenspaces
1. Find the eigenspaces of $\begin{bmatrix} 5 & 0 \\ 0 & 5 \end{bmatrix}$ and of $\begin{bmatrix} 5 & 1 \\ 0 & 5 \end{bmatrix}$.
2. Can a $3 \times 3$ matrix have three eigenspaces of dimension 2? Give a reason.
3. The vectors $\mathbf{u}$ and $\mathbf{v}$ are eigenvectors of $A$ for the eigenvalues 2 and 7. Is $\mathbf{u} + \mathbf{v}$ an eigenvector?
:::
