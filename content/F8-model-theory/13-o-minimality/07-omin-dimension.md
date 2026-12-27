---
title: Dimension and Euler characteristic
---

Can a definable bijection map a square onto a segment? Can it map an open interval onto a closed one? Bijections in the sense of set theory can do both. This section attaches two numbers to a definable set that every definable bijection keeps, continuous or not. Both are read off from a decomposition into cells.

::: definition def:omin-dimension (Dimension)
The **dimension of a definable set** $X \subseteq M^n$, $X \neq \emptyset$, is the largest $d$ such that $X$ contains a cell of dimension $d$. It is written $\dim X$. For the empty set we put $\dim \emptyset = -\infty$.
:::

## Dimension

The main point is that a box does not fit into a space of lower dimension.

::: lemma lem:omin-injection (Boxes and injective maps)
Let $d \geq 1$.

1. ($\mathrm{a}_d$) There is no definable injective map from a box in $M^d$ to $M^{d-1}$.
2. ($\mathrm{b}_d$) If $f$ is a definable injective map from a box in $M^d$ to $M^d$, then its image contains a box.
:::

::: proof
The box in $M^1$ is infinite and $M^0$ has one point, so ($\mathrm{a}_1$) holds.

($\mathrm{a}_d$) implies ($\mathrm{b}_d$): let $f \colon B \to M^d$ be injective, and write $f(B)$ as a union of cells $D_1, \dots, D_r$. By @lem:omin-boxes one of the sets $f^{-1}(D_i)$ contains a box $B_1$. Suppose that $D_i$ has a dimension $e < d$. Then $p_{D_i} \circ f \colon B_1 \to M^e$ is injective. With $d - 1 - e$ constant coordinates we get an injective map $B_1 \to M^{d-1}$, against ($\mathrm{a}_d$). So $D_i$ is open and contains a box.

($\mathrm{b}_d$) implies ($\mathrm{a}_{d+1}$): suppose that $f \colon B \times J \to M^d$ is injective, with a box $B \subseteq M^d$ and an interval $J$. For $t \in J$ let $P_t = f(B \times \{t\})$. These sets are disjoint, and by ($\mathrm{b}_d$) each contains a box. Let $P$ be their union, and for $q \in P$ let $h(q)$ be the $t$ with $q \in P_t$. Let $H$ be the set of all $q \in P$ such that $h$ is defined and constant on some box around $q$. It is definable, and $h(H) = J$. The function $h$ is locally constant on $H$, so it is constant on each definably connected component of $H$. By @cor:omin-components there are finitely many components, so $h(H)$ is finite, a contradiction.
:::

::: theorem thm:omin-dimension (Rules for the dimension)
Let $\mathfrak{M}$ be o-minimal, and let $X, Y \subseteq M^n$ and $Z \subseteq M^{m+n}$ be definable.

1. If $X \subseteq Y$, then $\dim X \leq \dim Y \leq n$. We have $\dim X = n$ if and only if $X$ contains a box.
2. $\dim (X \cup Y) = \max(\dim X, \dim Y)$. If a decomposition is compatible with $X$, then $\dim X$ is the largest dimension of its cells in $X$.
3. If $f \colon X \to M^k$ is definable, then $\dim f(X) \leq \dim X$. If $f$ is injective, the two are equal.
4. For each $d$ the set $Z(d) = \{x \in M^m : \dim Z_x = d\}$ is definable. If it is not empty, then the part of $Z$ over $Z(d)$ has the dimension $\dim Z(d) + d$.
:::

::: proof
Part 1 is clear from the definition, since the cells of dimension $n$ are the open ones, and each contains a box.

We claim: *if $g \colon B \to X$ is a definable injective map from a box $B \subseteq M^d$, and $X$ is a finite union of cells, then one of them has dimension $\geq d$.* By @lem:omin-boxes the set $g^{-1}(C)$ contains a box for one of the cells $C$. Let $e = \dim C$. The map $p_C \circ g$ is injective from this box to $M^e$. If $e < d$, constant coordinates give a contradiction to ($\mathrm{a}_d$).

2. A cell $C$ of dimension $d$ in $X$ gives such a map for $d$, namely $p_C^{-1}$ on a box in $p_C(C)$. So each finite union of cells that is equal to $X$ has a cell of dimension $\dim X$. For $X \cup Y$ take a decomposition compatible with $X$ and $Y$.

3. Let $f$ be injective. A cell $C \subseteq X$ of dimension $d$ gives the injective map $f \circ p_C^{-1}$ from a box in $M^d$ to $f(X)$, so $\dim f(X) \geq d$ by the claim. For $f^{-1}$ we get the other inequality. For other $f$ we use 4. Let $Z = \{(f(x), x) : x \in X\}$. The map $x \mapsto (f(x), x)$ is injective, so $\dim Z = \dim X$. The set $f(X)$ is the union of the sets $Z(d)$ with $0 \leq d \leq n$. By 4 each of them has dimension at most $\dim Z$.

4. Take a decomposition of $M^{m+n}$ compatible with $Z$. Let $C$ be one of its cells and $D$ its projection to $M^m$, which is a cell. By induction on $n$ the definition of a cell gives, for all $x \in D$,
$$ \dim C = \dim D + \dim C_x . \qquad (1) $$
By @cor:omin-uniform the sets $C_x$ are the cells of a decomposition of $M^n$ compatible with $Z_x$. So by 2 the number $\dim Z_x$ is the same for all $x \in D$. Hence $Z(d)$ is a union of cells $D$, and by (1) and 2 the part of $Z$ over $D$ has dimension $\dim D + d$. Take the maximum over the cells $D$ in $Z(d)$.
:::

So no definable bijection maps a square onto a segment, because the dimensions are $2$ and $1$. The proof uses no continuity. For an open interval and a closed one the dimensions agree, and we need a finer number.

## Euler characteristic

::: theorem thm:omin-euler (Euler characteristic)
Let $\mathfrak{M}$ be o-minimal, and let $X \subseteq M^n$ be definable.

1. Let $\mathcal{D}$ be a decomposition of $M^n$ compatible with $X$. The number
$$ E(X) = \sum_{C \in \mathcal{D}, \; C \subseteq X} (-1)^{\dim C} $$
does not depend on the choice of $\mathcal{D}$.
2. $E(X \cup Y) = E(X) + E(Y) - E(X \cap Y)$ for definable $X, Y \subseteq M^n$.
3. Let $A \subseteq M^m$ and $Z \subseteq A \times M^n$ be definable. Then $E(Z_x)$ takes finitely many values, each on a definable set. If $E(Z_x) = e$ for all $x \in A$, then $E(Z) = e \cdot E(A)$. In particular $E(A \times X) = E(A) E(X)$.
4. If there is a definable bijection $X \to Y$ with $Y \subseteq M^k$, then $E(X) = E(Y)$.
:::

The number $E(X)$ is the **Euler characteristic of a definable set** $X$. For the empty set it is $0$, and for a finite set it is the number of points.

::: proof
1. By $\mathrm{I}_n$ two decompositions have a common refinement, that is a decomposition compatible with all cells of both. So let $\mathcal{D}'$ be a refinement of $\mathcal{D}$, and let $C \in \mathcal{D}$. We show by induction on $n$ that the sum of $(-1)^{\dim C'}$ over all $C' \in \mathcal{D}'$ in $C$ is $(-1)^{\dim C}$. Let $C$ stand over the cell $D$ in $M^{n-1}$. The cells of $\mathcal{D}'$ in $C$ stand over cells $D' \subseteq D$ of the decomposition below $\mathcal{D}'$, and by induction $\sum_{D'} (-1)^{\dim D'} = (-1)^{\dim D}$.

If $C$ is a graph, then over each $D'$ stands exactly one cell in $C$, a graph with the dimension of $D'$. So the sum for $C$ is $(-1)^{\dim D} = (-1)^{\dim C}$. If $C$ is a band, then over $D'$ stand $k$ graphs and $k + 1$ bands in $C$, for some $k \geq 0$. Together they give $(k - (k + 1)) (-1)^{\dim D'}$. So the sum for $C$ is $-(-1)^{\dim D} = (-1)^{\dim C}$.

2. Take a decomposition compatible with $X$ and $Y$, and count.

3. Take a decomposition of $M^{m+n}$ compatible with $Z$ and $A \times M^n$. Let $D$ be a cell of the decomposition of $M^m$. By (1) and @cor:omin-uniform we have, for $x \in D$,
$$ E(Z_x) = \sum_{C} (-1)^{\dim C_x} , \qquad \sum_{C} (-1)^{\dim C} = (-1)^{\dim D} E(Z_x) , $$
where $C$ runs over the cells in $Z$ that stand over $D$. So $E(Z_x)$ is constant on $D$. If it is $e$ for all $x \in A$, the sum over all $D \subseteq A$ is $E(Z) = e \cdot E(A)$. For $Z = A \times X$ all fibers are $X$.

4. *Reduction to a change of coordinates.* Let $f \colon X \to Y$ be the bijection. Let $G \subseteq M^{n+k}$ be the set of all $(x, f(x))$ and $G' \subseteq M^{k+n}$ the set of all $(f(x), x)$. The fibers of $G$ over $X$ and of $G'$ over $Y$ are points, so 3 gives $E(G) = E(X)$ and $E(G') = E(Y)$. The set $G'$ arises from $G$ by a permutation of the coordinates. So it is sufficient to show that $E(S)$ does not change if two neighboring coordinates $i$ and $i + 1$ of a definable set $S \subseteq M^l$ are exchanged.

*Reduction to the plane.* Cut the space $M^{i-1}$ of the first coordinates into the sets on which $E(S_x)$ is constant. By 2 and 3 the number $E(S)$ is determined by these sets and the numbers $E(S_x)$. So it is sufficient to treat the sets $S_x$, and we may assume that $i = 1$. Now cut the plane of the first two coordinates into the sets $A_e = \{w \in M^2 : E(S_w) = e\}$. By 2 and 3 we have $E(S) = \sum_e e \cdot E(A_e)$. Let $\sigma(u, v) = (v, u)$. After the exchange the sum is $\sum_e e \cdot E(\sigma(A_e))$. So it is sufficient to show that $E(\sigma(A)) = E(A)$ for definable $A \subseteq M^2$, and by 2 only for the cells $A$ of a decomposition. We may also cut cells further.

*The plane.* For a point there is nothing to show. The set $\{a\} \times J$ with an interval $J$ is mapped to the graph of a constant function on $J$. Both have the number $-1$. Let $A$ be the graph of a continuous $f$ on an interval $I$. By @thm:omin-monotonicity we can cut $I$ into points and intervals such that $f$ is constant or strictly monotone on each interval. If $f$ is constant, we are in the last case. If $f$ is strictly monotone, then $f(I)$ is definably connected without least and largest element, so it is an interval. The set $\sigma(A)$ is the graph of the continuous function $f^{-1}$ on it. Both numbers are $-1$.

Let $A = (f, g)_I$ be a band. Then $E(A) = 1$. By further cuts of $I$ we may assume that each of $f$ and $g$ is infinite, constant or strictly monotone. For $y \in M$ let $A^y = \{x \in I : f(x) < y < g(x)\}$, which is the fiber of $\sigma(A)$ over $y$. The sets $\{x \in I : f(x) < y\}$ and $\{x \in I : y < g(x)\}$ are open, and with two points they contain all points between them. So $A^y$ has the same properties, and it is empty or an interval. Let $P$ be the set of all $y$ with $A^y \neq \emptyset$. It is the projection of the open definably connected set $A$, so it is an interval. By 3 we get $E(\sigma(A)) = (-1) \cdot E(P) = (-1)(-1) = 1$.
:::

::: example ex:omin-euler-numbers (Some numbers)

1. An open interval has $E = -1$, a closed interval $[a, b]$ has $1 - 1 + 1 = 1$, and a half-open interval has $0$. So no definable bijection connects two of these three sets. The whole line has $-1$, and $E(M^n) = (-1)^n$.
2. The unit circle consists of two points and two arcs, so $E = 2 - 2 = 0$. With the open region inside, the closed disc has $E = 2 - 2 + 1 = 1$.
3. The curve $y^2 = x^3 - x$ has the three points $(-1, 0)$, $(0, 0)$ and $(1, 0)$, and four arcs. So $E = 3 - 4 = -1$.
4. The map $x \mapsto x + 1$ maps $[0, \infty)$ injectively into itself. The part that is not reached is $[0, 1)$, and $E([0, 1)) = 0$, as it must be.
:::

@fig:omin-euler shows that a finer decomposition of the disc gives the same number.

::: figure fig:omin-euler {fig=f8-omin-euler width=0.85}
The closed unit disc in two decompositions. Left: $2$ points, $2$ arcs and $1$ open region give $2 - 2 + 1 = 1$. Right, with one more cut at $x = 0$: $4$ points, $5$ cells of dimension $1$ and $2$ open regions give $4 - 5 + 2 = 1$. The picture leaves out the cells outside the disc.
:::

::: pitfall
For the surfaces of topology the Euler characteristic of an open interval is often taken to be $1$, the same as for a point, since the interval can be shrunk to a point. The number $E$ is a different one: it gives $-1$ to an open interval. It counts, and it is additive, and continuous deformation does not keep it.
:::

The two numbers together say almost everything about the sets up to definable bijections, if the structure expands a real closed field: two definable sets with the same dimension and the same Euler characteristic have a definable bijection between them. @exr:omin-same-numbers proves this in dimension $1$.

::: check chk:omin-dimension

1. Compute $\dim X$ and $E(X)$ for the set $X$ of all $(x, y) \in \mathbb{R}^2$ with $xy = 0$.
2. Is there a definable bijection between the circle and the half-open interval $[0, 1)$ that is not excluded by dimension and Euler characteristic?
3. Show that $E(X \setminus \{a\}) = E(X) - 1$ for each $a \in X$, and compute $E$ for the plane without two points.
:::
