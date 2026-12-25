---
title: The critical group of a graph
---

## Chips on a graph

Let $G$ be a connected graph with the vertices $1, \dots, n$, without loops, and let $L$ be its [[graph-laplacian|Laplacian matrix]] (@def:graph-laplacian): $L = D - A$, with the degrees on the diagonal and $-1$ for each edge. Place some chips on each vertex. A vector $c \in \mathbb{Z}^n$ records the numbers, and we call it a configuration.

::: definition def:pidm-chip-firing (Chip firing)
To **fire** a vertex $v$ of $G$ is to move one chip from $v$ along each edge at $v$: $v$ loses $\deg v$ chips, and each neighbour of $v$ gains one. On configurations, firing $v$ is the map $c \mapsto c - Le_v$. A process of repeated firing is called **chip firing**.
:::

::: lean def:pidm-chip-firing
:::

If the vertex $v$ fires $f_v$ times, in any order, the result is $c - Lf$ with $f = (f_1, \dots, f_n)$, since the moves add. The total number of chips is kept, since the columns of $L$ add up to $0$. @fig:pidm-chip-firing fires the cycle $C_5$ five times.

::: figure fig:pidm-chip-firing {fig=a6-pidm-chip-firing width=0.95}
Chip firing on the cycle $C_5$ with the vertices $0, \dots, 4$, from four chips on vertex $0$. The firing vertex is marked at each step: the vertices $0$, $0$, $1$, $4$, $0$ fire in turn, and the configurations are $(4, 0, 0, 0, 0)$, $(2, 1, 0, 0, 1)$, $(0, 2, 0, 0, 2)$, $(1, 0, 1, 0, 2)$, $(2, 0, 1, 1, 0)$ and $(0, 1, 1, 1, 1)$. The last one is $c - Lf$ with $f = (3, 1, 0, 0, 1)$, and no vertex has enough chips to fire.
:::

So the configurations that firing can reach from $c$ all lie in the coset $c + L\mathbb{Z}^n$. Firing can go backward as well, by negative $f$, if we allow negative numbers of chips. The question "which configurations are equivalent?" is then a question about the module $\mathbb{Z}^n / L\mathbb{Z}^n$.

## The critical group

Fix a vertex $q$, and let $L_q$ be the matrix $L$ with the row and the column of $q$ deleted, the reduced Laplacian.

::: definition def:pidm-critical-group (Critical group)
The **critical group** of $G$ is $K(G) = \mathbb{Z}^{n-1} / L_q\mathbb{Z}^{n-1}$.
:::

::: lean def:pidm-critical-group
:::

::: theorem thm:pidm-critical-order (The order of the critical group) {lean="none: the proof needs the matrix tree theorem, which Mathlib does not have"}
Let $G$ be a connected graph with $n \geq 2$ vertices.

1. $\mathbb{Z}^n / L\mathbb{Z}^n \cong \mathbb{Z} \oplus \mathbb{Z}^{n-1}/L_q\mathbb{Z}^{n-1}$ for each vertex $q$.
2. $L_q$ is positive definite, so $\det L_q > 0$.
3. $K(G)$ is finite of order $\det L_q$, and it is the torsion submodule of $\mathbb{Z}^n / L\mathbb{Z}^n$. So it does not depend on $q$, up to isomorphism.
:::

::: proof
1. Let $s: \mathbb{Z}^n \to \mathbb{Z}$ add the entries, and let $S_0 = \ker s$. The map $s$ is onto, and $\mathbb{Z}^n = S_0 \oplus \mathbb{Z}e_q$. Each column of $L$ adds up to $0$, so $L\mathbb{Z}^n \subseteq S_0$ and $\mathbb{Z}^n / L\mathbb{Z}^n \cong S_0 / L\mathbb{Z}^n \oplus \mathbb{Z}$. The map $\delta: S_0 \to \mathbb{Z}^{n-1}$ that deletes the entry $q$ is an isomorphism, since that entry is minus the sum of the others. The rows of $L$ add up to $0$ too, so the column $q$ of $L$ is minus the sum of the other columns, and $L\mathbb{Z}^n$ is spanned by the columns $Le_v$ with $v \neq q$. The map $\delta$ sends $Le_v$ to column $v$ of $L_q$. So $\delta$ maps $L\mathbb{Z}^n$ onto $L_q\mathbb{Z}^{n-1}$, and $S_0 / L\mathbb{Z}^n \cong \mathbb{Z}^{n-1}/L_q\mathbb{Z}^{n-1}$.

2. Let $x \in \mathbb{R}^{n-1}$, and let $\hat{x} \in \mathbb{R}^n$ be $x$ with a $0$ put in place $q$. Then $x^{\mathsf T}L_qx = \hat{x}^{\mathsf T}L\hat{x} = \sum_{\text{edges } \{i, j\}} (\hat{x}_i - \hat{x}_j)^2 \geq 0$ by @prop:laplacian-form. If the sum is $0$, then $\hat{x}$ is constant along every edge, so it is constant on the connected graph $G$, and $\hat{x} = 0$ since $\hat{x}_q = 0$. So $L_q$ is positive definite. Its eigenvalues are positive, and so is their product $\det L_q$.

3. Let $PL_qQ = \operatorname{diag}(d_1, \dots, d_{n-1})$ be the Smith normal form. Then $\det P \det Q = \pm 1$, so $d_1 \cdots d_{n-1} = \pm\det L_q \neq 0$, and $K(G) \cong \bigoplus \mathbb{Z}/d_i$ by @eq:pidm-presented, a group of order $|d_1 \cdots d_{n-1}| = \det L_q$. In $\mathbb{Z} \oplus K(G)$ the torsion submodule is $0 \oplus K(G)$. An isomorphism of modules maps the torsion submodule onto the torsion submodule, so by part 1 each $K(G)$, for each $q$, is isomorphic to the torsion submodule of $\mathbb{Z}^n / L\mathbb{Z}^n$.
:::

For the square with a diagonal of @ex:lap-square, with the edges $12$, $23$, $34$, $41$ and $13$, deleting the vertex $4$ gives
$$ L_4 = \begin{pmatrix} 3 & -1 & -1 \\ -1 & 2 & -1 \\ -1 & -1 & 3 \end{pmatrix}, \qquad \det L_4 = 8 , $$
and deleting the vertex $2$ gives a different matrix with determinant $8$ as well. The entries $-1$ of $L_4$ are units, so $\Delta_1 = 1$, and $\Delta_2 = 1$ too. Indeed the minor of the rows $1, 2$ and the columns $2, 3$ is $1 + 2 = 3$, and the minor of the rows $1, 2$ and the columns $1, 2$ is $5$. So $K(G) \cong \mathbb{Z}/8$. @exr:pidm-square-diagonal finds this by moves.

::: algorithm alg:pidm-critical (The critical group of a graph) {lean="none: the proof that the method is correct rests on the order of the critical group, which is not in Lean yet"}
Input: a connected graph $G$ on the vertices $1, \dots, n$, by its list of edges. Output: the invariant factors $d_i > 1$ of $K(G)$ and its order.

1. build $L = D - A$ from the edges, and delete the row and the column of the vertex $n$
2. compute the Smith normal form of $L_n$ with @alg:snf-smith
3. return the diagonal entries greater than $1$, and their product
:::

The steps 2 and 3 in `examples/A6/pidwork`, where `StructureOf` of the package `smith` returns the invariant factors of a presentation:

```go file=examples/A6/pidwork/pidwork.go region=critical
st := smith.StructureOf(g.Reduced(g.N - 1))
order := big.NewInt(1)
for _, d := range st.Invariant {
    order.Mul(order, d)
}
return st.Invariant, order
```

## Cycles and complete graphs

::: proposition prop:pidm-cycle (The critical group of a cycle) {lean="none: the proof needs the Smith form of the reduced Laplacian of the cycle, a long computation that is not in Lean yet"}
For $n \geq 3$, $K(C_n) \cong \mathbb{Z}/n$.
:::

::: proof
Delete the vertex $n$ of the cycle $1, 2, \dots, n$. The matrix $L_n$ is the $(n-1) \times (n-1)$ matrix with $2$ on the diagonal, $-1$ directly above and below it, and $0$ elsewhere, since the vertices $1, \dots, n - 1$ form a path. Delete its first row and its last column. What remains is upper triangular with $-1$ on the diagonal, so it has determinant $\pm 1$, and $\Delta_{n-2} = 1$. So $d_1 = \dots = d_{n-2} = 1$. Expanding along the last row shows that the determinant $t_m$ of this tridiagonal matrix of size $m$ satisfies $t_m = 2t_{m-1} - t_{m-2}$, with $t_1 = 2$ and $t_2 = 3$, so $t_m = m + 1$ and $\det L_n = n$. Hence $d_{n-1} = n$ and $K(C_n) \cong \mathbb{Z}/n$.
:::

::: proposition prop:pidm-complete (The critical group of a complete graph) {lean="none: the proof needs the Smith form of the reduced Laplacian of the complete graph, a long computation that is not in Lean yet"}
For $n \geq 2$, $K(K_n) \cong (\mathbb{Z}/n)^{n-2}$.
:::

::: proof
Each vertex of $K_n$ has degree $n - 1$, so $L_q = nI - J$, of size $n - 1$, where $J$ is the matrix of ones. Each row of $L_q$ adds up to $(n - 1) - (n - 2) = 1$. Add all the other columns to column $1$. Then column $1$ is all ones, and row $1$ is $(1, -1, \dots, -1)$. Subtract row $1$ from each other row $i$: in the column $i$ this gives $(n - 1) - (-1) = n$, in column $1$ it gives $0$, and elsewhere $-1 - (-1) = 0$. Then add column $1$ to each other column to clear row $1$. The result is $\operatorname{diag}(1, n, \dots, n)$ with $n - 2$ entries $n$, which is in Smith normal form.
:::

@fig:pidm-critical shows $K_4$. Its group $(\mathbb{Z}/4)^2$ has order $16$.

::: figure fig:pidm-critical {fig=a6-pidm-critical width=0.9}
Left: the complete graph $K_4$, with the vertex $4$ chosen as $q$. Middle: its reduced Laplacian $L_4$, with $3$ on the diagonal and $-1$ elsewhere, and the Smith normal form $\operatorname{diag}(1, 4, 4)$. Right: the critical group $\mathbb{Z}/4 \oplus \mathbb{Z}/4$ as a $4 \times 4$ grid of $16$ elements.
:::

## Stable and recurrent configurations

The group $K(G)$ has a model by chips. Keep the vertex $q$ as a sink, which never fires and collects chips. A configuration $c \geq 0$ on the other vertices is stable when $c_v < \deg v$ for every $v \neq q$, so that no vertex other than $q$ can fire. To stabilize $c$, fire vertices $v \neq q$ with $c_v \geq \deg v$ while there are any.

::: proposition prop:pidm-stabilize (Stabilization stops) {lean="none: the proof that chip firing stops needs a potential argument on the graph, a long argument that is not in Lean yet"}
Let $G$ be connected. From every configuration $c \geq 0$, every run of firings of vertices $v \neq q$ with $c_v \geq \deg v$ stops after finitely many firings.
:::

::: proof
Suppose that a run goes on forever. The vertices other than $q$ hold at most the starting total $N$ of chips, since chips that reach $q$ stay there. Some vertex $v$ fires infinitely often. Each neighbour $w$ of $v$ then receives infinitely many chips. If $w \neq q$, it holds at most $N$ chips at any time, so it must fire infinitely often as well. Along a path from $v$ to $q$ we reach a neighbour of $q$ that fires infinitely often, and each firing sends a chip to $q$. Then $q$ collects more than $N$ chips, which is impossible.
:::

The stable configuration that a run ends at does not depend on the order of the firings, and neither does the number of times each vertex fires. This is the abelian property of Dhar [@dhar1990], and we do not prove it here.

::: definition def:pidm-recurrent (Recurrent configuration) {lean="none: the definition rests on the fact that stabilization stops, which is not in Lean yet"}
A stable configuration $c$ on the vertices $v \neq q$ is *recurrent* when the following test succeeds: add to each $c_v$ the number of edges from $v$ to $q$, and stabilize. The test succeeds when every vertex $v \neq q$ fires exactly once.
:::

This is the burning test of Dhar. The name comes from a fire that starts at $q$. A vertex burns when it has at least as many chips as it has edges that the fire has not yet reached. The configuration $c$ is recurrent when the fire reaches every vertex.

::: theorem thm:pidm-recurrent-group (The recurrent configurations) {lean="none: the proof rests on recurrent configurations and on the order of the critical group, which are not in Lean yet"}
Let $G$ be connected, with a sink $q$. Each coset of $L_q\mathbb{Z}^{n-1}$ in $\mathbb{Z}^{n-1}$ contains exactly one recurrent configuration. So the number of recurrent configurations is $|K(G)| = \det L_q$.
:::

We do not prove the theorem; see [@biggs1999] and @exr:pidm-sandpile. On the cycle $C_4$ with the sink $4$, a stable configuration puts $0$ or $1$ chip on each of the vertices $1, 2, 3$. The recurrent ones are the four with at most one empty vertex (@exr:pidm-cycle-four), in agreement with $K(C_4) \cong \mathbb{Z}/4$. On $C_5$ with the vertices $0, \dots, 4$ and the sink $4$, the configuration $(3, 0, 1, 0)$ on the vertices $0, 1, 2, 3$ is not stable; one firing of the vertex $0$ makes it $(1, 1, 1, 0)$, which is stable.

::: check chk:pidm-critical
1. Find the reduced Laplacian of the path with three vertices, with $q$ an end vertex, and its critical group.
2. On $K_3$ with the sink $3$, list the stable configurations and the recurrent ones.
3. Show that firing every vertex of $G$ once, the vertex $q$ included, leaves every configuration as it was.
:::
