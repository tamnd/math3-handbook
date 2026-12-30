---
title: The Cantor set maps onto every compactum
---

The Hilbert curve maps $I$ onto $I^2$. A simpler map does the same job from the Cantor set $C$, and it needs no care at the joins, because $C$ has many gaps. This section shows that $C$ maps onto every nonempty compactum. Section 1.5 then fills the gaps of $C$ with paths and gets maps from $I$.

## The binary map

By @prop:cpt-cantor-digits, each $x \in C$ has exactly one expansion $x = \sum_{k \ge 1} a_k 3^{-k}$ with all $a_k \in \{0, 2\}$. We call the $a_k$ the digits of $x$. Two points $x \ne y$ of $C$ have a first place $k$ where their digits differ. They agree in the places before $k$, so they lie in one interval $I_u$ of $C_{k-1}$, of length $3^{1-k}$. They lie in the two different intervals $I_{u0}$ and $I_{u2}$ of $C_k$, which are $3^{-k}$ apart. So

$$ 3^{-k} \le \lvert x - y \rvert \le 3^{1-k} \qquad \text{when the first differing digit is at place } k . $$ {#eq:pean-cantor-distance}

::: definition def:pean-binary-map (Binary map) {lean="none: Mathlib has the map on binary sequences as Real.fromBinary; the tie waits for Math3/G27/Ch01Peano.lean"}
The binary map $c \colon C \to I$ is
$$ c \Big( \sum_{k \ge 1} a_k 3^{-k} \Big) = \sum_{k \ge 1} \frac{a_k}{2} \, 2^{-k} . $$
It replaces each digit $2$ by $1$ and reads the result in base $2$.
:::

The map $c$ is onto, since every $t \in I$ has a binary expansion. It is continuous: if $\lvert x - y \rvert < 3^{-n}$, then by @eq:pean-cantor-distance the first $n$ digits of $x$ and $y$ agree, so $\lvert c(x) - c(y) \rvert \le \sum_{k > n} 2^{-k} = 2^{-n}$. It is not injective: $c(\tfrac13) = c(0.0222\dots) = 0.0111\dots = \tfrac12$ and $c(\tfrac23) = c(0.2) = 0.1 = \tfrac12$, in bases $3$ and $2$. In general $c$ takes the same value at the two ends of each gap of $C$. @fig:pean-cantor-map shows it.

::: figure fig:pean-cantor-map {fig=g27-pean-cantor-map width=0.9}
The binary map $c$ on the first three levels. Each interval of $C_3$ above maps onto the dyadic interval of length $\tfrac18$ below with the same word, where the digit $2$ becomes $1$. The two ends of each gap of $C$ go to the same point.
:::

With two coordinates we split the digits by the odd and the even places:

$$ \lambda(x) = \Big( \sum_{k \ge 1} \frac{a_{2k-1}}{2} 2^{-k}, \ \sum_{k \ge 1} \frac{a_{2k}}{2} 2^{-k} \Big) . $$ {#eq:pean-lebesgue-map}

Each coordinate is continuous by the same estimate, and $\lambda$ maps $C$ onto $I^2$, since we can choose the odd and even digits freely. This is the map from which Lebesgue built his curve in 1904 [@lebesgue1904, pp. 44-45]; Section 1.5 completes it. A split of the digits into infinitely many subsequences maps $C$ onto $Q$ in the same way.

## Retracts of the Cantor set

On $C$ we use a second metric. For $x \ne y$ in $C$ let $\rho(x, y) = 2^{-k}$, with $k$ the first place where the digits differ, and let $\rho(x, x) = 0$. If $x$ and $y$ agree in the first $k - 1$ places, and $y$ and $z$ do too, then so do $x$ and $z$. So

$$ \rho(x, z) \le \max \{ \rho(x, y), \rho(y, z) \} . $$ {#eq:pean-ultrametric}

So $\rho$ is a metric. By @eq:pean-cantor-distance, $\lvert x - y \rvert < 3^{-n}$ implies $\rho(x, y) < 2^{-n}$, and $\rho(x, y) < 2^{-n}$ implies $\lvert x - y \rvert \le 3^{-n}$. So the two metrics give the same topology. From @eq:pean-ultrametric we also get: if $\rho(x, y) < \rho(y, z)$, then $\rho(x, z) = \rho(y, z)$. Indeed $\rho(x, z) \le \rho(y, z)$, and $\rho(y, z) \le \max \{ \rho(y, x), \rho(x, z) \}$ forces $\rho(y, z) \le \rho(x, z)$.

::: lemma lem:pean-cantor-retract (Closed sets of the Cantor set are retracts) {lean="none: Mathlib has it for the space of binary sequences as exists_retractionCantorSet; the tie waits for Math3/G27/Ch01Peano.lean"}
Let $F$ be a nonempty closed subset of $C$. There is a map $r \colon C \to F$ with $r(y) = y$ for all $y \in F$.
:::

::: proof
For $x \in C$ let $\delta(x) = \inf \{ \rho(x, y) : y \in F \}$. The infimum is attained. If it is $0$, then $x$ is a limit of points of $F$, so $x \in F$, and $\rho(x, x) = 0$. If it is positive, then all values $\rho(x, y)$ with $y \in F$ lie in the finite set of powers $2^{-k}$ that are at least $\delta(x)$, so the least of them is attained. Let $N(x) = \{ y \in F : \rho(x, y) = \delta(x) \}$. This is $F$ intersected with the closed ball $\{ y : \rho(x, y) \le \delta(x) \}$, so it is a nonempty closed subset of $C \subseteq \mathbb{R}$. Let $r(x)$ be the least real number in $N(x)$. If $x \in F$ then $\delta(x) = 0$, $N(x) = \{ x \}$ and $r(x) = x$.

Let $x \notin F$, and let $\rho(x, x') < \delta(x)$. For each $y \in F$ we have $\rho(x, x') < \delta(x) \le \rho(x, y)$, so $\rho(x', y) = \rho(x, y)$ by the rule after @eq:pean-ultrametric. So $\delta(x') = \delta(x)$, $N(x') = N(x)$ and $r(x') = r(x)$. The map $r$ is constant near $x$, so it is continuous at $x$.

Let $x \in F$, and let $\rho(x, x') < 2^{-n}$. Then $\delta(x') \le \rho(x', x) < 2^{-n}$, and $\rho(x', r(x')) = \delta(x') < 2^{-n}$. By @eq:pean-ultrametric, $\rho(x, r(x')) < 2^{-n}$. So $r$ is continuous at $x$.
:::

For $F = \{ 0 \} \cup ([\tfrac23, 1] \cap C)$, the map $r$ sends $[0, \tfrac13] \cap C$ to $0$, since a point there is closer to $0$ than to the points with first digit $2$. The lemma fails for $I$ in place of $C$: a retraction of $I$ onto $\{ 0, 1 \}$ would map the connected space $I$ onto a space with two components.

## The theorem of Alexandroff and Hausdorff

::: theorem thm:pean-alexandroff-hausdorff (Alexandroff and Hausdorff) {lean="none: Mathlib has it as exists_nat_bool_continuous_surjective_of_compact; the tie waits for Math3/G27/Ch01Peano.lean"}
Every nonempty compact metric space $X$ is a continuous image of the Cantor set.
:::

::: proof
*A tree of closed sets.* We attach a nonempty closed set $A_v \subseteq X$ to each node $v$ of a tree, with the root at level $0$ and $A_{\text{root}} = X$. Let $v$ be a node at level $k$. The open balls of radius $2^{-k-2}$ cover the compact space $X$, so finitely many of them do. Their closures have diameter at most $2^{-k-1}$. The nonempty sets among their intersections with $A_v$ are the sets of the children $v_0, \dots, v_{m-1}$ of $v$, with $m \ge 1$. They are closed, they lie in $A_v$, they cover $A_v$, and they have diameter at most $2^{-k-1}$. Each level has finitely many nodes.

*Codes.* We code the child $v_j$ by the block of digits $2 2 \dots 2 0$ with $j$ twos. A path from the root down the tree, through nodes $v^1, v^2, \dots$ with $v^k$ at level $k$, gives the sequence of digits in which the blocks of $v^1, v^2, \dots$ follow one another. This sequence is the digit sequence of a point of $C$, and the path is read back from it, because each block ends at its first $0$. Let $K \subseteq C$ be the set of the points coded by paths. It is nonempty, since each node has a child.

*$K$ is closed.* Let $L_k$ be the sum, over the levels $1, \dots, k$, of the longest block at that level; it is finite. Let $x_n \in K$ converge to $x \in C$. For large $n$ the first $L_k$ digits of $x_n$ and $x$ agree. The first $k$ blocks of $x_n$ lie in these places, so $x$ starts with the same $k$ blocks, along a path of the tree. As $k$ is arbitrary, $x \in K$.

*The map.* For $x \in K$ with path $v^1, v^2, \dots$, the sets $A_{v^k}$ are nonempty, closed, nested, and of diameter at most $2^{-k}$. In the compact space $X$ they meet in exactly one point, and we call it $\varphi(x)$. If $x, x' \in K$ agree in the first $L_k$ digits, then they have the same first $k$ blocks, and $\varphi(x), \varphi(x') \in A_{v^k}$ are at distance at most $2^{-k}$. So $\varphi$ is continuous. For $p \in X$, choose at each level a child whose set contains $p$; the code $x$ of this path has $\varphi(x) = p$. So $\varphi$ maps $K$ onto $X$.

Let $r \colon C \to K$ be the retraction of @lem:pean-cantor-retract. Then $\varphi \circ r$ maps $C$ continuously onto $X$.
:::

::: remark rem:pean-cantor-route (A second proof)
By @thm:metz-urysohn, $X$ embeds in $I^{\mathbb{N}}$, whose product topology is the topology of the metric of $Q$. Let $e \colon X \to Q$ be the embedding and $s \colon C \to Q$ the map from the split of digits. With a retraction $r$ of $C$ onto the closed set $s^{-1}(e(X))$, the map $e^{-1} \circ s \circ r$ maps $C$ onto $X$. Mathlib takes this route, with binary sequences in place of $C$ and `cantorToHilbert` in place of $s$.
:::

So every nonempty compactum is a quotient of $C$, and continuous maps onto a space say nothing about its dimension.

::: check chk:pean-alexandroff-hausdorff
1. Find $\lambda(\tfrac14)$, where $\tfrac14 = 0.0202\dots$ in base $3$.
2. In the proof of @thm:pean-alexandroff-hausdorff, why can the digits of a code be cut into blocks in only one way?
3. Let $F = \{ 0, 1 \} \subseteq C$. Describe the retraction $r$ of @lem:pean-cantor-retract.
:::
