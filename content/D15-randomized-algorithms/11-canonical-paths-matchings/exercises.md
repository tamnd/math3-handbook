---
title: Exercises
---

::: exercise exr:canp-two-state {level=1}
Let $0 < a, b < 1$, and let $P$ be the chain on $\{0, 1\}$ with $P(0, 1) = a$ and $P(1, 0) = b$.

1. Find $\pi$, and show that $\gamma = a + b$.
2. Show that $\mathcal{E}(f)/\operatorname{Var}_\pi(f) = a + b$ for every $f$ that is not constant.
3. Take the only possible canonical paths. Show that $\rho \ell = 1/(a + b)$, so that @thm:canp-canonical-paths is sharp here.
:::

::: exercise exr:canp-k3-dirichlet {level=1}
On the triangle $K_3$, the chain moves from each vertex to each of the two others with probability $\frac12$.

1. Find the eigenvalues of $P$, and $\gamma$.
2. For the indicator function $h$ of one vertex, find $\mathcal{E}(h)$ and $\operatorname{Var}_\pi(h)$, and check @prop:canp-variational.
3. Do the same for the lazy chain $\frac12(I + P)$. Which of the two chains does @eq:canp-lazy-mixing apply to?
:::

::: exercise exr:canp-square-routes {level=1}
Take the lazy walk on the cycle $C_4$ with the states $0, 1, 2, 3$, with the probability $\frac14$ for each step to a neighbour.

1. Route each pair by a shortest path, and the two pairs at distance $2$ always in the direction of increasing numbers modulo $4$. Show that $\rho = 3$ and $\ell = 2$.
2. Now route the pair $(x, x + 2)$ through $x + 1$ if $x$ is even and through $x - 1$ if $x$ is odd. Show that $\rho = 2$.
3. Compare the bounds $\rho \ell$ of parts 1 and 2 with the true value $1/\gamma = 2$.
:::

::: exercise exr:canp-p8 {level=1}
Take the path $P_8$ with the vertices $0, 1, \dots, 7$ and the edges $i(i+1)$. Let $I = \{01, 23, 45, 67\}$ and $F = \{12, 34, 56\}$.

1. Write down the canonical path $\Gamma_{IF}$ of @sec:canp-monomer-dimer. Which kind of move is each step?
2. Find the name $\eta$ at each step, and check that it is a matching.
3. Write down $\Gamma_{FI}$. Is it the path $\Gamma_{IF}$ in the reverse order?
:::

::: exercise exr:canp-k22 {level=1}
Take the graph $K_{2,2}$, which is the cycle $C_4$ with the edges $e_0 = 01$, $e_1 = 12$, $e_2 = 23$, $e_3 = 30$.

1. Find $m_2$, $m_1$ and $q$.
2. Draw the transitions of the Broder chain between its $6$ states, and show that its graph is $K_{3,3}$ minus one edge.
3. Show that $\gamma = (7 - \sqrt{17})/16$. Compare this with the bound of @thm:canp-broder.
:::

::: exercise exr:canp-p4-activities {level=1}
Take the path $P_4$, with $n = 4$, $m = 3$ and $\lambda^* = 1$.

1. Find the activities of @prop:canp-activity-steps, and $r$. Check the formula for $r$ and its upper bound.
2. Find $Z(\lambda)$ and the $r$ ratios $Z(\lambda_{i-1})/Z(\lambda_i)$. Check that each ratio is at least $1/e$ and that their product is $1/Z(1)$.
:::

::: exercise exr:canp-sizes {level=1}

1. The $3 \times 3$ grid graph has $1, 12, 44, 56, 18$ matchings with $0, 1, 2, 3, 4$ edges. The cycle $C_6$ has $1, 6, 9, 2$. Check @lem:canp-log-concave for both.
2. Prove $m_0 m_2 \le m_1^2$ for every graph without @lem:canp-log-concave.
3. Show that a sequence of positive numbers with $m_{k-1} m_{k+1} \le m_k^2$ for all $k$ does not decrease up to a largest term and does not increase after it.
:::

::: exercise exr:canp-cycle-routes {level=2}
Take the lazy walk on the cycle $C_n$, $n \ge 4$, with the probability $\frac14$ for each step to a neighbour, and route each pair by a shortest path. When $n$ is even, route the pairs at distance $n/2$ in the direction of increasing numbers.

1. Show that $\rho = n/2 + 1$ for even $n$ and $\rho = (n^2 - 1)/(2n)$ for odd $n$, and that $\ell = \lfloor n/2 \rfloor$.
2. The gap is $\gamma = (1 - \cos(2\pi/n))/2$. Show that the bound $1/\gamma \le \rho \ell$ is too large by a factor that tends to $\pi^2/4$.
:::

::: exercise exr:canp-c6-transition {level=2}
Take the Jerrum-Sinclair chain on the cycle $C_6$ with the edges $01, 12, 23, 34, 45, 50$, and $\lambda = 1$. Let $I = \{01, 23, 45\}$ and let $t$ be the down move from $I$ to $I - 01$.

1. Show that every pair whose canonical path uses $t$ has the start $I$.
2. Show that $\Gamma_{IF}$ uses $t$ for exactly $12$ matchings $F$, and list them.
3. Show that $\eta_t(I, F) = F$ for each of them.
4. Show that the load of $t$ is $8$, and compare it with the bound of @thm:canp-monomer-dimer.
:::

::: exercise exr:canp-even-cycle {level=2}
Let $n \ge 2$, and take the cycle $C_{2n}$.

1. Show that $m_n = 2$.
2. Show that two vertices $u \ne v$ are the holes of a near-perfect matching exactly when their distance along the cycle is odd, and that the matching is then unique.
3. Conclude that $m_{n-1} = n^2$ and $q = n^2/2$.
4. For which $n$ is $C_{2n}$ dense in the sense of @sec:canp-dense? What does @thm:canp-broder give for the gap?
:::

::: exercise exr:canp-knn {level=2}
Take the complete bipartite graph $K_{n,n}$ with $n \ge 2$.

1. Show that $m_n = n!$, $m_{n-1} = n^2 (n-1)!$ and $q = n$.
2. In the proof of @prop:canp-dense-ratio, find the image of $f_{u,v}$ and its size. By which factor is $m_{n-1} \le n^2 m_n$ too large here?
3. What does @thm:canp-broder give for the gap?
:::

::: exercise exr:canp-no-perfect {level=2}
Let $n \ge 4$ be even and $h = n/2$. Take the sides $U = \{u_1, \dots, u_n\}$ and $W = \{w_1, \dots, w_n\}$. Join $u_i$ to $w_j$ when $i \le h + 1$ and $j \le h - 1$, and when $i > h + 1$ and $j > h - 1$.

1. Show that each vertex has at least $n/2 - 1$ neighbours.
2. Show that the graph has no perfect matching.
3. Which step of the proof of @prop:canp-dense-ratio fails for this graph?
:::

::: exercise exr:canp-grid {level=2 compute=true}
Write a program that lists the matchings of a graph, builds the transition matrix of the Jerrum-Sinclair chain, and computes the load of each transition under the canonical paths of @sec:canp-monomer-dimer. The package of this chapter can serve as a start.

1. Take the $3 \times 3$ grid graph, with $9$ vertices and $12$ edges, and $\lambda = 1$. Find the number of matchings and the spectral gap of the chain.
2. Find $\rho$ and $\ell$, and compare $1/(\rho \ell)$ and the bound of @thm:canp-monomer-dimer with the true gap.
3. Find the least eigenvalue of the chain. Why can it not be negative?
:::

::: exercise exr:canp-lean-matching {level=2 lean=true}
A matching of a graph with the finite vertex set $V$ has at most $|V|/2$ edges. Prove this on paper, and then in Lean. In Mathlib, a subgraph $M$ of $G$ is a matching when each of its vertices lies on exactly one edge of $M$.

```lean
import Mathlib

open SimpleGraph

open Classical in
theorem matching_two_mul_card_le {V : Type*} [Fintype V]
    {G : SimpleGraph V} {M : G.Subgraph} [Fintype M.verts]
    (h : M.IsMatching) :
    2 * M.coe.edgeFinset.card ≤ Fintype.card V := by
  sorry
```
:::

::: exercise exr:canp-flows {level=3}
A *flow* gives, for each ordered pair $(x, y)$ of different states, a probability law $\phi_{xy}$ on the paths from $x$ to $y$ in the sense of @def:canp-canonical-path. Its congestion is
$$
\rho_\phi = \max_t \frac{1}{Q(t)} \sum_{x \ne y} \pi(x) \pi(y) \,
    \phi_{xy}(\{\Gamma : t \in \Gamma\}) ,
$$
and $\ell_\phi$ is the largest length of a path with positive weight.

1. Prove that $1/\gamma \le \rho_\phi \ell_\phi$ for a reversible irreducible chain. Start from the proof of @thm:canp-canonical-paths, and average over the paths of each pair.
2. On the lazy walk of @exr:canp-cycle-routes with $n$ even, send each pair at distance $n/2$ half along each direction. Show that $\rho_\phi = n/2$.
3. Sinclair states the flow form of his bounds [@sinclair1992, Section 4]. Why is the least congestion of a flow never larger than that of the best system of single paths?
:::

::: exercise exr:canp-trees {level=3}
Let $H$ be a connected graph with $N$ vertices and $m$ edges. The exchange chain on the spanning trees of $H$ stays with probability $\frac12$. Else it chooses an edge $e$ of $H$ and an edge $f$ of the current tree $T$ uniformly, and it moves to $T + e - f$ if this is a spanning tree other than $T$.

1. Show that each move has the probability $1/(2m(N - 1))$, and that the uniform law is stationary.
2. From $T$ to $U$, add the edges of $U - T$ in a fixed order. Each added edge closes a cycle in the current tree. Remove the least edge of this cycle that is not in $U$. Show that such an edge exists, that each state is a spanning tree, and that the states are distinct.
3. Show that $\ell \le N - 1$.
4. For $H = K_4$ there are $16$ spanning trees. Show that $\rho = \frac94 c$, where $c$ is the largest number of pairs whose routes use one transition. A program finds $c = 7$. Compare the bound of @thm:canp-canonical-paths with the true gap $\frac19$.
:::

::: exercise exr:canp-mihail-vazirani {level=3}
The *bases graph* of a matroid joins two bases $B, B'$ when $|B \oplus B'| = 2$. Its *edge expansion* is the least value of $e(S, S^c)/|S|$ over the sets $S$ of bases that contain at least one and at most half of all bases. Here $e(S, S^c)$ is the number of edges from $S$ to its complement.

1. The bases of the uniform matroid of rank $2$ on $4$ elements are the $2$-subsets of $\{1, 2, 3, 4\}$. Show that the edge expansion is $2$.
2. Let $1 \le r \le n - 1$, and take the $r$-subsets of an $n$-set as bases. For each ordered pair $(A, B)$, spread one unit evenly over the shortest paths from $A$ to $B$. Show that each directed edge carries the same load, and that this load is $\binom{n}{r}/n$.
3. Conclude that the edge expansion of this bases graph is at least $n/2$.
4. A search over all sets gives the edge expansion $\frac94$ for the $16$ spanning trees of $K_4$. Check that each single tree has at least $6$ neighbours in the bases graph.
:::
