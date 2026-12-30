---
title: Solutions
---

## Check yourself

::: answer chk:har-opening

1. The plane has $\mu = 1$, each of the two lines $\mu = -1$, and their point $\mu = 1$. The polynomial is $t^2 - 2t + 1$, and the value $4$ at $t = -1$ is the number of pieces.
2. The points are $abd$, $ac$, $bc$ and $cd$. The point $abd$ lies on three lines, so it has $\mu = 2$. The polynomial is $t^2 - 4t + (2 + 1 + 1 + 1) = t^2 - 4t + 5$, with the value $10$ at $t = -1$.
3. A point $(x, y)$ is on no line when $x \notin \{0, 1, 2\}$. These three values are different for $p \ge 3$, so the count is $(p - 3) p = p^2 - 3p$. This is the polynomial $t^2 - 3t$ of case 4 at $t = p$.
:::

::: answer chk:har-arrangements

1. Both normal vectors are $1$, so the rank is $1$. The intersection is empty, so the arrangement is not central. It is essential, since the rank is $1 = n$.
2. The equation $2x + 2y = 2$ is twice $x + y = 1$, so these two define one line. The line $x + y = 2$ is parallel to it. The arrangement has two lines.
3. The normals $(1, -1, 0)$ and $(0, 1, -1)$ give $W = \{ w : w_1 = w_2 = w_3 \}$, the line spanned by $(1, 1, 1)$. Take $U = \{ x : x_3 = 0 \}$ and $\varphi(y_1, y_2) = (y_1, y_2, 0)$. The essential form consists of the lines $y_1 = y_2$ and $y_2 = 0$ of $\mathbb{K}^2$.
:::

::: answer chk:har-intersections

1. Two different points have no common point, so the three pairs of points have no upper bound. A point and the line not through it are disjoint too: $ab$ and $c$, $ac$ and $b$, $bc$ and $a$. Two lines meet in a point, which is an upper bound.
2. $L(\mathcal{A})$ consists of $\mathbb{K}$ below the $m$ points. Each point has $\mu = -1$, so $\chi(\mathcal{A}, t) = t - m$.
3. Each $x \in L(\mathcal{A})$ contains $\bigcap \mathcal{A}$, which has the dimension $n - r$ by @eq:har-dim. So each exponent $\dim x$ is at least $n - r$. The value $\chi(\mathcal{A}, 1)$ is the sum of $\mu(\hat{0}, x)$ over the lattice $L(\mathcal{A})$. If $\mathcal{A}$ is not empty, then $\hat{1} \neq \hat{0}$, and this sum is $0$ by @eq:mob-recursion.
:::

::: answer chk:har-recursion

1. The three lines are parallel, so the central subsets are $\emptyset$ and the three single lines. This gives $t^2 - 3t$.
2. The deletion is the line $x_2 = 0$ in $\mathbb{K}^2$, with $\chi = t^2 - t$. The restriction to $H$ is one point of a line, with $\chi = t - 1$. So $\chi = t^2 - t - (t - 1) = (t - 1)^2$.
3. The cone is $\{H_0\}$ with $H_0 = \{ x_1 = 0 \}$ in $\mathbb{K}^1$, and $\chi = t - 1$. The empty arrangement in $\mathbb{K}^0$ has $\chi = t^0 = 1$, and $(t - 1) \cdot 1 = t - 1$.
:::

::: answer chk:har-finite-field

1. Here $\chi(\mathcal{A}, t) = t - 3$. The pairs $\{0, 2\}$ and $\{0, 6\}$ have only one $2 \times 2$ minor each, $2$ and $6$. So $2$ and $3$ divide $N$ for every choice. For $p = 2$ the three points become one, and the count is $1 \neq \chi(\mathcal{A}, 2) = -1$. For $p = 3$ they become $0$ and $2$, and the count is $1 \neq 0$. For $p \ge 5$ the three points stay different, and the count is $p - 3$.
2. A point is off the lines when $x \neq 0$ and $y \notin \{0, -x\}$. These two values are different, so the count is $(p - 1)(p - 2)$ for every prime. Each set of these lines has a minor $\pm 1$ of the right size, and all $b_H$ are $0$, so it can be used for both matrices. So $N = 1$ is possible.
3. Yes. The pair $\{x = y, x = -y\}$ has the minor $2$, each other set of the four lines has a minor $\pm 1$ of the right size, and all $b_H$ are $0$. So $N$ can be a power of $2$. The count at $p = 3$ is $(3 - 1)(3 - 3) = 0 = \chi(\mathcal{A}, 3)$.
:::

::: answer chk:har-graphs

1. The path is a tree, so $\chi = P(G, t) = t (t - 1)^2$. Its essential form is two crossing lines, as in @chk:har-arrangements.
2. $\mathcal{A}_G$ is empty, and $\chi(\mathcal{A}_G, t) = t^n = P(G, t)$.
3. The four coordinates must be different: $5 \cdot 4 \cdot 3 \cdot 2 = 120$ points of $\mathbb{F}_5^4$, and $3 \cdot 2 \cdot 1 \cdot 0 = 0$ points of $\mathbb{F}_3^4$.
:::

::: answer chk:har-deformations

1. $\mathcal{C}_2$ consists of three parallel lines, as in case 4 of @sec:har-opening, so $\chi = t (t - 3)$. The formula @eq:har-catalan for $n = 2$ is $t (t - 3)$ too.
2. By the proof of @thm:har-shi, the seat $x_1 - 1$ of a point of $X$ is empty. For $p = n$ the $n$ persons fill all seats, so $X$ is empty. The formula gives $n (n - n)^{n-1} = 0$ for $n \ge 2$.
3. The new point is $(0, 1, 4)$. The persons $1$ and $2$ sit on the seats $0$ and $1$ in increasing order, so the point is in $X$. Its blocks are $\{1, 2\}$, $\emptyset$, $\{3\}$ and $\emptyset$.
:::

::: answer chk:har-supersolvable

1. The arrangement is central of rank $2$. The chain $\hat{0} \lessdot H \lessdot \{0\}$ gives $e_1 = 1$ and $e_2 = m - 1$, so $\chi = (t - 1)(t - m + 1)$.
2. The order $4, 1, 2, 3$ is a perfect elimination order, with $d = (1, 2, 1, 0)$. By @prop:glt-chordal and @prop:har-graphical, $\chi = t (t - 1)^2 (t - 2)$.
3. The condition is that $x_1$ divides $p_1$. So $(x_1, 0)$ and $(0, 1)$ form a basis of degrees $1$ and $0$, and $(t - 1) t = t^2 - t$ is $\chi$ of one line in $\mathbb{K}^2$.
:::

## Exercises

::: solution exr:har-coordinate
For $S \subseteq [k]$ let $x_S$ be the intersection of the hyperplanes $x_i = 0$ with $i \in S$. It contains $0$ and has the dimension $n - \lvert S \rvert$, and different sets $S$ give different subspaces. So $L(\mathcal{A}) = \{ x_S : S \subseteq [k] \}$, and $x_S \supseteq x_{S'}$ exactly when $S \subseteq S'$. So $S \mapsto x_S$ is an isomorphism from $B_k$ onto $L(\mathcal{A})$. By @thm:mob-boolean, $\mu(x_S) = (-1)^{\lvert S \rvert}$, and the binomial theorem gives
$$ \chi(\mathcal{A}, t) = \sum_{j=0}^{k} \binom{k}{j} (-1)^j t^{n-j} = t^{n-k} (t - 1)^k . $$
:::

::: solution exr:har-parallel
Two of the hyperplanes are disjoint, since $a \cdot x$ cannot equal both $b_i$ and $b_j$. So the central subsets are $\emptyset$ and the $m$ single hyperplanes, and @eq:har-whitney gives $t^n - m t^{n-1} = t^{n-1} (t - m)$.
:::

::: solution exr:har-square
$L(\mathcal{A})$ has the plane, the four lines and the four points $(0, 0)$, $(0, 1)$, $(1, 0)$ and $(1, 1)$. Each point lies on two lines, so it has $\mu = 1$, and each line has $\mu = -1$. So $\chi = t^2 - 4t + 4 = (t - 2)^2$, with the value $9$ at $t = -1$. The vertical lines cut the plane into three strips, and the horizontal lines cut each strip into three pieces: $9$ pieces.
:::

::: solution exr:har-product
Let $\mathcal{C} \subseteq \mathcal{A}$ and $\mathcal{D} \subseteq \mathcal{B}$, and let $\mathcal{E}$ be the set of the corresponding hyperplanes of $\mathcal{A} \times \mathcal{B}$. Then $\bigcap \mathcal{E} = (\bigcap \mathcal{C}) \times (\bigcap \mathcal{D})$. This set is nonempty exactly when both factors are nonempty, and then its dimension is $\dim \bigcap \mathcal{C} + \dim \bigcap \mathcal{D}$. For nonempty sets, $x \times y \supseteq x' \times y'$ exactly when $x \supseteq x'$ and $y \supseteq y'$. So $(x, y) \mapsto x \times y$ is an isomorphism from $L(\mathcal{A}) \times L(\mathcal{B})$ onto $L(\mathcal{A} \times \mathcal{B})$. Each subset $\mathcal{E}$ comes from exactly one pair $(\mathcal{C}, \mathcal{D})$, with $\lvert \mathcal{E} \rvert = \lvert \mathcal{C} \rvert + \lvert \mathcal{D} \rvert$. So the sum @eq:har-whitney for $\mathcal{A} \times \mathcal{B}$ is the product of the two sums for $\mathcal{A}$ and $\mathcal{B}$.
:::

::: solution exr:har-general
By @def:har-general-position, a subset $\mathcal{B}$ is central exactly when $\lvert \mathcal{B} \rvert \le n$, and then $\dim \bigcap \mathcal{B} = n - \lvert \mathcal{B} \rvert$. There are $\binom{m}{k}$ subsets with $k$ elements, so @eq:har-whitney gives the formula. For $n = 2$ it is $t^2 - m t + \binom{m}{2}$, as in @ex:har-general-lines.
:::

::: solution exr:har-braid-zero
*By counting.* Let $p > n$ be a prime that does not divide $N$. A point of $\mathbb{F}_p^n$ is off the hyperplanes when $x_1 \neq 0$, $x_2 \notin \{0, x_1\}$, and so on. The value $x_k$ must avoid the $k$ different values $0, x_1, \dots, x_{k-1}$, so the count is $(p - 1)(p - 2) \cdots (p - n)$. Now @thm:har-finite-field gives the formula.

*By a graph.* Take the braid arrangement $\mathcal{B}_{n+1}$ in $\mathbb{Q}^{n+1}$, the graphical arrangement of $K_{n+1}$. Its subspace $W$ is spanned by $(1, \dots, 1)$. Take $U = \{ x_{n+1} = 0 \}$ and $\varphi(y) = (y, 0)$. Then $x_i = x_j$ gives $y_i = y_j$, and $x_i = x_{n+1}$ gives $y_i = 0$. So $\mathcal{A}$ is an essential form of $\mathcal{B}_{n+1}$. By @eq:har-essential and @eq:har-braid, $t \, \chi(\mathcal{A}, t) = t (t - 1) \cdots (t - n)$.
:::

::: solution exr:har-type-b
Let $p$ be an odd prime that does not divide $N$, with $p > 2n$. Choose $x_1 \neq 0$ in $p - 1$ ways. Then $x_k$ must avoid $0, \pm x_1, \dots, \pm x_{k-1}$. These $2k - 1$ values are different: $x_j \neq -x_j$ since $x_j \neq 0$ and $p$ is odd, and $x_i \neq \pm x_j$ for $i < j < k$ by the earlier choices. So there are $p - 2k + 1$ choices for $x_k$, and the count is $(p - 1)(p - 3) \cdots (p - 2n + 1)$. @thm:har-finite-field gives the formula.
:::

::: solution exr:har-linial
For $n = 3$, any two of the normals $(1, -1, 0)$, $(1, 0, -1)$ and $(0, 1, -1)$ are independent, so each pair is central of rank $2$. The three equations give $x_1 - x_3 = 2$ from the first and the third, so the triple is not central. @eq:har-whitney gives $t^3 - 3t^2 + 3t$. The program gives the following.

| $n$ | $\chi(t)$ | $(-1)^n \chi(-1)$ |
| --- | --- | --- |
| $1$ | $t$ | $1$ |
| $2$ | $t^2 - t$ | $2$ |
| $3$ | $t^3 - 3t^2 + 3t$ | $7$ |
| $4$ | $t^4 - 6t^3 + 15t^2 - 14t$ | $36$ |
| $5$ | $t^5 - 10t^4 + 45t^3 - 100t^2 + 90t$ | $246$ |

For $n = 4$ the polynomial is $t (t - 2)(t^2 - 4t + 7)$. The factors $t^2 - 3t + 3$ and $t^2 - 4t + 7$ have negative discriminants. For $n = 5$, $f(t) = t^4 - 10t^3 + 45t^2 - 100t + 90$ is positive for $t \le 0$, and $f(1) = 26$, $f(2) = 6$, $f(3) = 6$, $f(5) = 90$, $f(6) = 246$ and $f(9) = 2106$. For $t \ge 10$, $t^4 \ge 10t^3$ and $45t^2 \ge 100t$, so $f(t) > 0$. An integer root would divide $90$, so $f$ has no integer root. Only the cases $n = 1$ and $n = 2$ split.
:::

::: solution exr:har-four-cycle
By @thm:vcol-deletion-contraction with the edge $14$, $P(G, t)$ is the chromatic polynomial of the path $1, 2, 3, 4$ minus that of a triangle:
$$ P(G, t) = t (t - 1)^3 - t (t - 1)(t - 2) = t (t - 1)(t^2 - 3t + 3) . $$
By @prop:har-graphical this is $\chi(\mathcal{A}_G, t)$. If $\mathcal{A}_G$ were supersolvable, @thm:har-supersolvable would give only integer roots. But $t^2 - 3t + 3$ has the discriminant $-3$ and no real root.
:::

::: solution exr:har-semiorder
For each ordered pair $(i, j)$ with $i \neq j$, the hyperplane $x_j - x_i = 1$ is in $\mathcal{A}$, and each $H \in \mathcal{A}$ has this form for one ordered pair. Its chosen equation is $x_j - x_i = 1$ or $x_i - x_j = -1$, so $a_H \cdot x - b_H$ is $\pm (x_j - x_i - 1)$, with a fixed sign.

1. Give $i$ the interval $[x_i, x_i + 1]$. Then $i <_x j$ exactly when the right end of the interval of $i$ is less than the left end of the interval of $j$. The relation is irreflexive, and $x_i + 1 < x_j$ and $x_j + 1 < x_k$ give $x_i + 1 < x_k$. So $<_x$ is a partial order with a representation by intervals of length $1$, a semiorder. The relation $i <_x j$ says that $x_j - x_i - 1 > 0$, which depends only on the sign of $a_H \cdot x - b_H$ for one $H$. So it depends only on the region.
2. Let $<_x \; = \; <_y$. For each ordered pair, $x_j - x_i - 1$ and $y_j - y_i - 1$ are not $0$, and the first is positive exactly when the second is. So they have the same sign, and $x$ and $y$ lie in the same region.
3. Let $D$ be the finite set of the numbers $\ell(j) - \ell(i)$ for $i \neq j$. Choose $c$ with $0 < c < 1$ such that $1/c \notin D$ and $1/c$ is less than each element of $D$ that is greater than $1$. For $x = c \, \ell$, the number $x_j - x_i = c (\ell(j) - \ell(i))$ is not $1$, so $x$ is off the hyperplanes. Also $x_i + 1 < x_j$ exactly when $\ell(j) - \ell(i) > 1/c$. No element of $D$ lies in $(1, 1/c]$, so this holds exactly when $\ell(j) - \ell(i) > 1$, that is, when $i <_P j$.
4. By parts 1 to 3, the region of $x$ goes to $<_x$, and this is a bijection onto the semiorders. On $[3]$ the posets are: the antichain ($1$), one relation ($6$), a chain ($6$), one element below the two others ($3$), and one element above the two others ($3$). Each is a semiorder. Give the left end $0$ to each element of the antichain. For $a < b$ with $c$ apart, give $a, b, c$ the left ends $0, 2, 1$. For $a < b < c$ use $0, 2, 4$. For $a$ below $b$ and $c$ use $0, 2, 2$, and for $a$ above $b$ and $c$ use $2, 0, 0$. So there are $19$ semiorders, and $(-1)^3 \chi(\mathcal{A}, -1) = 1 + 6 + 12 = 19$.

Stanley's notes prove the same bijection for intervals of any given lengths [@stanley2007, Proposition 5.16]. For $n = 4$ the program gives $(-1)^4 \chi(\mathcal{A}, -1) = 183$.
:::

::: solution exr:har-chordal
Use induction on $\lvert E \rvert$. If $r = 0$, then $E = \emptyset$, since each edge of a graph without loops has the rank $1$, and $G$ is chordal. Let $r \ge 1$, and let $c$ be the number of components of $G$.

1. An interval of a lattice contains the join and the meet of any two of its elements. So @eq:glt-modular for $x_i$ and each $y \le X$ holds in $[\emptyset, X]$. In a graph, $e \in \operatorname{cl}(F)$ exactly when the ends of $e$ lie in one component of the graph with the edge set $F$, by @def:mtd-closure and @eq:mtd-graph-rank. For $F \subseteq X$ this closure lies in $\operatorname{cl}(X) = X$, so the closures of $F$ in $G$ and in $G_X$ agree. So the flats of $G_X$ are the flats of $G$ inside $X$.
2. By @eq:mtd-graph-rank, $G_X$ has $c + 1$ components. Each $e \in D$ is not in the flat $X$, so its ends lie in two components of $G_X$. If $e$ and $f$ in $D$ joined different pairs of components, $X \cup \{e, f\}$ would have the rank $r + 1$. So all edges of $D$ join the same components $S$ and $T$. Each edge between $S$ and $T$ is not in $X$, so $D$ is the set of these edges, and $D \neq \emptyset$.
3. Let $e = s_1 t_1$ and $f = s_2 t_2$ with four different ends, $s_i \in S$ and $t_i \in T$. The closure $Y$ of $\{e, f\}$ is $\{e, f\}$, of rank $2$. Since $X \cup \{e\}$ has the rank $r$, $X \vee Y = E$, and $X \wedge Y = X \cap Y = \emptyset$. Then @eq:glt-modular reads $(r - 1) + 2 = r + 0$, which is false.
4. So any two edges of $D$ have a common end. If $D$ has only one edge, let $v$ be one of its ends, and nothing is left to show. Otherwise let $e \neq f$ in $D$ have the common end $v$, and say $v \in S$. Then $e = v t$ and $f = v t'$ with $t \neq t'$ in $T$. An edge $g \in D$ without the end $v$ would contain $t$ and $t'$, but $g$ has one end in $S$. So $D = \{ v t_1, \dots, v t_k \}$. For $i \neq j$ let $Y$ be the closure of $\{ v t_i, v t_j \}$, of rank $2$. As in step 3, $X \vee Y = E$, so @eq:glt-modular gives $r(X \cap Y) = 1$. The only edge of $Y$ outside $D$ can be $t_i t_j$, so $t_i t_j \in E$.
5. By step 1 and @prop:har-graphical, $\mathcal{A}_{G_X}$ is supersolvable, and $\lvert X \rvert < \lvert E \rvert$. By induction $G_X$ is chordal. Let $C$ be a cycle of length at least $4$ in $G$. If $C$ has no edge of $D$, then it is a cycle of $G_X$ and has a chord. Otherwise, each step of $C$ along an edge of $D$ goes between $S$ and $T$, and $C$ comes back, so it has an even number of such edges. All of them contain $v$, which has two edges in $C$. So $C$ contains $v t_i$ and $v t_j$ with $i \neq j$. The edge $t_i t_j$ joins two vertices at the distance $2$ on $C$, so it is not an edge of $C$, and it is a chord.

Stanley's notes state both directions [@stanley2007, Corollary 4.10].
:::

::: solution exr:har-lean
The set of the points splits as a product: the points with $x \neq 0$ times the points with $y \neq 0$. Each factor is `univ.erase 0`, with $p - 1$ elements by `ZMod.card`.

```lean
import Mathlib

theorem card_off_axes (p : ℕ) [NeZero p] :
    (Finset.univ.filter (fun v : ZMod p × ZMod p => v.1 ≠ 0 ∧ v.2 ≠ 0)).card
      = (p - 1) ^ 2 := by
  have h : Finset.univ.filter (fun v : ZMod p × ZMod p => v.1 ≠ 0 ∧ v.2 ≠ 0)
      = (Finset.univ.filter (fun x : ZMod p => x ≠ 0)) ×ˢ
        (Finset.univ.filter (fun y : ZMod p => y ≠ 0)) := by
    ext v
    simp [Finset.mem_product]
  have h1 : (Finset.univ.filter (fun x : ZMod p => x ≠ 0)).card = p - 1 := by
    rw [Finset.filter_ne' Finset.univ (0 : ZMod p),
      Finset.card_erase_of_mem (Finset.mem_univ _), Finset.card_univ, ZMod.card]
  rw [h, Finset.card_product, h1, sq]
```
:::
