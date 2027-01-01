---
title: The fundamental theorem
---

The three dimensions of the cube, of Euclidean space and of the sphere are now within reach. Bricks give the upper bound, and the theorem on partitions gives the lower bound.

## Lebesgue's bricks

Chapter 4 began with a wall of bricks in which no point lies in four bricks (@sec:covd-opening). We now build such walls in each dimension and prove the count. For $k \in \mathbb{Z}^n$ let $\varepsilon_j \in \{ 0, 1 \}$ be the parity of $k_j$, and put
$$ s_i(k) = \sum_{j = i + 1}^{n} \varepsilon_j \, 2^{-(j - i)} \qquad (i = 1, \dots, n) . $$
So $s_n(k) = 0$, and $s_i(k)$ is the number with the binary digits $0.\varepsilon_{i+1} \varepsilon_{i+2} \dots \varepsilon_n$. It depends only on $k_{i+1}, \dots, k_n$, and $0 \le s_i(k) < 1$. The **brick** of $k$ is the closed cube
$$ B_k = \prod_{i=1}^{n} \bigl[ k_i + s_i(k), \; k_i + s_i(k) + 1 \bigr] . $$
For $n = 2$ the rows with odd $k_2$ are shifted by $\frac12$, as in the wall of Chapter 4. For $n = 3$ the layers with odd $k_3$ are shifted by $\frac12$ across the rows and by $\frac14$ along them.

::: lemma lem:eucd-bricks (Lebesgue's bricks) {lean="none: Mathlib has no order of a family of sets; not yet tied"}
Let $n \ge 1$. The bricks $B_k$, $k \in \mathbb{Z}^n$, cover $\mathbb{R}^n$, each point of $\mathbb{R}^n$ lies in at most $n + 1$ of them, and each bounded set meets only finitely many of them.
:::

The plan of the proof: we choose the coordinates $k_n, k_{n-1}, \dots, k_1$ of a brick that contains $x$ in this order. At each step there are one or two choices. Two choices arise only when $x_i - s_i$ is an integer, and the parities show that this happens for at most one of the partial choices at each step.

::: proof
Fix $x \in \mathbb{R}^n$. Since $s_i(k)$ depends only on $k_{i+1}, \dots, k_n$, we write $s_i(\tau)$ for a *tail* $\tau = (k_{i+1}, \dots, k_n)$. The point $x$ lies in $B_k$ exactly when for each $i$
$$ k_i \in Z_i(\tau) = \bigl[ x_i - s_i(\tau) - 1, \; x_i - s_i(\tau) \bigr] \cap \mathbb{Z}, \qquad \tau = (k_{i+1}, \dots, k_n) . $$
The set $Z_i(\tau)$ is not empty. It has two consecutive elements when $x_i - s_i(\tau)$ is an integer, and one element otherwise. Let $T_i$ be the set of the tails $(k_i, \dots, k_n)$ with $k_j \in Z_j(k_{j+1}, \dots, k_n)$ for $j = i, \dots, n$, and let $T_{n+1}$ hold only the empty tail. Each tail of $T_{i+1}$ extends to one or two tails of $T_i$, so all $T_i$ are nonempty. A tail of $T_1$ is a $k$ with $x \in B_k$, so the bricks cover $\mathbb{R}^n$.

We say that a tail $\tau \in T_{i+1}$ *branches* when $Z_i(\tau)$ has two elements. We claim that at most one tail of $T_{i+1}$ branches. Suppose that $\tau \ne \tau'$ both branch. Then $x_i - s_i(\tau)$ and $x_i - s_i(\tau')$ are integers, so $s_i(\tau) - s_i(\tau')$ is an integer. Both numbers lie in $[0, 1)$, so they are equal. Their binary digits are the parities, so $\tau_j$ and $\tau'_j$ have the same parity for each $j > i$. Let $j$ be the largest index with $\tau_j \ne \tau'_j$. The tails agree at the places after $j$, so $s_j(\tau) = s_j(\tau')$, and $\tau_j$ and $\tau'_j$ both lie in the same set $Z_j$. This set holds at most two consecutive integers, so $\lvert \tau_j - \tau'_j \rvert = 1$, and the parities differ. This contradiction proves the claim.

So $\lvert T_i \rvert \le \lvert T_{i+1} \rvert + 1$ for each $i$, and $\lvert T_{n+1} \rvert = 1$. Hence $\lvert T_1 \rvert \le n + 1$: the point $x$ lies in at most $n + 1$ bricks.

Finally, $B_k \subseteq \prod_i [k_i, k_i + 2]$. If a set lies in the cube $[-m, m]^n$ and meets $B_k$, then $-m - 2 \le k_i \le m$ for each $i$. There are finitely many such $k$.
:::

The count $n + 1$ is reached: in the plane the point $(\frac12, 1)$ lies in three bricks (@chk:eucd-fundamental). The grid of unit cubes $\prod_i [k_i, k_i + 1]$ has $2^n$ cubes at each corner, so it has order $2^n - 1$. The shifts bring the order down from $2^n - 1$ to $n$.

## The dimension of the cube

::: theorem thm:eucd-fundamental (The fundamental theorem of dimension theory) {lean="none: Mathlib has HasSmallInductiveDimensionLE and smallInductiveDimension, but no theorem on the dimension of Euclidean space; not yet tied"}
Let $n \ge 1$. For $X = I^n$, $X = \mathbb{R}^n$ and $X = S^n$,
$$ \operatorname{ind} X = \operatorname{Ind} X = \dim X = n . $$
If $K$ is a finite simplicial complex whose largest simplices have $n + 1$ vertices, where $n \ge 0$, then $\dim \lvert K \rvert = n$.
:::

::: proof
*The cube from above.* Let $\mathcal{U}$ be a finite open cover of $I^n$. The cube is closed and bounded, so it is compact (@thm:cpt-heine-borel) and sequentially compact (@thm:cpt-sequential-equivalence). So $\mathcal{U}$ has a Lebesgue number $\delta > 0$ (@thm:cpt-lebesgue-number). Choose an integer $N \ge 1$ with $\sqrt{n} / N < \delta$. By @lem:eucd-bricks, the sets $F_k = I^n \cap \frac1N B_k$ that are not empty are finitely many. They are closed, they cover $I^n$, and no point lies in more than $n + 1$ of them. Each has diameter at most $\sqrt{n}/N$. So a nonempty $F_k$ lies in the ball $B(x, \delta)$ about any of its points $x$, and so in a member of $\mathcal{U}$. The sets $F_k$ form a finite closed refinement of $\mathcal{U}$ of order at most $n$. The cube is metric, so it is normal (@thm:sax-metric-normal), and @lem:covd-shrink-order gives $\dim I^n \le n$. This is a second proof of @cor:covd-cube.

*The cube from below.* Suppose that $\dim I^n \le n - 1$. Since $n - 1 \ge 0$, @thm:covd-partitions applies to the $n$ pairs $(A_i, B_i)$ of opposite faces. It gives partitions $L_i$ between $A_i$ and $B_i$ with $L_1 \cap \dots \cap L_n = \varnothing$. This contradicts @thm:eucd-faces. So $\dim I^n = n$.

*Euclidean space.* The space $\mathbb{R}^n$ is metric, so it is normal. It is the union of the closed cubes $[-m, m]^n$, $m \ge 1$, and each of them is homeomorphic to $I^n$, so it has dimension $n$. The countable sum theorem (@thm:covd-countable-sum) gives $\dim \mathbb{R}^n \le n$. The closed subspace $I^n$ gives $\dim \mathbb{R}^n \ge n$ (@prop:covd-closed).

*The sphere.* The closed hemispheres $H_\pm = \{ x \in S^n : \pm x_{n+1} \ge 0 \}$ are closed and cover $S^n$. The map $x \mapsto (x_1, \dots, x_n)$ is a continuous bijection from $H_\pm$ onto $D^n$. The hemisphere is compact and $D^n$ is a Hausdorff space, so this map is a homeomorphism (@thm:tcpt-homeomorphism). By @lem:eucd-cube-ball, $H_\pm$ is homeomorphic to $I^n$, so $\dim H_\pm = n$. As for $\mathbb{R}^n$, the sum theorem and @prop:covd-closed give $\dim S^n = n$.

*The other dimensions.* The three spaces are separable metric spaces, so $\operatorname{ind} X = \operatorname{Ind} X = \dim X$ by @thm:indd-coincidence.

*Polyhedra.* By @lem:covd-polyhedron, $\dim \lvert K \rvert \le n$. For $n = 0$ the space $\lvert K \rvert$ is a nonempty finite set, of dimension $0$. Let $n \ge 1$, and let $\sigma = \{ v_0, \dots, v_n \}$ be a simplex of $K$. As in the proof of @lem:covd-polyhedron, the closed simplex $\lvert \sigma \rvert$ is homeomorphic to $D_n = \{ u \in [0, 1]^n : u_1 + \dots + u_n \le 1 \}$. This set contains the closed cube $[0, \frac1n]^n$, which is homeomorphic to $I^n$. The closed simplex is compact, so it is closed in the metric space $\lvert K \rvert$. By @prop:covd-closed, applied twice, $\dim \lvert K \rvert \ge \dim \lvert \sigma \rvert \ge n$.
:::

Dimension is a topological property (@def:covd-dim). So the theorem gives the invariance of dimension again.

::: corollary cor:eucd-invariance (Invariance of dimension) {lean="none: Mathlib has no invariance of dimension for Euclidean spaces; not yet tied"}
Let $n \ne m$ be positive integers. Then $I^n$ and $I^m$ are not homeomorphic, $\mathbb{R}^n$ and $\mathbb{R}^m$ are not homeomorphic, and $S^n$ and $S^m$ are not homeomorphic.
:::

::: proof
Homeomorphic spaces have the same covering dimension, and by @thm:eucd-fundamental the dimensions are $n$ and $m$.
:::

G5 proves the same statement by homology (@cor:exc-invariance-dimension), and Chapter 1 by Sperner's lemma (@cor:pean-invariance-dimension). The three proofs share one idea. Each needs a fact about $\mathbb{R}^n$ that fails for $\mathbb{R}^{n-1}$: here it is @thm:eucd-faces, whose proof rests on Brouwer's fixed point theorem.

::: check chk:eucd-fundamental
1. Let $n = 2$. Find all bricks $B_k$ that contain the point $(\frac12, 1)$.
2. Let $K$ consist of the three vertices and the three edges of a triangle, without the triangle itself. What is $\dim \lvert K \rvert$?
3. Which step of the proof of @thm:eucd-fundamental uses @thm:eucd-faces, and which step uses a Lebesgue number?
:::
