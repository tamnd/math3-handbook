---
title: Solutions
---

## Check yourself

::: answer chk:pean-opening
1. Here $t_1 = 1$ and $t_2 = 2$. The exponent of $k$ in $a_1$ is an empty sum, so $a_1 = t_1 = 1$. The exponent in $b_1$ is $t_1 = 1$, so $b_1 = k(2) = 0$. So $P(t)$ lies in the square $[\tfrac13, \tfrac23] \times [0, \tfrac13]$.
2. No. If $g \colon I^2 \to I$ were a continuous bijection, it would be a homeomorphism by @thm:tcpt-homeomorphism, since $I^2$ is compact and $I$ is Hausdorff. Then $g^{-1}$ would be a continuous bijection of $I$ onto $I^2$, which @prop:pean-no-bijection excludes.
:::

::: answer chk:pean-hilbert
1. The time $\tfrac34$ is the start of $J_3$, so $H(\tfrac34) = w_3(H(0)) = w_3(0, 0) = (1, \tfrac12)$. The value at $0.111\dots$ is the fixed point $(0, 1)$ of $w_1$, so $H(\tfrac{1}{12}) = w_0(0, 1) = (\tfrac12, 0)$.
2. The map $H$ is continuous and $I$ is compact, so $H(I)$ is compact. A compact subset of the Hausdorff space $I^2$ is closed.
3. No. The proof of @prop:pean-no-bijection works for the circle, since the circle minus one point is connected. Yes for $[0, 1)$: the map $t \mapsto (\cos 2 \pi t, \sin 2 \pi t)$ is a continuous bijection of $[0, 1)$ onto the circle. Here $[0, 1)$ is not compact, so @thm:tcpt-homeomorphism does not apply.
:::

::: answer chk:pean-alexandroff-hausdorff
1. The digits of $\tfrac14$ are $0$ at the odd places and $2$ at the even places. So $\lambda(\tfrac14) = (0, \sum_{k \ge 1} 2^{-k}) = (0, 1)$.
2. The $0$ marks the end of a block, so the digits can be cut into blocks in only one way, and the path is read back from them. A block of the form $0 2 \dots 2$ would not mark its end. Also each sequence of blocks has infinitely many digits $0$, so it is the digit sequence of a point of $C$.
3. A point $x \in [0, \tfrac13] \cap C$ has first digit $0$, so $\rho(x, 0) \le \tfrac14 < \tfrac12 = \rho(x, 1)$ when $x \ne 0$, and $r(x) = 0$. In the same way $r(x) = 1$ for $x \in [\tfrac23, 1] \cap C$. So $r$ is $0$ on the left half of $C$ and $1$ on the right half.
:::

::: answer chk:pean-peano-continua
1. The function $f$ rises from $0$ to $1$, falls to $\tfrac12$ and rises to $2$. A minimal $K_0$ has no two points $s < t$ with $f(s) = f(t)$ and a point of $K_0$ between them, so $f$ is injective on $K_0$ up to the ends of the gaps. One choice is $K_0 = [0, \tfrac16] \cup [\tfrac23, 1]$, with $f(\tfrac16) = f(\tfrac23) = \tfrac12$. Then $g = f$ on $K_0$, and $g = \tfrac12$ on $[\tfrac16, \tfrac23]$. The map $g$ rises from $0$ to $2$, its fibres are points or the interval $[\tfrac16, \tfrac23]$, and $g(I) = [0, 2]$. The set $K_0$ is not unique: for each $\sigma \in [\tfrac16, \tfrac13]$, the set $[0, \sigma] \cup [\tau, 1]$ with $\tau = \tfrac23 + \tfrac29 (3 \sigma - \tfrac12)$ is also minimal, since $f(\sigma) = f(\tau) = 3 \sigma$.
2. If $g(0) = g(1)$, then the fibre of $g(0)$ is an interval that contains $0$ and $1$, so $g$ is constant and $Y$ is one point. A point is not an arc. In the proof, $Y \setminus \{ g(0) \}$ would be empty, and there would be no points $z_k$.
3. Yes in both cases. The map $t \mapsto (\cos 2 \pi t, \sin 2 \pi t)$ maps $I$ onto the circle. For two circles that meet in one point $p$, run around the first circle from $p$ on $[0, \tfrac12]$ and around the second on $[\tfrac12, 1]$. Both spaces are Hausdorff images of $I$, so they are Peano continua by @prop:pean-hausdorff-image, and arcwise connected by @thm:pean-arcwise.
:::

::: answer chk:pean-hahn-mazurkiewicz
1. In @lem:pean-small-paths, step 1 takes connected open sets $V_x$ inside small balls. The proof of the converse uses the lemma through @lem:pean-small-arcs, and @thm:pean-arcwise uses it through @cor:pean-locally-path-connected. The map $\varphi$ of the Cantor set needs only compactness.
2. The infimum $\eta(a, b)$ need not be attained by an arc. The slack $b - a$ is positive, so an arc with diameter less than $\eta(a, b) + (b - a)$ exists. It tends to $0$ with the length of the gap, so the arcs over short gaps are still small.
3. Yes. The function $u(x) = x \sin(1/x)$ for $x > 0$, with $u(0) = 0$, is continuous on $I$, since $\lvert u(x) \rvert \le x$. The closure $G$ is the graph of $u$ on $I$, and $x \mapsto (x, u(x))$ maps $I$ onto it. So $G$ is even an arc.
:::

::: answer chk:pean-sperner
1. The labels are now $0, 1, 2$ at $e_0, e_1, e_2$, and $0, 2, 0, 2$ at $m_{01}, m_{12}, m_{02}, c$. The triangle $e_1 m_{01} c$ has the labels $1, 0, 2$, and it is the only fully labelled one: the others have the labels $\{0, 2\}$, $\{1, 2\}$ or $\{2\}$. The count $1$ is odd.
2. Suppose that some simplex is entered twice, and let $\sigma$ be the first simplex whose second entry comes. At its first visit the walk entered $\sigma$ through one door and left it through the other, and $\sigma$ has no third door. The start door lies on the boundary, with no simplex behind it. So the second entry comes through one of these two doors, from the simplex $\tau$ on its other side. The walk was in $\tau$ immediately before or immediately after the first visit of $\sigma$. The walk never leaves a simplex by the door it entered, so it is now in $\tau$ for the second time. This comes before the second entry into $\sigma$, which contradicts the choice of $\sigma$.
3. The map $x \mapsto -x$ fixes $0$, as Brouwer's theorem requires. A rotation of $S^1$ by an angle that is not a multiple of $2 \pi$ has no fixed point. This is no contradiction, since $S^1$ is not homeomorphic to a disc.
:::

::: answer chk:pean-domain
1. Injectivity makes $h \colon D^n \to K$ a bijection, so it has the continuous inverse $g$. The proof uses that $g(y) = 0$ only at $y_0$, and in step 5 that $g(h(x)) = x$.
2. The map $t \mapsto (t, 0)$ is one. The theorem speaks of maps from an open subset of $\mathbb{R}^n$ into $\mathbb{R}^n$ with the same $n$. Here the dimensions are $1$ and $2$, and the image is not open in $\mathbb{R}^2$.
3. The Hilbert curve is not Lipschitz; it satisfies only $\lvert H(s) - H(t) \rvert \le 2 \sqrt{5} \lvert s - t \rvert^{1/2}$. The image of a piece of length $\tfrac1m$ lies in a square of side about $m^{-1/2}$, which meets about $m$ of the $m^2$ small squares of side $\tfrac{a}{m}$ in $R$. The $m$ pieces meet about $m^2$ small squares, and the count gives no contradiction.
:::

::: answer chk:pean-more-curves
1. No. A Lipschitz map satisfies the condition of @prop:pean-holder-limit with $\alpha = 1 > \tfrac12$, so its image contains no open set. The square $I^2$ contains one.
2. Yes. The proof covers $\gamma(I)$ by $m$ squares of total area $M^2 m^{1 - 2 \alpha} = M^2 m^{-1/3}$, which tends to $0$. So the outer area of $\gamma(I)$ is $0$.
:::

::: answer chk:pean-next
1. Both sets contain $\tfrac12$, so the point lies in $2$ sets of $\mathcal{U}$.
2. The Hausdorff dimension. The three topological readings use only open sets and their boundaries, so a homeomorphism keeps them. The set of points of $I$ with base $4$ digits $0$ and $3$ only is homeomorphic to $C$. The homeomorphism replaces each digit $3$ by $2$ and reads the result in base $3$. Its Hausdorff dimension is $\log 2 / \log 4 = \tfrac12$, while that of $C$ is $\log 2 / \log 3$.
:::

## Exercises

::: solution exr:pean-hilbert-symmetry
We have $R w_0 R(x, y) = R w_0(1 - x, y) = R(\tfrac{y}{2}, \tfrac{1 - x}{2}) = (1 - \tfrac{y}{2}, \tfrac12 - \tfrac{x}{2}) = w_3(x, y)$, and $R w_1 R(x, y) = R(\tfrac{1 - x}{2}, \tfrac{y}{2} + \tfrac12) = (\tfrac{x}{2} + \tfrac12, \tfrac{y}{2} + \tfrac12) = w_2(x, y)$. As $R \circ R$ is the identity, the other two identities follow from these.

Let $\gamma(t) = R(H(1 - t))$. It is continuous, with $\gamma(0) = R(1, 0) = (0, 0)$ and $\gamma(1) = R(0, 0) = (1, 0)$, so $\gamma \in \mathcal{P}$. For $t \in [\tfrac{i}{4}, \tfrac{i+1}{4}]$ the time $1 - t$ lies in the quarter number $3 - i$, and $4(1 - t) - (3 - i) = 1 - (4t - i)$. With $\Phi H = H$ this gives

$$ \gamma(t) = R \, w_{3-i} \big( H(1 - (4t - i)) \big) = w_i \big( R(H(1 - (4t - i))) \big) = w_i \big( \gamma(4t - i) \big) = (\Phi \gamma)(t) . $$

So $\gamma$ is a fixed point of $\Phi$, and $\gamma = H$ by uniqueness. At $t = \tfrac{1}{12}$: $\tfrac{11}{12} = 0.3222\dots$ in base $4$, so $H(\tfrac{11}{12}) = w_3(1, 1) = (\tfrac12, 0) = R(\tfrac12, 0)$, as the identity says.
:::

::: solution exr:pean-centre-polygon
Let $t$ lie in $J_w$, the $k$-th interval of length $4^{-n}$, so that $H(t) \in Q_w$ by @prop:pean-hilbert-onto. On $J_w$ the path $\gamma_n$ runs from the midpoint of $c_{k-1} c_k$ to $c_k$ and then to the midpoint of $c_k c_{k+1}$, or it stays at $c_k$ near the ends of $I$. The cells of $c_{k-1}$ and $c_k$ share an edge, so the midpoint of $c_{k-1} c_k$ is the midpoint of this edge, and it lies in $Q_w$. The same holds for $c_{k+1}$. The square $Q_w$ is convex, so $\gamma_n(t) \in Q_w$. Both points lie in $Q_w$, whose diameter is $\sqrt{2} \cdot 2^{-n}$.
:::

::: solution exr:pean-harmonic-comb
The set $K$ is closed and bounded: a limit of points on the segments $\{ \tfrac1n \} \times I$ with $n \to \infty$ lies on $\{ 0 \} \times I$. So $K$ is compact. Each point of $K$ is joined to the base $I \times \{ 0 \}$ by a vertical segment in $K$, so $K$ is path-connected.

Let $p = (0, y)$ with $y > 0$, and let $0 < r < y$. The ball $B(p, r)$ misses the base. Let $N \subseteq B(p, r)$ be a neighbourhood of $p$ in $K$. It contains $(\tfrac1n, y)$ for some large $n$. The set $K \cap B(p, r)$ is the union of the open vertical segments in it, which lie on the disjoint closed lines $x = \tfrac1n$ and $x = 0$. The segment on $x = \tfrac1n$ is open and closed in $K \cap B(p, r)$, because the other lines stay at a positive distance from it. So $N$ is not connected, and $K$ is not locally connected at $p$. By @prop:pean-hausdorff-image, $K$ is not an image of $I$.
:::

::: solution exr:pean-warsaw-circle
The set $W$ is closed and bounded, since the closure of $G$ is $G \cup J$ by @prop:mcon-sine-curve. The sets $G \cup J$ and $A$ are connected and meet in $(0, -1)$, so $W$ is a continuum.

The arc $A$ meets $G \cup J$ only in its end points: its vertical pieces meet $J$ only in $(0, -1)$ and $G$ only in $(\tfrac{1}{\pi}, 0)$, and its horizontal piece lies below $G \cup J$. So $J \cup A$ is an arc from $(0, 1)$ to $q = (\tfrac{1}{\pi}, 0)$. The set $G$ is the graph of a continuous function on $(0, \tfrac1\pi]$. If two points lie in $J \cup A$, or both in $G$, a part of $J \cup A$ or of the graph joins them as an arc. If $u \in J \cup A$ and $v \in G$, join $u$ to $q$ in $J \cup A$ and $q$ to $v$ in $G$. The two arcs meet only in $q$, so their union is an arc: paste the two homeomorphisms on $[0, \tfrac12]$ and $[\tfrac12, 1]$ by @thm:tmap-pasting, and use @thm:tcpt-homeomorphism.

At $(0, 0)$, a ball of radius $r < \tfrac{1}{4}$ misses $A$, and it meets $W$ in a part of $J$ and in pieces of the graph. As for the sine curve in @prop:mcon-sine-curve, no neighbourhood of $(0, 0)$ inside this ball is connected. So $W$ is an arcwise connected continuum that is not locally connected, and it is not an image of $I$.
:::

::: solution exr:pean-peano-holder
Let $s < t$, and take $n \ge 0$ with $9^{-n-1} < t - s \le 9^{-n}$. The time $s$ lies in an interval of length $9^{-n}$ of the grid, and $t$ lies in the same interval or in the next one. The squares of the two intervals share an edge, so their union is a rectangle of sides $3^{-n}$ and $2 \cdot 3^{-n}$, with diameter $\sqrt{5} \cdot 3^{-n}$. Both values lie in it, so

$$ \lvert \gamma(s) - \gamma(t) \rvert \le \sqrt{5} \cdot 3^{-n} = 3 \sqrt{5} \, (9^{-n-1})^{1/2} < 3 \sqrt{5} \, (t - s)^{1/2} . $$

The program `curves` finds the largest value $7.714\dots$ of $\lvert P(s) - P(t) \rvert^2 / \lvert s - t \rvert$ on the times $k / 9^4$, below $(3 \sqrt{5})^2 = 45$.
:::

::: solution exr:pean-no-injection
1. Let $f \colon I^2 \to \mathbb{R}$ be a continuous injection. Its image is compact and connected, so it is an interval $[c, d]$, with $c < d$ since $f$ is injective. By @thm:tcpt-homeomorphism, $f$ is a homeomorphism onto $[c, d]$. Let $p = f^{-1}(\tfrac{c + d}{2})$. Then $I^2 \setminus \{ p \}$ is connected, as in the proof of @prop:pean-no-bijection, while $[c, d] \setminus \{ \tfrac{c + d}{2} \}$ is not. This contradicts @prop:mcon-cut-points.
2. Suppose that $\gamma$ is injective, and let $B$ be an open ball in $\gamma(I)$. By @thm:tcpt-homeomorphism, $\gamma$ is a homeomorphism of $I$ onto $\gamma(I)$, so it maps $U = \gamma^{-1}(B)$ homeomorphically onto $B$. The set $U$ is open in $I$ and connected, so it is an interval with more than one point. Let $s$ be a point of $U$ that is not an end point of $U$. Then $U \setminus \{ s \}$ is not connected, while $B \setminus \{ \gamma(s) \}$ is connected for $n \ge 2$, by the argument with two segments.
:::

::: solution exr:pean-polygonal-arcs
1. The space $\mathbb{R}^n$ is locally path-connected, so $U$ is path-connected by @thm:tcon-open-path-connected. Let $f$ be a path in $U$ from $x$ to $y$, and let $X$ be a closed cube whose interior contains $f(I)$. The cube is a Peano continuum. Let $V$ be the component of $U \cap \operatorname{int} X$ that contains $x$. It is open in $X$ by @thm:tcon-open-path-connected, it is connected, and it contains the connected set $f(I)$, hence $y$. By @thm:pean-arcwise, an arc in $V \subseteq U$ has the end points $x$ and $y$.
2. Let $V$ be the set of points of $U$ joined to $x$ by a polygonal path in $U$. A ball in $U$ about a point $z$ is convex, so the points of the ball are joined to $z$ by segments in $U$. So $V$ is open, and so is $U \setminus V$. As $U$ is connected and $x \in V$, we get $V = U$. Let $[p_0, p_1], \dots, [p_{m-1}, p_m]$ be a polygonal path in $U$ from $p_0 = x$ to $p_m = y$ with the least number $m$ of segments. No segment is a point. If two segments $[p_{i-1}, p_i]$ and $[p_{j-1}, p_j]$ with $j \ge i + 2$ meet in a point $z$, then $[p_{i-1}, z]$ and $[z, p_j]$ replace the $j - i + 1$ segments from $p_{i-1}$ to $p_j$. The path gets shorter by at least one segment. If two consecutive segments meet in a point other than $p_i$, then $p_{i-1}, p_i, p_{i+1}$ lie on one line. The segment $[p_{i-1}, p_{i+1}]$ lies in the union of the two, and it replaces them. Both cases contradict the choice of $m$. So the path, run with constant speed on each segment, is injective, and its image is an arc by @thm:tcpt-homeomorphism.
:::

::: solution exr:pean-ah-padding
If $v$ has $m$ children, choose $j(v)$ with $2^{j(v)} \ge m$ and repeat the last child $2^{j(v)} - m$ times. The repeated children carry the same set, so the sets still cover $A_v$ and have small diameter. Let $x \in C$ have the digits $a_1, a_2, \dots$. The root has $2^{j}$ children with $j = j(\text{root})$, so the first $j$ digits choose a child $v^1$. Then the next $j(v^1)$ digits choose a child of $v^1$, and so on. This reads every $x$ as a path, and in only one way. Let $L_k$ be the sum, over the levels $1, \dots, k$, of the largest $j(v)$ for $v$ at the level before. Points that agree in the first $L_k$ digits have the same first $k$ nodes. The rest of the proof of @thm:pean-alexandroff-hausdorff gives a continuous map $\varphi$ of $C$ onto $X$. So $K = C$, and no retraction is needed.
:::

::: solution exr:pean-three-sets
1. We check the condition of @lem:pean-kkm. Let $x \in \Delta^2$. If $x_i = 0$, then $x \in F_i$, so $x \notin A_i$. The sets cover $\Delta^2$, so $x \in A_i$ for some $i$, and then $x_i > 0$, that is, $i \in \chi(x)$. By the lemma, the three sets have a common point.
2. Let $A_0 = \Delta^2$, $A_1 = \{ e_1 \}$ and $A_2 = \{ e_2 \}$. They are closed, they cover $\Delta^2$, and $e_i \in A_i$. Their intersection is empty. The set $A_0$ meets the facet $F_0$, so the condition of part 1 fails.
:::

::: solution exr:pean-brouwer-sperner
For $v \in \Delta^n$, the coordinates of $f(v)$ are at least $0$ and sum to $1$, so $\sum_{i \in \chi(v)} f(v)_i \le 1 = \sum_{i \in \chi(v)} v_i$. So some $i \in \chi(v)$ has $f(v)_i \le v_i$. The labels lie in the carriers, so the labelling is a Sperner labelling. For each $k$ take a triangulation by simplices of diameter less than $1 / k$, as in the proof of @lem:pean-kkm. By @thm:pean-sperner it has a fully labelled simplex, with vertices $v^0_k, \dots, v^n_k$ such that $f(v^i_k)_i \le (v^i_k)_i$. A subsequence of $v^0_k$ converges to some $x$, and then all $v^i_k$ converge to $x$. By continuity $f(x)_i \le x_i$ for all $i$. Both sides sum to $1$, so $f(x) = x$.
:::

::: solution exr:pean-earring
1. Each $E_n$ passes through $0$ and lies in the closed ball of radius $\tfrac2n$ about $0$. Two of the circles meet only in $0$. A limit of points of $E_{n_k}$ with $n_k \to \infty$ is $0$, so $E$ is closed, and it is bounded, hence compact. It is connected as a union of connected sets through $0$. At a point $p \ne 0$ of $E_n$, only finitely many circles come near $p$, and the others meet $E_n$ only in $0$. So a small ball about $p$ meets $E$ in an open arc of $E_n$. At $0$, the ball $B(0, r)$ meets each circle $E_n$ in an arc through $0$, or in the whole circle, so $E \cap B(0, r)$ is a connected open neighbourhood of $0$. So $E$ is locally connected, and it is a Peano continuum.
2. Let $\gamma(0) = 0$, and for $t \in [2^{-n}, 2^{1-n}]$ let $\theta = 2 \pi (2^n t - 1)$ and $\gamma(t) = \tfrac1n (1 - \cos \theta, \sin \theta)$. On this interval $\gamma$ runs once around $E_n$ from $0$ to $0$, so the pieces agree at the times $2^{-n}$, and $\gamma$ is continuous on $(0, 1]$ by @thm:tmap-pasting. For $0 < t \le 2^{1-n}$ the value lies on some $E_m$ with $m \ge n$, so $\lvert \gamma(t) \rvert \le \tfrac2n$. So $\gamma$ is continuous at $0$, and it maps $I$ onto $E$.
:::

::: solution exr:pean-hilbert-compute
For $n = 3$, `HilbertCell(k, 3)` for $k = 0, \dots, 63$ gives the cells $(a, b)$, for the squares $[\tfrac{a}{8}, \tfrac{a+1}{8}] \times [\tfrac{b}{8}, \tfrac{b+1}{8}]$:

The first quarter is `(0,0) (0,1) (1,1) (1,0) (2,0) (3,0) (3,1) (2,1) (2,2) (3,2) (3,3) (2,3) (1,3) (1,2) (0,2) (0,3)`. The second quarter is `(0,4) (1,4) (1,5) (0,5) (0,6) (0,7) (1,7) (1,6) (2,6) (2,7) (3,7) (3,6) (3,5) (2,5) (2,4) (3,4)`. The third quarter is `(4,4) (5,4) (5,5) (4,5) (4,6) (4,7) (5,7) (5,6) (6,6) (6,7) (7,7) (7,6) (7,5) (6,5) (6,4) (7,4)`. The last quarter is `(7,3) (7,2) (6,2) (6,3) (5,3) (4,3) (4,2) (5,2) (5,1) (4,1) (4,0) (5,0) (6,0) (6,1) (7,1) (7,0)`.

Consecutive cells share an edge, as @prop:pean-hilbert-onto says. The test `TestHilbertCells` checks for $n \le 6$ that each grid square comes once and that consecutive cells share an edge. It also checks that `HilbertIndex(n, a, b)` returns $k$ for the cell $(a, b)$ of $k$. A loop over all pairs of times $k / 4^5$ with `HilbertValue(k, 5)` gives the largest value $\tfrac{14}{3} \approx 4.667$ of $\lvert H(s) - H(t) \rvert^2 / \lvert s - t \rvert$. The proposition gives the bound $(2 \sqrt{5})^2 = 20$. For Peano's curve, `PeanoCell(k, 1)` gives the squares `(0,0) (0,1) (0,2) (1,2) (1,1) (1,0) (2,0) (2,1) (2,2)`: up the first column, down the second and up the third.
:::

::: solution exr:pean-cube-not-holder
Suppose that $\gamma$ is such a map. Let $k \ge 1$, and let $P_k$ be the set of the given points; it has $(2^k + 1)^k > 2^{k^2}$ points. Two distinct points of $P_k$ differ at some place $n \le k$ by at least $2^{-k}$, so their distance is at least $2^{-n} 2^{-k} \ge 4^{-k}$. Cut $I$ into $N$ intervals of length $\tfrac1N$, with $N$ the least integer such that $M N^{-\alpha} < 4^{-k}$. Then $N \le (M 4^k)^{1/\alpha} + 1$. The image of each interval has diameter at most $M N^{-\alpha} < 4^{-k}$, so it contains at most one point of $P_k$. As $\gamma$ is onto, the $N$ images cover $P_k$, so

$$ 2^{k^2} < N \le M^{1/\alpha} \, 2^{2k/\alpha} + 1 . $$

The left side grows faster than the right side as $k \to \infty$, which is a contradiction. So $Q$ is an image of $I$ by @cor:pean-images-of-interval, but not by a Hölder map. In $I^n$ the same count, with about $2^{kn}$ points at mutual distance $2^{-k}$, gives only $\alpha \le \tfrac1n$, and for $n = 2$ the Hilbert curve reaches this bound.
:::

::: solution exr:pean-dendrite
An arc exists by @thm:pean-arcwise. Let $A$ and $B$ be arcs with the end points $x$ and $y$. If $A \subseteq B$, then $A$ is a subarc of $B$ that contains both end points of $B$, so $A = B$. Otherwise let $h \colon I \to A$ be a homeomorphism with $h(0) = x$ and $h(1) = y$, and let $z = h(t_0) \in A \setminus B$. The set $h^{-1}(B)$ is closed and contains $0$ and $1$. Let $s$ be its largest point below $t_0$ and $u$ its least point above $t_0$. Then $h(s)$ and $h(u)$ are distinct points of $B$, and $h((s, u))$ misses $B$. Let $B'$ be the subarc of $B$ between $h(s)$ and $h(u)$. The arcs $h([s, u])$ and $B'$ meet only in their common end points. Their union is a simple closed curve. Map the upper half circle onto the first arc and the lower half onto the second. Paste the maps by @thm:tmap-pasting, and use @thm:tcpt-homeomorphism. This contradicts the definition of a dendrite.
:::

::: solution exr:pean-four-values
1. In base $4$ the times are $\tfrac{5}{48} = 0.01222\dots$, $\tfrac{7}{48} = 0.02111\dots$, $\tfrac{41}{48} = 0.31222\dots$ and $\tfrac{43}{48} = 0.32111\dots$. For instance $4 \cdot \tfrac{5}{48} = \tfrac{20}{48}$ gives the digit $0$, then $4 \cdot \tfrac{20}{48} = 1 + \tfrac{32}{48}$ gives the digit $1$, and $\tfrac{32}{48} = \tfrac23 = 0.222\dots$ in base $4$. The value at $0.222\dots$ is the fixed point $(1, 1)$ of $w_2$, and the value at $0.111\dots$ is the fixed point $(0, 1)$ of $w_1$. By @eq:pean-self-similar,
$$ \begin{aligned} H(\tfrac{5}{48}) &= w_0 w_1 (1, 1) = w_0(\tfrac12, 1) = (\tfrac12, \tfrac14), & H(\tfrac{7}{48}) &= w_0 w_2 (0, 1) = w_0(\tfrac12, 1) = (\tfrac12, \tfrac14), \\ H(\tfrac{41}{48}) &= w_3 w_1 (1, 1) = w_3(\tfrac12, 1) = (\tfrac12, \tfrac14), & H(\tfrac{43}{48}) &= w_3 w_2 (0, 1) = w_3(\tfrac12, 1) = (\tfrac12, \tfrac14). \end{aligned} $$
The test `TestHilbertValues` of `curves` checks these values in exact arithmetic.
2. Suppose that $H(t_1) = \dots = H(t_5) = p$ with $t_1 < \dots < t_5$. Take $n$ with $4^{-n}$ less than each gap $t_{j+1} - t_j$, and let $J_{u_j}$ be an interval of length $4^{-n}$ that contains $t_j$. Two of the times are more than $4^{-n}$ apart, so the five words $u_j$ are distinct. By @prop:pean-hilbert-onto the cells $Q_{u_j}$ are five distinct grid squares of side $2^{-n}$, and each contains $p = H(t_j)$. But each coordinate of $p$ lies in at most two intervals $[\tfrac{i}{2^n}, \tfrac{i+1}{2^n}]$, so $p$ lies in at most four grid squares. This is a contradiction.
:::

::: solution exr:pean-binary-lean
Each term is a function of one coordinate, composed with the projection `continuous_apply n`, and a function on the discrete space `Bool` is continuous. The terms are bounded by $2^{-n}$, which is summable.

```lean
import Mathlib

noncomputable def binaryMap (b : ℕ → Bool) : ℝ :=
  ∑' n, (if b n then (1 / 2 : ℝ) ^ (n + 1) else 0)

theorem continuous_binaryMap : Continuous binaryMap := by
  have hc : ∀ n : ℕ, Continuous fun b : ℕ → Bool =>
      if b n then (1 / 2 : ℝ) ^ (n + 1) else 0 := fun n =>
    (continuous_of_discreteTopology (f := fun x : Bool =>
      if x then (1 / 2 : ℝ) ^ (n + 1) else 0)).comp (continuous_apply n)
  show Continuous fun b => ∑' n, (if b n then (1 / 2 : ℝ) ^ (n + 1) else 0)
  refine continuous_tsum hc summable_geometric_two (fun n b => ?_)
  dsimp only
  have h1 : (0 : ℝ) ≤ (1 / 2) ^ (n + 1) := by positivity
  have h2 : ((1 : ℝ) / 2) ^ (n + 1) ≤ (1 / 2) ^ n :=
    pow_le_pow_of_le_one (by norm_num) (by norm_num) (Nat.le_succ n)
  split_ifs
  · rw [Real.norm_eq_abs, abs_of_nonneg h1]; exact h2
  · rw [norm_zero]; positivity
```

Mathlib has the same map with values in $I$ as `Real.fromBinary`, and its continuity as `Real.fromBinary_continuous`.
:::
