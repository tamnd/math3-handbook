---
title: The algorithm
---

@sec:spc-cuts relaxed the normalized cut into $k$ eigenvectors of $L_{\mathrm{sym}}$ and left a rounding step open. Ng, Jordan and Weiss round by k-means on the rows of the eigenvectors, after scaling each row to length 1 [@ngjordanweiss2002]. This section states their method, proves that it finds the groups when no edge joins them, and runs it on the rings and on the digits.

## Rows as new points

::: definition def:spc-embedding (Spectral embedding)
Let $W$ be a similarity graph with all degrees positive, and let $\lambda_k < \lambda_{k + 1}$ for $L_{\mathrm{sym}}$. Let $U$ be an $n \times k$ matrix with orthonormal columns that are eigenvectors of $L_{\mathrm{sym}}$ for $\lambda_1, \dots, \lambda_k$, and let $u_i^{\mathsf T}$ be row $i$ of $U$. The **spectral embedding** maps vertex $i$ to $t_i = u_i / \lVert u_i \rVert$, or to $t_i = 0$ when $u_i = 0$.
:::

::: lean def:spc-embedding
:::

The matrix $U$ is not unique. Its columns span the sum of the eigenspaces for $\lambda_1, \dots, \lambda_k$, which is unique because $\lambda_k < \lambda_{k + 1}$. Each other choice is $U Q$ with $Q$ orthogonal, and it maps vertex $i$ to $Q^{\mathsf T} t_i$. An orthogonal map keeps all distances, so k-means gives the same clusters for both. The method does not depend on the eigenvectors that a solver happens to return.

**Spectral clustering** clusters the vertices of a similarity graph by k-means on a spectral embedding. @alg:spc-njw states it in the form of Ng, Jordan and Weiss.

::: algorithm alg:spc-njw (Spectral clustering of Ng, Jordan and Weiss)
1. build a similarity graph $W$ on the data (@alg:spc-graph)
2. $U \leftarrow$ orthonormal eigenvectors of $L_{\mathrm{sym}}$ for its $k$ least eigenvalues, as the columns of an $n \times k$ matrix
3. for $i = 1, \dots, n$: $t_i \leftarrow u_i / \lVert u_i \rVert$
4. cluster $t_1, \dots, t_n$ by k-means with k-means++ seeding and several runs (@alg:kmc-plusplus, @alg:kmc-lloyd)
5. return the labels of the points
:::

The function `NJW` of the package `spectral` does lines 2 to 5. It takes the eigenvectors from the caller, or from a dense solver when the graph is small.

```go file=examples/C5/spectral/njw.go region=spc-njw
if U == nil {
    _, U = Smallest(SymLaplacian(g)) // eigenvectors of L_sym, smallest eigenvalue first
}
T := Embed(U, k)                                 // the first k entries of each row, scaled to length 1
lab, _, _ := cluster.KMeans(r, T, k, runs, true) // k-means++ seeding, best of the runs
```

Other versions round other eigenvectors. Shi and Malik use the eigenvectors of $L_{\mathrm{rw}}$, whose rows are $D^{-1/2} u_i$, without the scaling to length 1 [@shimalik2000]. The unnormalized version takes the eigenvectors of $L$ and relaxes the ratio cut. Von Luxburg prefers the normalized versions, since only they balance the cut by volume and their relaxation converges as the sample grows [@vonluxburg2007].

## The ideal case

::: theorem thm:spc-ideal (Spectral clustering in the ideal case)
Let the similarity graph have the connected components $A_1, \dots, A_k$ and all degrees positive. Let $U$ be an $n \times k$ matrix whose orthonormal columns span the null space of $L_{\mathrm{sym}}$, and let $Z$ have the columns $z_j = D^{1/2} \mathbf{1}_{A_j} / \sqrt{\operatorname{vol} A_j}$.

1. $U = Z Q$ for an orthogonal $k \times k$ matrix $Q$.
2. Let $q_j^{\mathsf T}$ be row $j$ of $Q$. For $i \in A_j$, $u_i = \sqrt{d_i / \operatorname{vol} A_j} \, q_j$ and $t_i = q_j$. So the embedding maps each component to one point, and the $k$ points are orthonormal.
3. Each run of k-means with k-means++ seeding on $t_1, \dots, t_n$ returns the components as its clusters.
:::

::: proof
By @thm:spc-laplacians, part 4, the null space of $L_{\mathrm{sym}}$ has dimension $k$ and is spanned by the $D^{1/2} \mathbf{1}_{A_j}$. These vectors have disjoint supports and $\lVert D^{1/2} \mathbf{1}_{A_j} \rVert^2 = \sum_{i \in A_j} d_i = \operatorname{vol} A_j$, so the $z_j$ form an orthonormal basis of the null space. The columns of $U$ form another one. So $U = Z Q$ with $Q = Z^{\mathsf T} U$, and $Q^{\mathsf T} Q = U^{\mathsf T} Z Z^{\mathsf T} U = U^{\mathsf T} U = I_k$, since $Z Z^{\mathsf T}$ is the orthogonal projection onto the column space of $U$. This proves part 1.

Row $i$ of $Z$ has the single nonzero entry $\sqrt{d_i / \operatorname{vol} A_j}$, in column $j$, for $i \in A_j$. So row $i$ of $U = Z Q$ is this number times row $j$ of $Q$. The rows of an orthogonal matrix are orthonormal, so $\lVert u_i \rVert = \sqrt{d_i / \operatorname{vol} A_j} > 0$ and $t_i = q_j$. This proves part 2.

For part 3, the embedded data hold $k$ distinct points $q_1, \dots, q_k$, at distance $\sqrt 2$ from each other. k-means++ picks its first centre among the data. Each later centre is picked with probability proportional to the squared distance to the nearest centre so far (@alg:kmc-plusplus). A point equal to a centre has probability 0, so each pick is a new $q_j$, and the $k$ centres are $q_1, \dots, q_k$. The first assignment step puts each $t_i = q_j$ with the centre at distance 0, so the clusters are the components. The means are the same centres, and the next step changes no label. The objective is 0, its least value, so the best of several runs is again the components.
:::

::: lean thm:spc-ideal
:::

The scaling to length 1 matters. Without it the rows of a component lie on the ray through $q_j$, at the distances $\sqrt{d_i / \operatorname{vol} A_j}$ from the origin. A vertex of small degree then sits near the origin, near the rays of all the components. When a few edges join the components, such a vertex is easy to misplace.

@fig:spc-rings returns to the rings of Chapter 7. With $k = 2$, k-means (20 runs, seed 2) cuts the plane into two halves, with adjusted Rand index $-0.0012$ (@def:kmc-ari). The 10-nearest-neighbour graph of @sec:spc-graphs has the rings as its components, and @thm:spc-ideal applies: spectral clustering finds the rings.

::: figure fig:spc-rings {fig=c5-spc-rings width=0.95}
The two simulated rings of Chapter 7, 150 points each on radii 1 and 3 (seed 20261223). Left: k-means with $k = 2$ splits the plane into halves, with adjusted Rand index $-0.0012$ and 143 points misplaced. Right: @alg:spc-njw on the 10-nearest-neighbour graph finds the two rings, with adjusted Rand index 1.
:::

The Gaussian graph of the rings is connected, so it is not the ideal case. With $\sigma = 0.5$ its eigenvalues are $0$, $0.0013$ and then $0.0131$, and the embedding is close to the ideal one (@fig:spc-embedding). @sec:spc-perturbation explains why.

::: figure fig:spc-embedding {fig=c5-spc-embedding width=0.95}
The rows of $U$ (left) and the embedded points $t_i$ (right) for the Gaussian graph with $\sigma = 0.5$ on the two rings, with the color of the ring. The rows of each ring lie near a ray, at distances that vary with the degree. After the scaling the 150 points of each ring lie within an arc of $0.61$ degrees, and the two arcs are at least $89.17$ degrees apart. Spectral clustering finds the rings, with adjusted Rand index 1.
:::

The moons of @sec:spc-graphs show the role of the graph. Take 100 simulated points on each moon, with the same noise 0.08 (seed 20261901). k-means with $k = 2$ has adjusted Rand index 0.2564 and misplaces 49 points. Spectral clustering on the Gaussian graph with $\sigma = 0.1$ finds the moons, with index 1. With $\sigma = 0.15$ it misplaces 3 points, and on the 5-nearest-neighbour graph it misplaces 21 points, with index 0.6223. The graph decides what the method can see.

## Computing the eigenvectors

The dense eigensolvers of C3 cost $O(n^3)$ operations. The graphs of spectral clustering are sparse, and we need only a few eigenvectors. The Lanczos method (@alg:arn-lanczos) needs only the product $v \mapsto L_{\mathrm{sym}} v = v - D^{-1/2} W D^{-1/2} v$. For a $k$-nearest-neighbour graph this product costs $O(nk)$ operations. The least eigenvalues of $L_{\mathrm{sym}}$ lie at the end of its spectrum, so the Ritz values converge to them first (@thm:arn-kaniel-paige).

In floating point the Lanczos vectors lose their orthogonality as Ritz values converge, and copies of converged eigenvalues appear (@thm:arn-paige). The function `Lanczos` of the package `spectral` orthogonalizes each new vector against all the earlier ones, twice. This costs $O(nm^2)$ operations for $m$ steps, which is small for $m$ in the hundreds. The residual $\lVert L_{\mathrm{sym}} y - \theta y \rVert$ of each Ritz pair is computed from the tridiagonal matrix (@eq:arn-residual).

On the karate club, from a normal start vector with seed 1, the error of $\lambda_2(L_{\mathrm{sym}})$ is $1.1 \cdot 10^{-8}$ after 15 steps and $1.8 \cdot 10^{-12}$ after 18 steps. After 25 steps the Krylov space is invariant and the method stops. The reason is that $L_{\mathrm{sym}}$ of the club has 25 distinct eigenvalues, one of them the eigenvalue 1 with multiplicity 10.

## The digits

The digits graph of @sec:spc-graphs has 1797 vertices. Two hundred Lanczos steps give the ten least eigenvalues of $L_{\mathrm{sym}}$ with residuals below $10^{-12}$. They are 0, $0.0028$, $0.0061$, $0.0080$, $0.0092$, $0.0121$, $0.0127$, $0.0184$, $0.0208$ and $0.0337$, and the eleventh is $0.0373$ (@fig:spc-digits, left). The jump after the tenth is $0.0035$, less than the jump $0.0130$ before it. So the eigengap rule does not suggest 10 groups, and we take $k = 10$ from the ten digits.

::: figure fig:spc-digits {fig=c5-spc-digits width=0.95}
Left: the twelve least eigenvalues of $L_{\mathrm{sym}}$ for the 10-nearest-neighbour graph of the 1797 digits [@alpaydin1998], with no clear jump after the tenth. The largest jump among them is after the eleventh, to $0.0548$. Right: the counts of each digit (columns) in each of the ten clusters of @alg:spc-njw (rows). The adjusted Rand index is 0.8192 and 202 images are misplaced. The ones fall into three clusters, of 98, 57 and 27 images, shared with the eights, the nines and the threes.
:::

Spectral clustering with 20 runs of k-means (seed 1) misplaces 202 of the 1797 images, with adjusted Rand index 0.8192. Plain k-means on the raw grey levels, with the same seed and runs, misplaces 367 with index 0.6717. Seven clusters are almost pure digits. The ones are the hardest: their images vary in slant and in thickness, and the graph joins many of them to eights, nines and threes.

::: check chk:spc-algorithm
1. Why does a different orthonormal basis of the same eigenspaces give the same clusters?
2. In @thm:spc-ideal, what are the rows of $U$ before the scaling, and why does a vertex of small degree lie near the origin?
3. Why does the Lanczos method suit a $k$-nearest-neighbour graph better than a dense solver?
:::
