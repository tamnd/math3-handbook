---
title: The matrices of a graph
---

Can you hear the shape of a graph? The eigenvalues of its adjacency matrix tell the number of edges and the number of triangles. They do not always tell the graph. This section finds the eigenvalues of the standard graphs, and two different graphs with the same eigenvalues.

## Four matrices

Let $G$ be a graph with the vertices $1, \dots, n$. A1 gave it these matrices:

- the adjacency matrix $A$, with $a_{ij} = 1$ when $ij$ is an edge and $a_{ij} = 0$ otherwise (@def:adjacency-matrix);
- the diagonal matrix $D$ of the degrees;
- the Laplacian matrix $L = D - A$ (@def:graph-laplacian);
- the incidence matrix $B$, for a choice of a direction on each edge, with one row for each edge, the entry $-1$ at the start of the edge and $1$ at its end (@def:lap-incidence).

They satisfy $L = B^{\mathsf T}B$ (@prop:lap-incidence) and
$$ \mathbf{x}^{\mathsf T}L\mathbf{x} = \sum_{ij \in E(G)} (x_i - x_j)^2 $$ {#eq:gmx-laplacian-form}
for each $\mathbf{x} \in \mathbb{R}^n$ (@prop:laplacian-form). The entry $(i, j)$ of $A^k$ is the number of walks of length $k$ from $i$ to $j$ (@thm:walks). So the diagonal of $A^2$ lists the degrees, and the entry $(i, i)$ of $A^3$ is twice the number of triangles at $i$, since a triangle at $i$ gives two closed walks, one in each direction. Hence
$$ \operatorname{tr} A = 0 , \qquad \operatorname{tr} A^2 = 2m , \qquad \operatorname{tr} A^3 = 6 \cdot (\text{the number of triangles}) . $$ {#eq:gmx-traces}

## The spectrum

The matrices $A$ and $L$ are symmetric. So their eigenvalues are real (@thm:symmetric-real-eigenvalues), and $\mathbb{R}^n$ has an orthonormal basis of eigenvectors for each of them (@thm:spectral-real).

::: definition def:gmx-spectrum (Spectrum of a graph)
The **spectrum** of a graph $G$ is the list $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_n$ of the eigenvalues of its adjacency matrix, each as often as its multiplicity. The Laplacian spectrum is the list $\mu_1 \le \mu_2 \le \dots \le \mu_n$ of the eigenvalues of $L$.
:::

::: lean def:gmx-spectrum
:::

A new numbering of the vertices replaces $A$ by $P^{\mathsf T}AP$ for a permutation matrix $P$, and this has the same eigenvalues. So the spectrum depends only on the graph. The sum of the eigenvalues is the trace, and the eigenvalues of $A^k$ are the numbers $\lambda_i^k$. So @eq:gmx-traces gives
$$ \sum_i \lambda_i = 0 , \qquad \sum_i \lambda_i^2 = 2m , \qquad \sum_i \lambda_i^3 = 6 \cdot (\text{the number of triangles}) . $$
For $L$, the vector $\mathbf{1}$ of ones satisfies $L\mathbf{1} = \mathbf{0}$, so $\mu_1 = 0$. By @eq:gmx-laplacian-form, $\mathbf{x}^{\mathsf T}L\mathbf{x} \ge 0$ for all $\mathbf{x}$, so every $\mu_i \ge 0$. If $G$ is $k$-regular, then $L = kI - A$ and $\mu_i = k - \lambda_i$.

::: proposition prop:gmx-spectra-examples (Some spectra) {lean="none: needs the spectra of six families of graphs, and each one is a long computation"}
1. $K_n$ has the eigenvalue $n - 1$ once and $-1$ with multiplicity $n - 1$.
2. $K_{p,q}$ has the eigenvalues $\sqrt{pq}$ and $-\sqrt{pq}$ once each, and $0$ with multiplicity $p + q - 2$.
3. The cycle $C_n$ has the eigenvalues $2\cos(2\pi j/n)$ for $j = 0, 1, \dots, n - 1$.
4. The path $P_n$ on $n$ vertices has the eigenvalues $2\cos(\pi j/(n+1))$ for $j = 1, \dots, n$.
5. The cube $Q_d$ has the eigenvalue $d - 2i$ with multiplicity $\binom{d}{i}$, for $i = 0, 1, \dots, d$.
6. The Petersen graph has the eigenvalues $3$ once, $1$ five times and $-2$ four times.
:::

::: proof
1. $A = J - I$, where $J$ is the matrix of ones. $J\mathbf{1} = n\mathbf{1}$, and $J\mathbf{x} = \mathbf{0}$ for the $n - 1$ dimensions of vectors $\mathbf{x}$ orthogonal to $\mathbf{1}$. Subtract 1.
2. All the rows of $A$ for one side are equal, so $A$ has rank 2, and 0 has multiplicity $p + q - 2$. Let $\mathbf{x}$ be $\sqrt{q}$ on the side of $p$ vertices and $\sqrt{p}$ on the other side. A vertex of the first side has $q$ neighbours, so $(A\mathbf{x})_v = q\sqrt{p} = \sqrt{pq}\, x_v$. On the other side the same holds. With $-\sqrt{p}$ on the second side we get $-\sqrt{pq}$.
3. Let $\omega = e^{2\pi i j/n}$ and $x_v = \omega^v$. Then $(A\mathbf{x})_v = \omega^{v-1} + \omega^{v+1} = (\omega^{-1} + \omega)\, x_v = 2\cos(2\pi j/n)\, x_v$. The $n$ vectors for $j = 0, \dots, n - 1$ are linearly independent, as the columns of a Vandermonde matrix with distinct nodes. So these are all the eigenvalues, with their multiplicities.
4. Let $\theta = \pi j/(n+1)$ and $x_v = \sin(v\theta)$ for $v = 1, \dots, n$. Then $x_0 = x_{n+1} = 0$, and $\sin((v-1)\theta) + \sin((v+1)\theta) = 2\cos\theta \sin(v\theta)$ gives $(A\mathbf{x})_v = 2\cos\theta\, x_v$ at every vertex. The $n$ numbers $2\cos\theta$ are distinct, so they are all the eigenvalues.
5. The vertices are the words $v \in \{0, 1\}^d$, and $v$ is adjacent to the $d$ words that differ from it in one place. For a set $S \subseteq \{1, \dots, d\}$ let $x_v = (-1)^{|\{i \in S : v_i = 1\}|}$. A change at place $i$ changes the sign of $x$ exactly when $i \in S$, so $(A\mathbf{x})_v = (d - 2|S|)\, x_v$. The $2^d$ vectors are orthogonal, so they are independent, and $\binom{d}{i}$ sets $S$ have $|S| = i$.
6. The Petersen graph is 3-regular, two adjacent vertices have no common neighbour, and two vertices that are not adjacent have exactly one. By @thm:walks this says $A^2 = 3I + (J - I - A)$, that is, $A^2 + A - 2I = J$. Take an orthonormal basis of eigenvectors with $\mathbf{1}/\sqrt{10}$ as its first vector. For each other basis vector $\mathbf{x}$, with $A\mathbf{x} = \lambda\mathbf{x}$, we get $(\lambda^2 + \lambda - 2)\mathbf{x} = J\mathbf{x} = \mathbf{0}$. So $\lambda = 1$ or $\lambda = -2$. If $a$ of the nine are 1 and $b$ are $-2$, then $a + b = 9$ and $3 + a - 2b = \operatorname{tr} A = 0$. So $a = 5$ and $b = 4$.
:::

@fig:gmx-spectra draws six of these spectra. The spectra of $K_{2,3}$, $C_6$, $P_5$ and $Q_3$ are symmetric about 0. These four graphs are bipartite, and @sec:gmx-eigenvalues proves that this is no accident.

::: figure fig:gmx-spectra {fig=d3-gmx-spectra width=0.8}
The spectra of six graphs, each on a line from $-3$ to $4$. A dot is an eigenvalue, and dots stacked on each other show a multiplicity. The largest eigenvalue, at the right end, is the degree for the regular graphs $K_5$, $C_6$, $Q_3$ and the Petersen graph.
:::

## Cospectral graphs

::: definition def:gmx-cospectral (Cospectral graphs)
Two graphs are **cospectral** if they have the same spectrum.
:::

::: lean def:gmx-cospectral
:::

Isomorphic graphs are cospectral. The converse fails. The star $K_{1,4}$ has the spectrum $2, 0, 0, 0, -2$ by @prop:gmx-spectra-examples. The cycle $C_4$ has the eigenvalues $2, 0, 0, -2$, and an isolated vertex adds the eigenvalue 0. So $K_{1,4}$ and $C_4$ with an extra vertex are cospectral, as @fig:gmx-cospectral shows. One of them is connected and the other is not, and their degrees differ. So the spectrum does not tell us whether a graph is connected. It does tell $n$, $m$ and the number of triangles. The Laplacian spectra of the two graphs differ: $0, 1, 1, 1, 5$ for the star and $0, 0, 2, 2, 4$ for the other graph. Two zeros show the two components, by @thm:laplacian-components.

::: figure fig:gmx-cospectral {fig=d3-gmx-cospectral width=0.55}
Two cospectral graphs on five vertices. Left: the star $K_{1,4}$. Right: the cycle $C_4$ and a vertex without edges. Both have the spectrum $2, 0, 0, 0, -2$.
:::

## Computing the spectrum

The eigenvalues of a symmetric matrix of size 30 are not found by the roots of its characteristic polynomial. A stable method goes back to C. G. J. Jacobi. A rotation in the plane of two coordinates $p$ and $q$ is an orthogonal matrix $J$, and $J^{\mathsf T}MJ$ has the eigenvalues of $M$. Choose the angle so that the entry $(p, q)$ of $J^{\mathsf T}MJ$ becomes 0.

::: algorithm alg:gmx-jacobi (The eigenvalues of a symmetric matrix by Jacobi rotations)
Input: a real symmetric matrix $M$ of size $n$. Repeat until the entries off the diagonal are below a tolerance:

1. for each pair $p < q$ with $m_{pq} \ne 0$: let $\theta = (m_{qq} - m_{pp}) / (2 m_{pq})$, let $t$ be the root of $t^2 + 2\theta t - 1 = 0$ of smaller size, and let $c = 1/\sqrt{1 + t^2}$ and $s = tc$
2. replace the columns $p$ and $q$ of $M$, and then its rows $p$ and $q$, by those of $J^{\mathsf T}MJ$, where $J$ is the rotation with $c$ and $s$

Output: the diagonal of $M$.
:::

Each step lowers the sum of the squares of the entries off the diagonal by $2m_{pq}^2$. The block of size 2 at the rows and columns $p$ and $q$ keeps its sum of squares. So its diagonal gains what the entries $(p, q)$ and $(q, p)$ lose, and the other diagonal entries do not change. The function `Eigenvalues` in `examples/D3/spectral` runs the method in `float64`:

```go file=examples/D3/spectral/spectral.go region=jacobi
// the rotation with c = cos(phi) and s = sin(phi) where cot(2 phi) = theta
theta := (m[q][q] - m[p][p]) / (2 * m[p][q])
t := math.Copysign(1, theta) / (math.Abs(theta) + math.Sqrt(theta*theta+1))
c := 1 / math.Sqrt(t*t+1)
s := t * c
for k := range n { // the columns p and q: m J
    mkp, mkq := m[k][p], m[k][q]
    m[k][p] = c*mkp - s*mkq
    m[k][q] = s*mkp + c*mkq
}
for k := range n { // the rows p and q: J^T m J, which has 0 at (p, q)
    mpk, mqk := m[p][k], m[q][k]
    m[p][k] = c*mpk - s*mqk
    m[q][k] = s*mpk + c*mqk
}
```

The tests of the package check every spectrum of @prop:gmx-spectra-examples with it.

::: check chk:gmx-matrices
1. A graph has the spectrum $2, 0, 0, 0, -2$. How many edges and how many triangles does it have?
2. Find the Laplacian spectrum of $K_n$.
3. Find the spectrum of the graph with four vertices and two disjoint edges.
:::
