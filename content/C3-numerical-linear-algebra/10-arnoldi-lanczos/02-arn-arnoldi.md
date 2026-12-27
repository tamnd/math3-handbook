---
title: The Arnoldi process
---

The vectors $v, Av, A^{2} v, \dots$ turn toward the dominant eigenvector, as in the power method, so they are a poor basis of $\mathcal{K}_k(A, v)$. A2 built an orthonormal basis instead, by Gram-Schmidt (@prop:nla-arnoldi). We recall the method and name its basis $v_1, \dots, v_k$, since $Q$ will denote the factors of QR steps.

## The process and its relation

Let $A$ be a real $n \times n$ matrix and $v \ne 0$. Each step multiplies the newest basis vector by $A$ and orthogonalizes the product against all earlier vectors. With modified Gram-Schmidt, the version of A1 that subtracts each projection at once, this is the **Arnoldi process**.

::: algorithm alg:arn-arnoldi (Arnoldi process with modified Gram-Schmidt)
1. $v_1 \leftarrow v / \lVert v \rVert$
2. for $j = 1, 2, \dots, k$
3. | $w \leftarrow A v_j$
4. | for $i = 1, \dots, j$
5. | | $h_{ij} \leftarrow v_i^{\mathsf T} w$, $\ w \leftarrow w - h_{ij} v_i$
6. | $h_{j + 1, j} \leftarrow \lVert w \rVert$
7. | if $h_{j + 1, j} = 0$, stop
8. | $v_{j + 1} \leftarrow w / h_{j + 1, j}$
:::

The Go function `Arnoldi` of `examples/C3/krylov` treats $h_{j + 1, j} \le 10^{-12} \lVert A v_j \rVert$ as zero. The numbers $h_{ij}$ with $i \le j + 1$ form a $(k + 1) \times k$ upper Hessenberg matrix $\tilde{H}_k$, and $H_k$ is its square part, the first $k$ rows. The next theorem is @prop:nla-arnoldi with $Q_k$ renamed $V_k$, and with the form of the relation that uses $\tilde{H}_k$.

::: theorem thm:arn-arnoldi-relation (The Arnoldi relation) {lean="none: the statement is about the whole run of the Arnoldi process with its stopping test, and Mathlib has no Arnoldi process"}
Suppose the Arnoldi process runs $k$ steps without stopping. Then $v_1, \dots, v_k$ is an orthonormal basis of $\mathcal{K}_k(A, v)$, and with $V_k = [v_1 \cdots v_k]$,
$$ A V_k = V_{k + 1} \tilde{H}_k = V_k H_k + h_{k + 1, k} \, v_{k + 1} e_k^{\mathsf T} , \qquad H_k = V_k^{\mathsf T} A V_k . $$ {#eq:arn-arnoldi}
:::

::: proof
First we show that modified Gram-Schmidt computes $h_{ij} = v_i^{\mathsf T} A v_j$, the numbers of classical Gram-Schmidt. When line 5 computes $h_{ij}$, the vector is $w = A v_j - \sum_{l < i} h_{lj} v_l$. If $v_1, \dots, v_j$ are orthonormal, then $v_i^{\mathsf T} v_l = 0$ for $l < i$, so $v_i^{\mathsf T} w = v_i^{\mathsf T} A v_j$.

We prove by induction on $j$ that $v_1, \dots, v_j$ is an orthonormal basis of $\mathcal{K}_j(A, v)$. For $j = 1$ this holds. Suppose it holds for $j$. After line 5,
$$ w = A v_j - \sum_{l = 1}^{j} h_{lj} v_l , \qquad v_i^{\mathsf T} w = h_{ij} - h_{ij} = 0 \quad (i \le j) . $$
So $v_{j + 1} = w / h_{j + 1, j}$ is a unit vector orthogonal to $v_1, \dots, v_j$. Each $v_l$ lies in $\mathcal{K}_j$, so $A v_j \in A \mathcal{K}_j \subseteq \mathcal{K}_{j + 1}$, and $v_{j + 1} \in \mathcal{K}_{j + 1}$. The space $\mathcal{K}_{j + 1}$ has dimension at most $j + 1$ and contains $j + 1$ orthonormal vectors, so they are a basis.

The definition of $v_{j + 1}$ gives $A v_j = \sum_{i = 1}^{j + 1} h_{ij} v_i$. This is column $j$ of $V_{k + 1} \tilde{H}_k$, and that proves the first equation. The second splits off the last row of $\tilde{H}_k$. Multiply it on the left by $V_k^{\mathsf T}$ and use $V_k^{\mathsf T} V_k = I$ and $V_k^{\mathsf T} v_{k + 1} = 0$ to get $H_k = V_k^{\mathsf T} A V_k$.
:::

@fig:arn-arnoldi-shape shows the shapes in @eq:arn-arnoldi. The large matrix $A$ appears only in the product with the tall thin $V_k$. The small Hessenberg matrix $H_k$ is the matrix of the operator $A$ restricted to $\mathcal{K}_k$ and followed by the orthogonal projection onto $\mathcal{K}_k$, in the basis $v_1, \dots, v_k$.

::: figure fig:arn-arnoldi-shape {fig=c3-arn-arnoldi-shape width=0.85}
The shapes in the Arnoldi relation $A V_k = V_{k + 1} \tilde{H}_k$ for $k = 4$. The $n \times n$ matrix $A$ times the $n \times k$ matrix $V_k$ equals the $n \times (k + 1)$ matrix $V_{k + 1}$ times the $(k + 1) \times k$ upper Hessenberg matrix $\tilde{H}_k$. The shaded entries of $\tilde{H}_4$ are not zero, and its last row has the one entry $h_{5, 4}$.
:::

In exact arithmetic, classical and modified Gram-Schmidt give the same $h_{ij}$, as the proof shows. In floating point modified Gram-Schmidt keeps the basis more nearly orthogonal, but it still loses orthogonality when the columns of the Krylov matrix are close to dependent. A form with Householder reflections costs about twice as much and keeps $V_k$ orthogonal to working precision. Many programs instead run Gram-Schmidt twice in each step (@sec:arn-finite).

## Breakdown

The process stops at line 7 when $h_{j + 1, j} = 0$. This is a lucky event.

::: proposition prop:arn-breakdown (Breakdown means an invariant subspace) {lean="none: the statement is about the run of the Arnoldi process and the minimal polynomial of a vector, and Mathlib has no Arnoldi process"}
Suppose that the Arnoldi process runs $j - 1$ steps without stopping. Then $h_{j + 1, j} = 0$ if and only if $\mathcal{K}_j(A, v)$ is invariant under $A$. This happens exactly when $j$ is the degree of the minimal polynomial of $v$, the monic polynomial $p$ of least degree with $p(A) v = 0$. In this case $A V_j = V_j H_j$, every eigenvalue of $H_j$ is an eigenvalue of $A$, and $V_j s$ is an eigenvector of $A$ for every eigenvector $s$ of $H_j$.
:::

The proof is @exr:arn-breakdown.

## Cost

Step $j$ costs one product with $A$, $j$ inner products and $j$ updates $w - h_{ij} v_i$, each of $2n$ flops, and $3n$ more flops for the norm and the scaling. So $k$ steps cost $k$ products and
$$ \sum_{j = 1}^{k} (4 n j + 3 n) = 2 n k (k + 1) + 3 n k \approx 2 n k^{2} $$
flops. The storage is the $k + 1$ vectors of $V_{k + 1}$ and the small $\tilde{H}_k$. The cost of the orthogonalization grows like $k^{2}$, and it soon exceeds the cost of the products. @exr:arn-arnoldi-cost works out the numbers for $n = 10^{6}$. This growth is the reason for the restarts of @sec:arn-restart, and for the short recurrence of @sec:arn-lanczos when $A$ is symmetric.

::: check chk:arn-arnoldi
1. Run one Arnoldi step for $A = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ and $v = e_1$. What are $h_{11}$, $h_{21}$ and $v_2$?
2. Why is the entry $h_{ij}$ zero for $i > j + 1$?
3. How much storage do 50 Arnoldi steps need for $n = 10^{6}$, in megabytes?
:::
