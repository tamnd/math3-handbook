---
title: The QR step on a Hessenberg matrix
---

A2 did one QR step on an upper Hessenberg matrix $H$ by plane rotations (@thm:nla-qr-step). With the [[givens-rotation|rotation]] $G_k$ in the coordinates $k$ and $k + 1$,
$$ R = G_{n - 1}^{\mathsf T} \cdots G_1^{\mathsf T} (H - s I) , \qquad Q = G_1 \cdots G_{n - 1} , \qquad H' = R Q + s I = Q^{\mathsf T} H Q . $$ {#eq:qra-step}
The rotation $G_k^{\mathsf T}$ zeroes the entry $(k + 1, k)$ against the entry $(k, k)$ of the current matrix. This section counts the cost, and proves the theorem that lets the step run without forming $H - sI$.

## Cost

::: proposition prop:qra-step-cost (Cost of a QR step) {lean="none: a count of flops, and the book has no model of the cost of an algorithm in Lean"}
Let $H$ be upper Hessenberg of order $n$. The step @eq:qra-step costs $6 n^{2} + O(n)$ flops, and updating a matrix $Z \leftarrow Z Q$ of $n$ rows costs $6 n^{2}$ more. The matrix $H'$ is upper Hessenberg. If $H$ is symmetric tridiagonal, so is $H'$, and the step costs $O(n)$ flops.
:::

::: proof
A rotation changes two rows or two columns at 6 flops per pair of entries. The rotation $G_k^{\mathsf T}$ acts on rows $k$ and $k + 1$, which are zero before column $k$, so it costs $6 (n - k + 1)$ flops. Then $G_k$ acts on columns $k$ and $k + 1$ of the current product. Only rows $1, \dots, k + 1$ are nonzero there, so it costs $6 (k + 1)$ flops. The sum over $k$ is $3 n^{2} + 3 n^{2} + O(n)$.

The product $R G_1 \cdots G_k$ has the triangular pattern of $R$ plus the entries $(j + 1, j)$ for $j \le k$. The rotation $G_k$ combines columns $k$ and $k + 1$, and the only new nonzero it can make is at $(k + 1, k)$. So $H'$ is Hessenberg. If $H$ is symmetric, so is $H' = Q^{\mathsf T} H Q$, and a symmetric Hessenberg matrix is tridiagonal. Each rotation then touches a bounded number of entries, so the step costs $O(n)$.
:::

A step costs about $n^{2}$ times a small constant, against $10 n^{3} / 3$ for the reduction. With a few steps for each eigenvalue, the steps cost of order $n^{3}$ in all. @fig:qra-step-givens shows the rotations for $n = 6$.

::: figure fig:qra-step-givens {fig=c3-qra-step-givens width=1.0}
One QR step on a $6 \times 6$ Hessenberg matrix. The rotations $G_1^{\mathsf T}, \dots, G_5^{\mathsf T}$ from the left turn $H$ into the triangular $R$. The rotations $G_1, G_2, \dots$ from the right bring back one subdiagonal entry each, and $H'$ is Hessenberg again. Accent cells mark the rows or columns the last rotation changed.
:::

## Unreduced Hessenberg matrices

::: definition def:qra-unreduced (Unreduced Hessenberg matrix)
An upper Hessenberg matrix $H$ is an **unreduced Hessenberg matrix** if $h_{j + 1, j} \ne 0$ for $j = 1, \dots, n - 1$.
:::

::: lean def:qra-unreduced
:::

An unreduced Hessenberg matrix is the case that matters. If $h_{k + 1, k} = 0$, then $H$ is block upper triangular, and its eigenvalues are those of the two diagonal blocks. The problem splits, and we treat the blocks apart.

An unreduced $H$ has no eigenvalue with two independent eigenvectors. Indeed, the first $n - 1$ columns of $H - \lambda I$ have the nonzero entries $h_{21}, \dots, h_{n, n - 1}$ on a diagonal below a triangle, so they are independent. Hence the rank of $H - \lambda I$ is at least $n - 1$.

An exact shift splits the matrix in one step. Let $H$ be unreduced and $\lambda$ an eigenvalue. In @eq:qra-step with $s = \lambda$, the rotation $G_k^{\mathsf T}$ makes $r_{kk}$ the length of a vector whose second entry is $h_{k + 1, k}$. So $r_{kk} \ne 0$ for $k < n$, and since $R$ is singular, $r_{nn} = 0$. The last row of $R Q$ is zero, and the last row of $H'$ is $\lambda e_n^{\mathsf T}$. A good shift is a near eigenvalue, and it nearly splits the matrix.

## The implicit Q theorem

::: theorem thm:qra-implicit-q (Implicit Q theorem) {lean="none: the proof builds the columns of Q one at a time from a Krylov sequence, and Mathlib has no Krylov matrices and no uniqueness of the QR factorization"}
Let $Q$ and $V$ be orthogonal, and let $H = Q^{\mathsf T} A Q$ and $G = V^{\mathsf T} A V$ be upper Hessenberg. Let $H$ be unreduced and $Q e_1 = V e_1$. Then $V = Q D$ for a diagonal $D$ with entries $\pm 1$, and $G = D H D$. In particular $\lvert g_{j + 1, j} \rvert = \lvert h_{j + 1, j} \rvert$ for every $j$.
:::

::: proof
Let $q_1 = Q e_1$ and let $K = [q_1, A q_1, \dots, A^{n - 1} q_1]$ be the Krylov matrix. From $A Q = Q H$ we get $A^{j} q_1 = Q H^{j} e_1$, so $K = Q K_H$ with $K_H = [e_1, H e_1, \dots, H^{n - 1} e_1]$. Since $H$ is Hessenberg, $H^{j} e_1$ is zero below row $j + 1$. Its entry $j + 1$ is $h_{21} h_{32} \cdots h_{j + 1, j}$. So $K_H$ is upper triangular, and it is invertible because $H$ is unreduced.

In the same way $K = V K_G$ with an upper triangular $K_G$, since $V e_1 = q_1$. As $K$ is invertible, so is $K_G$. Now $K = Q K_H = V K_G$ are two QR factorizations of one invertible matrix. The factorization is unique up to signs, so $V = Q D$ with $D$ diagonal and $D^{2} = I$. Then $G = V^{\mathsf T} A V = D Q^{\mathsf T} A Q D = D H D$, and $g_{ij} = d_i d_j h_{ij}$.
:::

The **implicit Q theorem** says that the first column of $Q$ fixes the whole step. Any orthogonal similarity that returns $H$ to Hessenberg form, and whose first column is $Q e_1$, gives $H'$ up to signs.

The step @eq:qra-step has $Q e_1 = G_1 e_1$, since $G_2, \dots, G_{n - 1}$ do not touch the first coordinate. The rotation $G_1$ is fixed by the first column of $H - s I$, which is $(h_{11} - s, h_{21}, 0, \dots, 0)^{\mathsf T}$. The implicit step proceeds as follows.

1. Find $G_1$ from $h_{11} - s$ and $h_{21}$, and form $G_1^{\mathsf T} H G_1$. The rotation on the right puts a nonzero entry, the bulge, at $(3, 1)$.
2. For $k = 2, \dots, n - 1$, find $G_k$ that zeroes the bulge at $(k + 1, k - 1)$ against $(k, k - 1)$, and form $G_k^{\mathsf T} (\cdot) G_k$. The bulge moves to $(k + 2, k)$.
3. After $G_{n - 1}$ the bulge falls off the end, and the matrix is Hessenberg.

The shift enters only through $G_1$. The matrix $H - s I$ is never formed, so a large shift does not cost accuracy in the small entries of $H$. The implicit Q theorem gives $H'$ up to signs as long as $H'$ is unreduced. If it is not, it has split, which is what we want. @sec:qra-francis uses the same idea with two shifts.

::: check chk:qra-step
1. How many flops does a QR step on a Hessenberg matrix of order 1000 cost, with and without updating $Z$?
2. Show that the matrix with rows $(1, 2)$ and $(0, 3)$ is reduced, and read off its eigenvalues.
3. In the implicit step on a $4 \times 4$ matrix, where is the bulge after $G_1$ and after $G_2$?
:::
