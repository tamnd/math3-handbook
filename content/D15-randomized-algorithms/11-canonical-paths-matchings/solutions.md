---
title: Solutions
---

## Check yourself

::: answer chk:canp-opening

1. The edge flips bit $3$, so by @ex:canp-cube-loads we need $y_1 y_2 = 11$, $x_3 = 0$ and $y_3 = 1$, with $x_1, x_2$ free. The pairs are $(000, 111)$, $(010, 111)$, $(100, 111)$ and $(110, 111)$.
2. Yes. Reverse the order of the bits in all words. This maps the new routes to the old ones and directed edges to directed edges, so each directed edge still carries $4$ routes.
:::

::: answer chk:canp-dirichlet

1. Here $\pi = \frac14$ and $Q(x, x \pm 1) = \frac1{16}$. The function changes only on the edges $12$ and $30$, so $\mathcal{E}(f) = \frac12 \cdot 4 \cdot \frac1{16} = \frac18$, and $\operatorname{Var}_\pi(f) = \frac14$. The ratio is $\frac12$, which equals $\gamma$ for this chain.
2. It gives $\lceil 100 \ln(4 \cdot 2^{20}) \rceil = \lceil 2200 \ln 2 \rceil = 1525$.
:::

::: answer chk:canp-paths

1. The change of the order of the sums. The inner sum over $t \in \Gamma_{xy}$ counts each transition once only if the path uses it at most once.
2. Here $\rho = \ell = 10$, so $1/(\rho \ell) = \frac1{100}$ and $1/(8 \rho^2) = \frac1{800}$. The true gap is $\frac1{10}$.
:::

::: answer chk:canp-monomer-dimer

1. The matchings are $\emptyset$, $\{01\}$ and $\{12\}$, and $m = 2$. The moves are the up moves from $\emptyset$, the down moves back to $\emptyset$, and the slides between $\{01\}$ and $\{12\}$, since the vertex $1$ is covered and the other end is free. Each move has the probability $\frac14$, and each state stays with probability $\frac12$.
2. At the first step $M \cup M' = M = I$, so $\eta = I \oplus F \oplus I = F = \{12, 34, 56, 70\}$.
:::

::: answer chk:canp-count

1. $P_6$ has $m = 5$ edges, so $m \lambda^* = 5$, and $r = 1 + \lceil \ln 5 / \ln \frac43 \rceil = 1 + \lceil 5.59 \rceil = 7$.
2. Here $X = (\lambda_0/\lambda_1)^{|M|} = 0^{|M|}$. This is $1$ for $|M| = 0$ and $0$ for $|M| \ge 1$.
:::

::: answer chk:canp-broder

1. From a perfect matching, the $3$ down moves. A near-perfect one has $5$ moves. They are the up move at $uv$, the $2$ slides along the edges from $u$ to covered vertices of $W$, and the $2$ slides along the edges from $v$ to covered vertices of $U$.
2. A cycle starts with a down move. From a near-perfect matching this gives $n - 2$ edges, which is not a state of the chain. The path between the holes starts with an edge of the perfect matching, so it needs no down move.
:::

::: answer chk:canp-dense

1. No. It has $n = 5$, and each vertex has $2 < \frac52$ neighbours. Its ratio $q = \frac{25}{2}$ is still at most $n^2 = 25$.
2. The graph is bipartite and $v \in W$, so the neighbours of $v$ lie in $U$. In case 2, $uv$ is not an edge, so they lie in $U - u$. The only holes of $N$ are $u$ and $v$, so every vertex of $U - u$ is covered.
:::

::: answer chk:canp-fails

1. The vertex $u$ has the only neighbour $a_1$, and $v$ has the only neighbour $b_1$. So $u a_1$ and $b_1 v$ lie in every perfect matching, and the two paths of the hexagon from $a_1$ to $b_1$ each keep one middle edge. With the holes $u, v$, the matching is one of the $2$ perfect matchings of the hexagon.
2. No. A side has $3k + 1$ vertices, and $u$ has $1 < (3k + 1)/2$ neighbours for every $k \ge 1$.
:::

## Exercises

::: solution exr:canp-two-state

1. $\pi = (b, a)/(a + b)$. The eigenvalues are $1$ and $1 - a - b$, so $\gamma = a + b$.
2. With $\Delta = f(0) - f(1)$ we get $\mathcal{E}(f) = \pi(0) a \Delta^2 = \frac{ab}{a + b} \Delta^2$ and $\operatorname{Var}_\pi(f) = \pi(0) \pi(1) \Delta^2 = \frac{ab}{(a + b)^2} \Delta^2$. The ratio is $a + b$.
3. The paths are the single steps, so $\ell = 1$. The load of $(0, 1)$ is $\pi(0) \pi(1) / (\pi(0) a) = \pi(1)/a = 1/(a + b)$, and the load of $(1, 0)$ is $\pi(0)/b = 1/(a + b)$.
:::

::: solution exr:canp-k3-dirichlet

1. $P = \frac12(J - I)$, where $J$ is the matrix of ones. Its eigenvalues are $1$ and $-\frac12$ twice, so $\gamma = \frac32$.
2. Four ordered pairs change $h$, each with $Q = \frac16$, so $\mathcal{E}(h) = \frac13$. Also $\operatorname{Var}_\pi(h) = \frac13 \cdot \frac23 = \frac29$. The ratio is $\frac32 = \gamma$, so $h$ attains the minimum.
3. The lazy chain has the eigenvalues $1, \frac14, \frac14$ and $\gamma = \frac34$. Its flow is half the old one, so $\mathcal{E}(h) = \frac16$ and the ratio is $\frac34$. @eq:canp-lazy-mixing applies to the lazy chain only. The first chain has a negative eigenvalue.
:::

::: solution exr:canp-square-routes

1. Here $\pi = \frac14$ and $Q(t) = \frac1{16}$, so the load of $t$ is the number of pairs whose route uses $t$. The step from $x$ to $x + 1$ carries $(x, x + 1)$, $(x, x + 2)$ and $(x - 1, x + 1)$. The step from $x + 1$ to $x$ carries only $(x + 1, x)$. So $\rho = 3$, and $\ell = 2$.
2. Each step carries its own pair and one pair at the distance $2$. For example, $0 \to 1$ carries $(0, 1)$ and $(0, 2)$, and $1 \to 0$ carries $(1, 0)$ and $(1, 3)$. So $\rho = 2$.
3. The bounds are $\rho \ell = 6$ and $4$, against the true $2$.
:::

::: solution exr:canp-p8

1. $I \oplus F$ is the whole path, listed from $0$, and $e_1 = 01 \in I$. The steps are the down move of $01$, then the slides $+12 - 23$, $+34 - 45$ and $+56 - 67$. The states are $\{01, 23, 45, 67\}$, $\{23, 45, 67\}$, $\{12, 45, 67\}$, $\{12, 34, 67\}$ and $\{12, 34, 56\}$.
2. Here $\tau = 0$. The names are $\{12, 34, 56\}$, $\{01, 34, 56\}$, $\{01, 23, 56\}$ and $\{01, 23, 45\}$. Each is a matching.
3. From $F$, the first edge $01$ is not in the start, so there is no down move. The steps are the slides $+01 - 12$, $+23 - 34$, $+45 - 56$ and the up move of $67$. Its states $\{01, 34, 56\}$, $\{01, 23, 56\}$ and $\{01, 23, 45\}$ do not occur in $\Gamma_{IF}$, so it is not the reverse.
:::

::: solution exr:canp-k22

1. $m_2 = 2$, $m_1 = 4$ and $q = 2 = n$.
2. The perfect matching $\{e_0, e_2\}$ moves to $\{e_0\}$ and $\{e_2\}$, and $\{e_1, e_3\}$ moves to $\{e_1\}$ and $\{e_3\}$. The state $\{e_0\}$ has the holes $2, 3$. It moves up to $\{e_0, e_2\}$, and by the slides along $e_1$ and $e_3$ to $\{e_1\}$ and $\{e_3\}$. The other single edges behave in the same way. So the sets $\{\{e_0\}, \{e_2\}, \{e_1, e_3\}\}$ and $\{\{e_1\}, \{e_3\}, \{e_0, e_2\}\}$ are joined completely, except that the two perfect matchings are not joined.
3. Each move has the probability $\frac18$, so $P = I - \frac18 L$, where $L$ is the Laplacian of this graph. Write $a, b$ for the values of a function on $\{e_0\}, \{e_2\}$ and on $\{e_1, e_3\}$, and $c, d$ for its values on $\{e_1\}, \{e_3\}$ and on $\{e_0, e_2\}$. The functions with $c = -a$ and $d = -b$ give the matrix with the rows $(5, 1)$ and $(2, 2)$, with the eigenvalues $(7 \pm \sqrt{17})/2$. The functions with $c = a$ and $d = b$ give $0$ and $3$, and the differences inside the pairs give $3$ twice. So the least positive eigenvalue of $L$ is $(7 - \sqrt{17})/2$, and $\gamma = (7 - \sqrt{17})/16 \approx 0.180$. The theorem gives only $1/(8 \cdot 4 \cdot 2 \cdot 9) = \frac1{576}$.
:::

::: solution exr:canp-p4-activities

1. $\lambda_1 = \frac13$, $\lambda_2 = \frac12$, $\lambda_3 = \frac34$, and then $\frac98$ is cut to $\lambda_4 = 1$, so $r = 4$. The formula gives $1 + \lceil \ln 3 / \ln \frac32 \rceil = 1 + \lceil 2.71 \rceil = 4 \le 2 + 3 \ln 3 \approx 5.30$.
2. $Z(\lambda) = 1 + 3\lambda + \lambda^2$, with $Z(0) = 1$, $Z(\frac13) = \frac{19}{9}$, $Z(\frac12) = \frac{11}{4}$, $Z(\frac34) = \frac{61}{16}$ and $Z(1) = 5$. The ratios $\frac9{19} \approx 0.47$, $\frac{76}{99} \approx 0.77$, $\frac{44}{61} \approx 0.72$ and $\frac{61}{80} \approx 0.76$ are all above $1/e \approx 0.37$, and their product is $\frac15$.
:::

::: solution exr:canp-sizes

1. Grid: $1 \cdot 44 \le 12^2$, $12 \cdot 56 = 672 \le 44^2$ and $44 \cdot 18 = 792 \le 56^2$. Cycle: $1 \cdot 9 \le 6^2$ and $6 \cdot 2 \le 9^2$.
2. $m_0 = 1$, and a matching with $2$ edges is a pair of edges, so $m_2 \le \binom{m_1}{2} \le m_1^2$.
3. The inequality says $m_{k+1}/m_k \le m_k/m_{k-1}$. So the ratios of consecutive terms do not increase. While they are above $1$ the terms increase. After the first ratio at most $1$, all later ratios are at most $1$, so the terms do not increase again. So the sequence does not decrease up to a largest term and does not increase after it.
:::

::: solution exr:canp-cycle-routes

1. Here $\pi = 1/n$ and $Q(t) = 1/(4n)$, so the load of $t$ is $4/n$ times the number of pairs through $t$. An upward step carries $d$ pairs at each distance $d < n/2$, and for even $n$ also $n/2$ pairs at the distance $n/2$. For even $n$ this is $\frac12 (\frac n2 - 1) \frac n2 + \frac n2 = \frac{n^2}{8} + \frac n4$ pairs, with the load $n/2 + 1$. A downward step carries fewer pairs. For odd $n$ both directions carry $(n^2 - 1)/8$ pairs, with the load $(n^2 - 1)/(2n)$. The longest route has $\lfloor n/2 \rfloor$ steps.
2. $\rho \ell$ is about $n^2/4$, and $1/\gamma = 2/(1 - \cos(2\pi/n))$ is about $n^2/\pi^2$, since $1 - \cos x$ is about $x^2/2$. The quotient tends to $\pi^2/4 \approx 2.47$.
:::

::: solution exr:canp-c6-transition

1. The component of $I \oplus F$ that contains the edge $01$ contains the vertex $0$, so it is treated first. The down move of $01$ can only be its first step, so the current matching is still the start.
2. The step occurs when $01$ is $e_1$ of its component. If $50 \notin F$, the component is a path with the end $0$, the least vertex. If $50 \in F$ and $12 \notin F$, it is a path with the end $1$, and its other end is larger. If $F$ contains $50$ and $12$, the component is the whole cycle for $F = \{12, 34, 50\}$, which qualifies, and for $F = \{12, 50\}$ it is a path whose end $3$ comes first. Of the $13$ matchings without $01$, all but $\{12, 50\}$ qualify. They are $\emptyset$, the five edges other than $01$, $\{23, 45\}$, $\{12, 45\}$, $\{12, 34\}$, $\{34, 50\}$, $\{23, 50\}$ and $\{12, 34, 50\}$.
3. $M \cup M' = I$ and $\tau = 0$, so $\eta = I \oplus F \oplus I = F$.
4. $\pi = \frac1{18}$ and $Q(t) = \frac1{12} \cdot \frac1{18}$, so the load is $12 \cdot 18^{-2} \cdot 12 \cdot 18 = 8$. The bound is $2 m \bar\lambda^2 = 12$. The program confirms that this transition has the largest load.
:::

::: solution exr:canp-even-cycle

1. The partner of the vertex $0$ is $1$ or $2n - 1$, and then the rest is forced.
2. A near-perfect matching with the holes $u, v$ is a perfect matching of the two arcs of the cycle between $u$ and $v$. For the distance $d$ these arcs are paths with $d - 1$ and $2n - d - 1$ vertices. A path has a perfect matching exactly when its number of vertices is even, and then it has exactly one.
3. The pairs at odd distance are the pairs of an even and an odd vertex, so there are $n \cdot n$ of them. So $m_{n-1} = n^2$ and $q = n^2/2$.
4. Each vertex has $2$ neighbours, so $C_{2n}$ is dense exactly when $n \le 4$. With $m = 2n$ the theorem gives $\gamma \ge 1/(4 n^2 (n^2 + 2)^2)$.
:::

::: solution exr:canp-knn

1. Perfect matchings are permutations, so $m_n = n!$. A near-perfect matching is fixed by its holes $u \in U$, $v \in W$ and a perfect matching of the rest, which is $K_{n-1, n-1}$. So $m_{n-1} = n^2 (n-1)!$ and $q = n$.
2. Each $uv$ is an edge, so $f_{u,v}(N) = N + uv$. Its image is the set of the $(n-1)!$ perfect matchings that contain $uv$, a share $1/n$ of all. So the bound is too large by the factor $n$.
3. With $m = n^2$ it gives $\gamma \ge 1/(8 n^3 (n + 1)^2)$.
:::

::: solution exr:canp-no-perfect

1. The vertices $u_1, \dots, u_{h+1}$ and $w_h, \dots, w_n$ have $h - 1$ neighbours, and the others have $h + 1$.
2. The set $S = \{u_1, \dots, u_{h+1}\}$ has $N(S) = \{w_1, \dots, w_{h-1}\}$, and $|N(S)| < |S|$. By Hall's theorem (@thm:hall) no matching covers $U$.
3. The check of Hall's condition. For $|S| = h + 1$ a vertex $w$ with $h - 1$ neighbours has $|N(w)| + |S| = n$, not more than $n$, so $w$ need not have a neighbour in $S$.
:::

::: solution exr:canp-grid
The function `TestGrid` of the package does this. The grid has $131$ matchings, with $1, 12, 44, 56, 18$ of the sizes $0$ to $4$, and $\gamma = 0.0954241014$. The canonical paths give $\rho = \frac{2232}{131} \approx 17.04$ and $\ell = 6$, so $1/(\rho \ell) \approx 0.0098$. The theorem gives $1/(2nm) = \frac1{216} \approx 0.0046$, about $20$ times below the true gap. The least eigenvalue is about $0.315$. It cannot be negative, because $P = \frac12 (I + K)$ for a stochastic matrix $K$ that is reversible for the same law, and the eigenvalues of $K$ lie in $[-1, 1]$.
:::

::: solution exr:canp-lean-matching
Each vertex of $M$ lies on exactly one edge of $M$, and each edge has two vertices. So $M$ has exactly $2 |E(M)|$ vertices, and these are among the $|V|$ vertices of $G$. In Lean, the sum of the degrees in $M$ is $2 |E(M)|$, and each degree is $1$. The code was checked with Lean 4.36.0 and Mathlib at the commit of [@mathlib2026].

```lean
import Mathlib

open SimpleGraph

open Classical in
theorem matching_two_mul_card_le {V : Type*} [Fintype V]
    {G : SimpleGraph V} {M : G.Subgraph} [Fintype M.verts]
    (h : M.IsMatching) :
    2 * M.coe.edgeFinset.card ≤ Fintype.card V := by
  have hv : M.verts.toFinset.card = 2 * M.coe.edgeFinset.card := by
    rw [← M.coe.sum_degrees_eq_twice_card_edges]
    rw [Finset.sum_congr rfl (g := fun _ => 1) (fun x _ => by
      rw [Subgraph.coe_degree]
      convert (Subgraph.isMatching_iff_forall_degree.1 h) x.1 x.2)]
    simp only [Finset.sum_const, smul_eq_mul, mul_one, Finset.card_univ]
    convert Set.toFinset_card M.verts
  rw [← hv]
  exact Finset.card_le_univ _
```
:::

::: solution exr:canp-flows

1. For every path $\Gamma$ from $x$ to $y$, the Cauchy-Schwarz step of the proof gives $(f(x) - f(y))^2 \le \ell_\phi \sum_{t \in \Gamma} df(t)^2$ when $\phi_{xy}(\Gamma) > 0$. Average this over $\Gamma$ with the law $\phi_{xy}$. This gives $(f(x) - f(y))^2 \le \ell_\phi \sum_t df(t)^2 \, \phi_{xy}(\{\Gamma : t \in \Gamma\})$. Multiply by $\pi(x) \pi(y)$, sum, and change the order of the sums as in the proof. The definition of $\rho_\phi$ then gives $\operatorname{Var}_\pi(f) \le \rho_\phi \ell_\phi \mathcal{E}(f)$.
2. An upward step now carries $\frac{n^2}{8} - \frac n4$ pairs at the distances below $n/2$, and half of $n/2$ pairs at the distance $n/2$, together $n^2/8$. The load is $\frac4n \cdot \frac{n^2}{8} = \frac n2$, and the downward steps give the same.
3. A system of single paths is the flow in which each law $\phi_{xy}$ is a point mass.
:::

::: solution exr:canp-trees

1. If $T' = T + e - f \ne T$ is a tree, then $e$ and $f$ are fixed by $T'$. So the probability is $\frac12 \cdot \frac1m \cdot \frac1{N-1}$. The chain is symmetric, so the uniform law is stationary.
2. Adding $e$ to a spanning tree closes exactly one cycle. This cycle is not inside the tree $U$, so it has an edge outside $U$. Removing an edge of the cycle keeps the graph connected with $N - 1$ edges, so the result is a spanning tree. Each step adds an edge of $U$ and removes an edge outside $U$, so the number of common edges with $U$ grows by $1$ at each step, and the states are distinct. The edges of $U$ are never removed, so the last state contains $U$ and equals $U$.
3. The route has $|U - T| \le N - 1$ steps.
4. Here $\pi = \frac1{16}$ and $Q(t) = \frac1{16} \cdot \frac1{36}$, so the load is $c \cdot \frac1{256} \cdot 576 = \frac94 c$. So $\rho = \frac{63}{4}$, $\ell = 3$ and $1/(\rho \ell) = \frac4{189} \approx 0.021$, about $5$ times below $\frac19$.
:::

::: solution exr:canp-mihail-vazirani

1. The graph is the octahedron, with $6$ vertices of degree $4$. A single vertex gives $4$. Two vertices give $\frac62$ or $\frac82$. Three vertices that form a triangle have $6$ edges to the rest, which gives $2$. Three other vertices give $\frac83$.
2. A permutation of the $n$ elements maps the graph to itself and shortest paths to shortest paths. The permutations act transitively on the directed edges, which are the triples of a set $A$, an $a \in A$ and a $b \notin A$. So all loads are equal. The distance from $A$ to $B$ is $|A - B|$, and $\sum_B |A - B| = r \binom{n-1}{r}$. There are $\binom nr r (n - r)$ directed edges. So the load is $\binom{n-1}{r}/(n - r) = \binom nr / n$.
3. All $|S| |S^c|$ units from $S$ to $S^c$ cross a directed edge from $S$ to $S^c$. So $|S| |S^c| \le e(S, S^c) \binom nr / n$, and $e(S, S^c)/|S| \ge n |S^c| / \binom nr \ge n/2$.
4. The $12$ trees that are paths have $7$ neighbours. The edge between the ends closes a $4$-cycle with $3$ choices, and the other two edges close triangles with $2$ choices each. The $4$ stars have $3 \cdot 2 = 6$ neighbours.
:::
