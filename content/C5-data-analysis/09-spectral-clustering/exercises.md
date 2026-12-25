---
title: Exercises
---

::: exercise exr:spc-path-laplacian {level=1}
Let $P_4$ be the path with the vertices 1, 2, 3, 4 and the edges $\{1, 2\}$, $\{2, 3\}$, $\{3, 4\}$, all of weight 1. Write down $D$, $L$ and $L_{\mathrm{sym}}$. Show that the eigenvalues of $L_{\mathrm{sym}}$ are $0$, $\frac12$, $\frac32$ and $2$, and give an eigenvector of $L_{\mathrm{rw}}$ for each.
:::

::: exercise exr:spc-conductance-hand {level=1}
For the graph of @fig:spc-cuts, vertices 0 to 4 form the left $K_5$, vertices 5 to 9 the right one, and vertex 10 is the leaf. Find the conductance of the leaf $\{10\}$, of the right group $\{5, \dots, 9\}$ and of the set $\{0, 1, 2, 3, 4\}$. Given $\lambda_2(L_{\mathrm{sym}}) = 0.1390$, check that each value lies above $\lambda_2 / 2$.
:::

::: exercise exr:spc-star {level=1}
Let $K_{1, m}$ be the star with a centre joined to $m \ge 2$ leaves. Show that $L_{\mathrm{sym}}$ has the eigenvalues $0$, $1$ with multiplicity $m - 1$, and $2$. Find the conductance of the star.
:::

::: exercise exr:spc-incidence {level=2}
Give a second proof of @prop:spc-quadratic-forms. Orient each edge $e = \{i, j\}$ and let $B$ be the incidence matrix of @def:lap-incidence, with rows indexed by the edges. Let $\Omega$ be the diagonal matrix of the edge weights. Show that $L = B^{\mathsf T} \Omega B$, as in @prop:lap-incidence, and read off the quadratic form.
:::

::: exercise exr:spc-gershgorin {level=2}
Give a second proof of @prop:spc-spectrum-range. Show that the Gershgorin discs of $L_{\mathrm{rw}}$ (@thm:man-gershgorin) all have centre 1 and radius 1, and conclude that the real eigenvalues of $L_{\mathrm{rw}}$ lie in $[0, 2]$. Which discs does $L$ have, and what bound do they give?
:::

::: exercise exr:spc-d-inner {level=2}
Let $\langle x, y \rangle_D = x^{\mathsf T} D y$. Show that $\langle L_{\mathrm{rw}} x, y \rangle_D = \langle x, L_{\mathrm{rw}} y \rangle_D$. Deduce part 2 of @thm:spc-laplacians in another way: $L_{\mathrm{rw}}$ has real eigenvalues and a basis of eigenvectors that are orthonormal for $\langle \cdot, \cdot \rangle_D$.
:::

::: exercise exr:spc-bipartite {level=2}
Show that 2 is an eigenvalue of $L_{\mathrm{sym}}$ if and only if some connected component of the graph is bipartite. For the converse, use the case of equality in $(a - b)^2 \le 2 a^2 + 2 b^2$ in the proof of @prop:spc-spectrum-range.
:::

::: exercise exr:spc-kway-ratio {level=3}
For a partition $A_1, \dots, A_k$ let $H$ be the matrix of @sec:spc-cuts with $h_{ij} = 1 / \sqrt{\lvert A_j \rvert}$ for $i \in A_j$.

1. Show that $H^{\mathsf T} H = I_k$ and $\operatorname{RatioCut}(A_1, \dots, A_k) = \operatorname{tr}(H^{\mathsf T} L H)$.
2. Use @eq:eym-trace-max for $-L$ to show that $\operatorname{tr}(H^{\mathsf T} L H) \ge \lambda_1 + \dots + \lambda_k$ of $L$ for each $H$ with orthonormal columns, with equality for the eigenvectors.
3. Conclude that each partition into $k$ sets has $\operatorname{RatioCut} \ge \lambda_2 + \dots + \lambda_k$ of $L$.
:::

::: exercise exr:spc-kway-ncut {level=3}
Repeat @exr:spc-kway-ratio for the normalized cut, with $h_{ij} = 1 / \sqrt{\operatorname{vol} A_j}$ and $T = D^{1/2} H$. Show that $\operatorname{Ncut}(A_1, \dots, A_k) \ge \lambda_2 + \dots + \lambda_k$ of $L_{\mathrm{sym}}$, and that the relaxed optimum is the matrix $U$ of @alg:spc-njw.
:::

::: exercise exr:spc-perturbation-rows {level=3}
Let $Z$ and $\hat U$ be $n \times k$ matrices with orthonormal columns, and let $Z^{\mathsf T} \hat U = P \cos \Theta \, R^{\mathsf T}$ be an SVD, as in @def:ept-canonical-angles.

1. With $Q = P R^{\mathsf T}$, show that $\lVert \hat U - Z Q \rVert_F^2 = 2 \sum_i (1 - \cos \theta_i) \le 2 \sum_i \sin^2 \theta_i$.
2. Deduce, in the setting of @thm:spc-perturbation, that $\lVert \hat U - Z Q \rVert_F \le \sqrt{2k} \, \lVert E \rVert / \delta$.
3. Show that at most $2 k \lVert E \rVert^2 / (\delta^2 r^2)$ rows of $\hat U$ lie at distance $r$ or more from the matching rows of $Z Q$.
:::

::: exercise exr:spc-cheeger-tight {level=3}
1. Show that the hypercube $Q_d$ has $\lambda_2(L_{\mathrm{sym}}) = 2/d$, and that a set of half the vertices with a fixed first coordinate has conductance $1/d$. Deduce from @thm:spc-cheeger that $\varphi(Q_d) = 1/d$, so that the left side of the theorem is attained.
2. Show that the cycle $C_n$ with $n$ even has $\lambda_2(L_{\mathrm{sym}}) = 1 - \cos(2 \pi / n)$ and $\varphi(C_n) = 2 / n$. Show that $\varphi(C_n) / \sqrt{2 \lambda_2} \to 1 / \pi$ as $n \to \infty$.
:::

::: exercise exr:spc-ncut-assoc {level=4 source=shimalik2000}
Shi and Malik define the normalized association $\operatorname{Nassoc}(A, B) = w(A, A) / \operatorname{vol} A + w(B, B) / \operatorname{vol} B$ for a split $V = A \cup B$. Show that $\operatorname{Ncut}(A, B) = 2 - \operatorname{Nassoc}(A, B)$. So the normalized cut makes the groups far apart and tight inside at once. Is the same true of the ratio cut?
:::

::: exercise exr:spc-ncut-walk {level=4 source=vonluxburg2007}
Let $X_0, X_1$ be two steps of the random walk with the matrix $P = D^{-1} W$, started from $\pi_i = d_i / \operatorname{vol} V$. Show that $\pi$ is stationary, and that
$$ \operatorname{Ncut}(A, \bar A) = \Pr(X_1 \in \bar A \mid X_0 \in A) + \Pr(X_1 \in A \mid X_0 \in \bar A) . $$
So a split of small normalized cut is a pair of sets that the walk seldom leaves. Express $\varphi(A)$ in the same way.
:::

::: exercise exr:spc-karate-lanczos {level=2 compute=true}
For the karate club, compute the Fiedler vector of $L_{\mathrm{sym}}$ by the Lanczos method with full reorthogonalization and by a dense eigensolver, and compare them after a choice of sign. List the members on each side of the sign split and of the best sweep set, and find the conductance of the sweep set. How many Lanczos steps give $\lambda_2$ to $10^{-10}$?
:::

::: exercise exr:spc-moons-graph {level=2 compute=true}
Take the 200 simulated moon points of @sec:spc-algorithm (seed 20261901). Run @alg:spc-njw on the $k$-nearest-neighbour graph for $k = 3, \dots, 15$, on the mutual graph for the same $k$, and on the Gaussian graph for $\sigma = 0.05, 0.1, \dots, 0.4$. Plot the adjusted Rand index against the parameter, and explain the shape with the number of components of each graph.
:::

::: exercise exr:spc-digits-variants {level=2 compute=true}
On the digits graph of @sec:spc-graphs, compare @alg:spc-njw with two variants: the rows of $D^{-1/2} U$ without scaling (Shi and Malik), and the eigenvectors of $L$. Then vary the number of neighbours from 5 to 20. Report the adjusted Rand index of each, and the clusters that hold the ones.
:::

::: exercise exr:spc-blobs-gap {level=2 compute=true}
For the three simulated groups of @fig:spc-spectrum, plot $\lambda_4 - \lambda_3$ of $L_{\mathrm{sym}}$ against $\sigma$ from 0.1 to 4. For which $\sigma$ does the eigengap rule choose $k = 3$? Repeat with the standard deviation of the groups raised from 0.7 to 1.2.
:::

::: exercise exr:spc-lean-ones {level=2 lean=true}
In Lean with Mathlib, the Laplacian of a simple graph is `SimpleGraph.lapMatrix`, and `SimpleGraph.lapMatrix_mulVec_apply'` says that row $i$ of $L f$ is $\sum_{j \sim i} (f_i - f_j)$. Prove part 3 of @thm:spc-laplacians for these graphs: $L \mathbf{1} = 0$. Mathlib has the result as `SimpleGraph.lapMatrix_mulVec_one_eq_zero`; prove it from the row formula.

```lean
import Mathlib.Combinatorics.SimpleGraph.LapMatrix

open Matrix

theorem spc_lap_ones {V : Type*} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj] :
    G.lapMatrix ℝ *ᵥ (fun _ => (1 : ℝ)) = 0 := by
  sorry
```
:::

::: lean exr:spc-lean-ones
:::

## Talk about it

- The members of the karate club cut 11 ties, while the spectral splits cut 10. Did the members choose badly, or does the graph of ties miss what they cared about?
- Spectral clustering finds the rings because the graph joins near points only. Who chooses "near", and how much of the answer does that choice decide?
- The eigengap rule fails on the digits. Would you trust a method that needs the number of groups in advance, and how would you choose it for data without labels?
