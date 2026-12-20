---
title: Solutions
---

## Check yourself

::: answer chk:spc-opening
1. The sum of the degrees is twice the number of edges, $2 \cdot 78 = 156$. The diagonal of $L = D - A$ is the degrees, so the trace of $L$ is also 156.
2. The Fiedler vector $f$ is orthogonal to the eigenvector $\mathbf{1}$ of $\lambda_1 = 0$, so $\sum_i f_i = 0$. Since $f \ne 0$, it has entries of both signs.
3. If we keep the rule that a negative entry means the instructor's club, the sign misplaces all members except 3 and 9. But the split into two sets is the same. When we match each side to the club of most of its members, the sign again misplaces members 3 and 9 only.
:::

::: answer chk:spc-graphs
1. $\sum_i d_i = \sum_i \sum_j w_{ij}$. The diagonal terms are 0, and each pair $i < j$ appears twice, as $w_{ij}$ and $w_{ji} = w_{ij}$.
2. In the $k$-nearest-neighbour graph each point is joined to its own $k$ nearest points. In the mutual graph a point is joined to $j$ only if it is also among the $k$ nearest of $j$. A point far from all others is among the nearest of none, so it gets degree 0.
3. As $\sigma \to 0$ every weight tends to 0, and the weight of the nearest pairs dominates the others more and more. As $\sigma \to \infty$ every weight tends to 1, and $W$ tends to the complete graph, which holds no information about the data.
:::

::: answer chk:spc-laplacians
1. $D^{-1/2} L_{\mathrm{sym}} D^{1/2} = D^{-1/2} D^{-1/2} L D^{-1/2} D^{1/2} = D^{-1} L = L_{\mathrm{rw}}$.
2. The dimension is 3. A basis is $D^{1/2} \mathbf{1}_{A_1}$, $D^{1/2} \mathbf{1}_{A_2}$, $D^{1/2} \mathbf{1}_{A_3}$ for the three components $A_j$.
3. A connected graph has one component, so by part 4 of @thm:spc-laplacians the eigenvalue 0 has multiplicity 1, and $\lambda_2 > \lambda_1 = 0$.
:::

::: answer chk:spc-cuts
1. The halves $\{1, 2\}$ and $\{3, 4\}$ have a cut of weight 1, sizes 2 and 2 and volumes 3 and 3. So the ratio cut is $\frac12 + \frac12 = 1$ and the normalized cut is $\frac13 + \frac13 = \frac23$.
2. The cut of a single vertex is its degree, which is small for a vertex with few edges. A split into two large sets of a graph with dense groups must cut many edges, unless it follows the groups.
3. An eigenvector $g$ of $L_{\mathrm{rw}}$ for $\lambda_2$, that is, $g = D^{-1/2} u$ for an eigenvector $u$ of $L_{\mathrm{sym}}$. It satisfies $L g = \lambda_2 D g$.
:::

::: answer chk:spc-algorithm
1. Another basis is $U Q$ with $Q$ orthogonal, and it maps $t_i$ to $Q^{\mathsf T} t_i$. All distances between the points stay the same, so each partition has the same objective and k-means++ picks with the same probabilities.
2. The rows are $u_i = \sqrt{d_i / \operatorname{vol} A_j} \, q_j$ for $i \in A_j$. Their length $\sqrt{d_i / \operatorname{vol} A_j}$ is small when $d_i$ is small.
3. Each Lanczos step needs one product with $L_{\mathrm{sym}}$, which costs $O(nk)$ operations, and a few hundred steps give the eigenvectors that we need. A dense solver costs $O(n^3)$ operations and stores $n^2$ numbers.
:::

::: answer chk:spc-perturbation
1. The degree matrix and $W$ are both linear in the weights, so the Laplacian of $W_0 + W_1$ is $(D_0 + D_1) - (W_0 + W_1) = L_0 + E$.
2. $\lambda_{k + 1}(L_0)$ is the least nonzero eigenvalue among the groups, so it measures how well the worst group holds together. The gap satisfies $\delta \ge \lambda_{k + 1}(L_0) - \lVert E \rVert$, so a small $\lambda_{k + 1}(L_0)$ gives a small gap and a large bound.
3. Nothing, since the sine of an angle is at most 1 in any case.
:::

::: answer chk:spc-cheeger
1. For $a, b > 0$, $\frac{1}{\min(a, b)} \le \frac1a + \frac1b \le \frac{2}{\min(a, b)}$. Multiply by $w(S, \bar S)$ with $a = \operatorname{vol} S$ and $b = \operatorname{vol} \bar S$.
2. @prop:spc-sweep needs a support of volume at most $\operatorname{vol} V / 2$. The shift by the weighted median makes the supports of both $z^+$ and $z^-$ small enough, and it does not increase the Rayleigh quotient.
3. $0.01 \le \varphi(G) \le \sqrt{0.04} = 0.2$.
:::

## Exercises

::: solution exr:spc-path-laplacian
$D = \operatorname{diag}(1, 2, 2, 1)$. $L$ has the rows $(1, -1, 0, 0)$, $(-1, 2, -1, 0)$, $(0, -1, 2, -1)$, $(0, 0, -1, 1)$. $L_{\mathrm{sym}}$ has the diagonal 1, the entries $-1/\sqrt 2$ for the edges $\{1, 2\}$ and $\{3, 4\}$, and $-\frac12$ for $\{2, 3\}$. For $L_{\mathrm{rw}} g = \lambda g$, the first two rows read $g_1 - g_2 = \lambda g_1$ and $g_2 - (g_1 + g_3)/2 = \lambda g_2$. For $g = (a, b, b, a)$ they give $b = (1 - \lambda) a$ and $\lambda = 0$ or $\lambda = \frac32$. For $g = (a, b, -b, -a)$ they give $\lambda = \frac12$ or $\lambda = 2$. The eigenvectors are $(1, 1, 1, 1)$, $(2, 1, -1, -2)$, $(2, -1, -1, 2)$ and $(1, -1, 1, -1)$ for $0$, $\frac12$, $\frac32$, $2$. By @thm:spc-laplacians, $L_{\mathrm{sym}}$ has the same eigenvalues as $L_{\mathrm{rw}}$.
:::

::: solution exr:spc-conductance-hand
The degrees are 5 for the vertices 0, 2, 3, 7, 8, then 4 for 1, 4, 5, 6, 9, and 1 for the leaf, so $\operatorname{vol} V = 46$. The leaf has $\varphi = 1/1 = 1$. The right group has cut 2 and volume 22, so $\varphi = 2/22 = 1/11 = 0.0909$. The set $\{0, \dots, 4\}$ has cut 3, from the two bridges and the leaf, and volume 23, so $\varphi = 3/23 = 0.1304$. All three exceed $\lambda_2 / 2 = 0.0695$.
:::

::: solution exr:spc-star
The centre has degree $m$ and each leaf degree 1, so $M = D^{-1/2} W D^{-1/2}$ has the entries $1/\sqrt m$ between the centre and each leaf. A vector that is 0 at the centre and sums to 0 over the leaves has $M x = 0$, which gives the eigenvalue 1 of $L_{\mathrm{sym}} = I - M$ with multiplicity $m - 1$. On the span of the centre $e_c$ and the leaf indicator $v$, $M e_c = v / \sqrt m$ and $M v = \sqrt m \, e_c$. So $M$ has the eigenvalues $\pm 1$ there, and $L_{\mathrm{sym}}$ has 0 and 2. A set of $a$ leaves has cut $a$ and volume $a \le m$, so $\varphi = 1$. A set with the centre has a complement of leaves, with the same conductance. So $\varphi(K_{1, m}) = 1$.
:::

::: solution exr:spc-incidence
Row $e$ of $B$ has $+1$ at $i$ and $-1$ at $j$, so $(B f)_e = f_i - f_j$, and $f^{\mathsf T} B^{\mathsf T} \Omega B f = \sum_e w_e (f_i - f_j)^2$. Entry $(i, i)$ of $B^{\mathsf T} \Omega B$ is $\sum_{e \ni i} w_e = d_i$, and entry $(i, j)$ is $-w_{ij}$. So $B^{\mathsf T} \Omega B = L$, and the form is the sum over the edges.
:::

::: solution exr:spc-gershgorin
Row $i$ of $L_{\mathrm{rw}} = I - D^{-1} W$ has the diagonal entry 1 and the other entries $-w_{ij} / d_i$, whose absolute values add to 1. So each disc has centre 1 and radius 1, and it meets the real line in $[0, 2]$. The eigenvalues are real by @thm:spc-laplacians, so they lie in $[0, 2]$. For $L$ the disc of row $i$ has centre $d_i$ and radius $d_i$, which gives $[0, 2 d_{\max}]$.
:::

::: solution exr:spc-d-inner
$\langle L_{\mathrm{rw}} x, y \rangle_D = (D^{-1} L x)^{\mathsf T} D y = x^{\mathsf T} L y$, which is symmetric in $x$ and $y$ since $L$ is symmetric. So $L_{\mathrm{rw}}$ is self-adjoint for the inner product $\langle \cdot, \cdot \rangle_D$, and the spectral theorem in this inner product space gives real eigenvalues and a basis of eigenvectors that are orthonormal for it.
:::

::: solution exr:spc-bipartite
Let a component $C$ be bipartite with the parts $X$ and $Y$, and let $g = \mathbf{1}_X - \mathbf{1}_Y$. Each edge of $C$ has $(g_i - g_j)^2 = 4 = 2 g_i^2 + 2 g_j^2$, and the other edges give 0 on both sides. So $g^{\mathsf T} L g = 2 g^{\mathsf T} D g$, and $R(g) = 2$. The largest eigenvalue of $L_{\mathrm{sym}}$ is the maximum of $R(D^{-1/2} v)$, which is at most 2 and here equal to 2, so 2 is an eigenvalue. Conversely, let $R(g) = 2$. Equality in $(g_i - g_j)^2 \le 2 g_i^2 + 2 g_j^2$ means $(g_i + g_j)^2 = 0$, so $g_j = -g_i$ on each edge. On a component where $g$ is not 0 everywhere, $\lvert g \rvert$ is constant and positive, and the sets where $g > 0$ and $g < 0$ split it into two parts with no edge inside either.
:::

::: solution exr:spc-kway-ratio
1. The columns have disjoint supports and length 1. For column $j$, an edge gives $(h_{ij} - h_{lj})^2 = 1 / \lvert A_j \rvert$ when it joins $A_j$ to $\bar A_j$ and 0 otherwise. So $h_j^{\mathsf T} L h_j = w(A_j, \bar A_j) / \lvert A_j \rvert$, and the trace is the sum.
2. By @eq:eym-trace-max, the maximum of $\operatorname{tr}(H^{\mathsf T} (-L) H)$ is the sum of the $k$ largest eigenvalues of $-L$, which is $-(\lambda_1 + \dots + \lambda_k)$, attained at the eigenvectors.
3. $\lambda_1 = 0$, so $\operatorname{RatioCut} = \operatorname{tr}(H^{\mathsf T} L H) \ge \lambda_2 + \dots + \lambda_k$.
:::

::: solution exr:spc-kway-ncut
Now $h_j^{\mathsf T} D h_j = \operatorname{vol} A_j / \operatorname{vol} A_j = 1$ and the other entries of $H^{\mathsf T} D H$ are 0. As before, $h_j^{\mathsf T} L h_j = w(A_j, \bar A_j) / \operatorname{vol} A_j$. With $T = D^{1/2} H$, $T^{\mathsf T} T = I_k$ and $\operatorname{tr}(H^{\mathsf T} L H) = \operatorname{tr}(T^{\mathsf T} L_{\mathrm{sym}} T)$. @eq:eym-trace-max for $-L_{\mathrm{sym}}$ gives the bound $\lambda_1 + \dots + \lambda_k$ of $L_{\mathrm{sym}}$, with $\lambda_1 = 0$. The least value over all $T$ with orthonormal columns is attained at the eigenvectors, which is $U$.
:::

::: solution exr:spc-perturbation-rows
1. $\lVert \hat U - Z Q \rVert_F^2 = \operatorname{tr}(\hat U^{\mathsf T} \hat U) + \operatorname{tr}(Q^{\mathsf T} Z^{\mathsf T} Z Q) - 2 \operatorname{tr}(Q^{\mathsf T} Z^{\mathsf T} \hat U) = 2k - 2 \operatorname{tr}(R P^{\mathsf T} P \cos \Theta \, R^{\mathsf T}) = 2k - 2 \sum_i \cos \theta_i$. For $c \in [0, 1]$, $1 - c \le 1 - c^2$.
2. With $\theta_{\max}$ the largest angle, $\sum_i \sin^2 \theta_i \le k \sin^2 \theta_{\max} = k \lVert \sin \Theta \rVert^2 \le k \lVert E \rVert^2 / \delta^2$ by @thm:spc-perturbation.
3. If $N$ rows lie at distance $r$ or more, then $N r^2 \le \lVert \hat U - Z Q \rVert_F^2 \le 2k \lVert E \rVert^2 / \delta^2$.
:::

::: solution exr:spc-cheeger-tight
1. The vertices of $Q_d$ are the vectors $x \in \{0, 1\}^d$. For $s \subseteq \{1, \dots, d\}$ let $\chi_s(x) = (-1)^{\sum_{b \in s} x_b}$. Changing coordinate $b$ changes the sign of $\chi_s$ when $b \in s$, so $L \chi_s = 2 \lvert s \rvert \chi_s$. The graph is $d$-regular, so $L_{\mathrm{sym}} = L / d$ and $\lambda_2 = 2/d$. The set $\{x_1 = 0\}$ has $2^{d - 1}$ vertices, volume $d \, 2^{d - 1}$ and cut $2^{d - 1}$, so its conductance is $1/d = \lambda_2 / 2$. So $\varphi(Q_d) \le 1/d$, and the left side of @thm:spc-cheeger gives $\varphi(Q_d) \ge \lambda_2 / 2 = 1/d$.
2. The vectors $\cos(2 \pi j v / n)$ and $\sin(2 \pi j v / n)$ are eigenvectors of $L$ for $2 - 2 \cos(2 \pi j / n)$, and $L_{\mathrm{sym}} = L / 2$, so $\lambda_2 = 1 - \cos(2\pi/n)$. A set that is a union of $r \ge 1$ arcs has cut $2r \ge 2$, and the smaller side has volume at most $n$, so $\varphi \ge 2/n$, with equality for an arc of $n/2$ vertices. Since $\sqrt{2 \lambda_2} = 2 \sin(\pi/n)$, the ratio is $(2/n) / (2 \sin(\pi / n)) \to 1/\pi$.
:::

::: solution exr:spc-ncut-assoc
$\operatorname{vol} A = w(A, A) + w(A, B)$, so $w(A, B) / \operatorname{vol} A = 1 - w(A, A) / \operatorname{vol} A$, and the same for $B$. Adding gives $\operatorname{Ncut} = 2 - \operatorname{Nassoc}$. For the ratio cut no such identity holds: $\lvert A \rvert$ does not depend on the edges, and two splits with the same sizes and the same cut can differ greatly in the weights inside.
:::

::: solution exr:spc-ncut-walk
$(\pi P)_j = \sum_i (d_i / \operatorname{vol} V) (w_{ij} / d_i) = d_j / \operatorname{vol} V$, so $\pi$ is stationary. $\Pr(X_0 \in A, X_1 \in \bar A) = \sum_{i \in A} \sum_{j \in \bar A} (d_i / \operatorname{vol} V)(w_{ij} / d_i) = w(A, \bar A) / \operatorname{vol} V$, and $\Pr(X_0 \in A) = \operatorname{vol} A / \operatorname{vol} V$. So the first conditional probability is $w(A, \bar A) / \operatorname{vol} A$, the second is $w(A, \bar A) / \operatorname{vol} \bar A$, and their sum is $\operatorname{Ncut}(A, \bar A)$. The conductance $\varphi(A)$ is the larger of the two.
:::

::: hint exr:spc-karate-lanczos
With the start vector of @sec:spc-algorithm, 17 steps are enough. The error of $\lambda_2$ is $5.3 \cdot 10^{-10}$ after 16 steps and $3.0 \cdot 10^{-11}$ after 17. The vector converges more slowly, as @thm:arn-kaniel-paige leads us to expect: after 16 steps its largest entry error is $1.0 \cdot 10^{-5}$. The best sweep set is the officer's club with member 9, of conductance $10/76 = 0.1316$.
:::

::: hint exr:spc-moons-graph
Count the components first. A graph with more than two components splits a moon, and a graph with edges between the moons near their tips can join them. The Gaussian graph is always connected, so only the size of the weights between the moons matters.
:::

::: hint exr:spc-digits-variants
Use the Lanczos method with full reorthogonalization for each graph, with 200 steps, and check the residuals of the Ritz pairs. Find the clusters of the ones from the contingency table, as in @fig:spc-digits.
:::

::: hint exr:spc-blobs-gap
Compute the six least eigenvalues with a dense solver for each $\sigma$. For small $\sigma$ the graph falls apart into more than three pieces, and for large $\sigma$ the three groups merge.
:::

::: solution exr:spc-lean-ones
After `ext i`, the goal is row $i$ of $L \mathbf{1}$. The row formula turns it into $\sum_{j \sim i} (1 - 1)$, which `simp` reduces to 0.

```lean
import Mathlib.Combinatorics.SimpleGraph.LapMatrix

open Matrix

theorem spc_lap_ones {V : Type*} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj] :
    G.lapMatrix ℝ *ᵥ (fun _ => (1 : ℝ)) = 0 := by
  ext i
  rw [SimpleGraph.lapMatrix_mulVec_apply']
  simp
```
:::
