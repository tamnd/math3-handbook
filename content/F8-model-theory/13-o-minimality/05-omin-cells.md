---
title: Cells
---

The pieces of the circle in Section 13.1 stand over points and intervals of the first axis, and each is a graph or lies between two graphs. In higher dimension we build such pieces one coordinate at a time. Let $M^0$ be a set with one point. For a function $f \colon C \to M$ let $\Gamma(f) = \{(x, f(x)) : x \in C\}$ be its graph.

::: definition def:omin-cell (Cell)
The set $M^0$ is the only cell in $M^0$, and its dimension is $0$. Let $C \subseteq M^n$ be a cell of dimension $d$.

1. If $f \colon C \to M$ is definable and continuous, then the graph $\Gamma(f) \subseteq M^{n+1}$ is a cell of dimension $d$.
2. Let $f$ be a definable continuous function $C \to M$ or the constant $-\infty$, and let $g$ be such a function or the constant $\infty$. If $f(x) < g(x)$ for all $x \in C$, then the *band*
$$ (f, g)_C = \{(x, y) \in M^{n+1} : x \in C, \; f(x) < y < g(x)\} $$
is a cell of dimension $d + 1$.

A **cell in an o-minimal structure** is a set that arises in this way.
:::

The cells in $M$ are the points and the intervals. A cell in $M^n$ is open if and only if its dimension is $n$. @fig:omin-cells shows cells in the plane.

::: figure fig:omin-cells {fig=f8-omin-cells width=0.72}
Cells in the plane: a point, a vertical segment without its ends, the graph of a function on an interval, and a band. Their dimensions are $0$, $1$, $1$ and $2$. The picture leaves out bands that go on to $\infty$ or $-\infty$.
:::

::: definition def:omin-decomposition (Decomposition)
The only decomposition of $M^0$ is $\{M^0\}$. For a decomposition of $M^{n+1}$ take a decomposition of $M^n$. For each cell $C$ of it take finitely many definable continuous functions $f_1 < \dots < f_k$ from $C$ to $M$, where $k \geq 0$ depends on $C$. The graphs $\Gamma(f_i)$ and the bands
$$ (-\infty, f_1)_C , \; (f_1, f_2)_C , \; \dots , \; (f_k, \infty)_C $$
for all $C$ together form a **cell decomposition** of $M^{n+1}$. For $k = 0$ the only cell over $C$ is $(-\infty, \infty)_C$. A decomposition is *compatible* with a set $A$ if $A$ is a union of some of its cells.
:::

Over each cell $C$ stand $2k + 1$ cells. For the circle the numbers $k$ are $0, 1, 2, 1, 0$, and so there are $1 + 3 + 5 + 3 + 1 = 13$ cells. The order of the coordinates matters: a cell of $M^2$ does not have to be a cell after the exchange of the coordinates.

::: theorem thm:omin-cell-decomposition (Cell decomposition)
Let $\mathfrak{M}$ be o-minimal and $n \geq 0$.

1. ($\mathrm{I}_n$) For definable sets $A_1, \dots, A_m \subseteq M^n$ there is a decomposition of $M^n$ that is compatible with each $A_i$.
2. ($\mathrm{II}_n$) For a definable function $f \colon A \to M$ with $A \subseteq M^n$ there is a decomposition of $M^n$, compatible with $A$, such that $f$ is continuous on each cell $C \subseteq A$.
:::

::: lemma lem:omin-finiteness (Finiteness)
($\mathrm{III}_n$) Let $\mathfrak{M}$ be o-minimal, and let $A \subseteq M^{n+1}$ be definable such that $A_x$ is finite for each $x \in M^n$. Then there is $N$ with $\lvert A_x \rvert \leq N$ for all $x \in M^n$.
:::

The three statements are proved by one induction on $n$. For $n = 0$ all are true at once. Statement $\mathrm{I}_1$ is the definition of o-minimality, and $\mathrm{II}_1$ is the monotonicity theorem. For $n \geq 1$ we show the following, in this order:

- $\mathrm{III}_n$ follows from $\mathrm{I}_n$, $\mathrm{II}_n$ and $\mathrm{III}_d$ for all $d < n$;
- $\mathrm{I}_{n+1}$ follows from $\mathrm{I}_n$, $\mathrm{II}_n$ and $\mathrm{III}_n$;
- $\mathrm{II}_{n+1}$ follows from $\mathrm{I}_{n+1}$ and $\mathrm{II}_d$ for all $d \leq n$.

The proof takes place inside the one structure $\mathfrak{M}$. We first collect four lemmas.

## Four lemmas

::: lemma lem:omin-open-cell (Cells and open cells)
Let $C \subseteq M^n$ be a cell of dimension $d$.

1. A projection $p_C \colon M^n \to M^d$ to $d$ of the coordinates maps $C$ homeomorphically onto an open cell in $M^d$.
2. $C$ is definably connected.
:::

::: proof
1. Omit each coordinate at which a graph was taken. In detail, let $C$ be a cell over $C'$. If $C = \Gamma(f)$, let $p_C(x, y) = p_{C'}(x)$. The inverse map on $p_{C'}(C')$ is continuous since $f$ is. If $C = (f, g)_{C'}$, let $p_C(x, y) = (p_{C'}(x), y)$. The image is the band over $p_{C'}(C')$ for the functions $f \circ p_{C'}^{-1}$ and $g \circ p_{C'}^{-1}$.

2. Use induction on $n$. A graph over $C'$ is homeomorphic to $C'$. Let $C = (f, g)_{C'}$, and let $U \subseteq C$ be definable, open and closed in $C$. The fibers of $C$ are intervals, so each of them lies in $U$ or misses $U$ (@prop:omin-supremum). Hence the projections of $U$ and of $C \setminus U$ to $C'$ are disjoint, and their union is $C'$. They are open in $C'$: if $(x, y) \in C$, then $f(x') < y < g(x')$ for all $x' \in C'$ near $x$. By induction one of them is empty.
:::

::: lemma lem:omin-boxes (Boxes)

1. Let $\mathcal{D}$ be a decomposition of $M^n$. Each box $B \subseteq M^n$ contains a box that lies in an open cell of $\mathcal{D}$.
2. Suppose that $\mathrm{I}_n$ holds. If a box is contained in $A_1 \cup \dots \cup A_m$ with definable $A_i$, then one of the $A_i$ contains a box.
:::

::: proof
1. Use induction on $n$. Let $B = B' \times J$. The box $B'$ contains a box $B''$ in an open cell $C$ of the decomposition of $M^{n-1}$. Let $f_1 < \dots < f_k$ be the functions on $C$. Take $x \in B''$ and an interval $(u, v) \subseteq J$ whose closure contains no $f_i(x)$. By continuity no $f_i$ takes a value in $(u, v)$ on some smaller box around $x$. The product of this box with $(u, v)$ lies in one band. 2. Take a decomposition compatible with all $A_i$. By 1 the given box contains a box in one cell, and this cell lies in some $A_i$.
:::

::: lemma lem:omin-joint (Joint continuity)
Let $B \subseteq M^n$ be a box, $J$ an interval and $f \colon B \times J \to M$. Suppose that $x \mapsto f(x, t)$ is continuous for each $t \in J$, and that $t \mapsto f(x, t)$ is continuous and constant or strictly monotone for each $x \in B$. Then $f$ is continuous.
:::

::: proof
Let $u < f(x_0, t_0) < v$. There are $t_1 < t_0 < t_2$ in $J$ such that $f(x_0, t_1)$ and $f(x_0, t_2)$ lie in $(u, v)$. For all $x$ in a box $V$ around $x_0$ the values $f(x, t_1)$ and $f(x, t_2)$ lie in $(u, v)$. For $t_1 < t < t_2$ the value $f(x, t)$ lies between these two or is equal to one of them. So $f$ maps $V \times (t_1, t_2)$ into $(u, v)$.
:::

Let $A \subseteq M^{n+1}$ be definable with finite fibers $A_x$. Call a pair $(x, r) \in M^n \times M_\infty$ *normal* if there are a box $V$ around $x$ and an interval $J$ around $r$ such that $A \cap (V \times J)$ is empty or the graph of a continuous function on $V$. For $r = \infty$ an interval around $r$ is a set $(c, \infty) \cup \{\infty\}$, and for $r = -\infty$ similarly. Call $x \in M^n$ *good* if $(x, r)$ is normal for all $r \in M_\infty$. The set of the good points is definable, because all this can be said with quantifiers over $M$. If $(x, r)$ is normal with $J$, then $(x, r')$ is normal for each $r' \in J$.

::: lemma lem:omin-fiber-count (One parameter)
Let $I$ be an interval, and let $A \subseteq I \times M$ be definable with finite fibers.

1. All but finitely many $t \in I$ are good.
2. If all $t \in I$ are good, then there are $k \geq 0$ and definable continuous functions $f_1 < \dots < f_k$ on $I$ such that $A$ is the union of their graphs.
:::

::: proof
1. Otherwise some interval contains no good $t$, and we replace $I$ by it. Let $\beta(t)$ be the least $r \in M_\infty$ such that $(t, r)$ is not normal. It exists, since the set of these $r$ is closed in $M_\infty$, definable and not empty. Let $\beta_-(t)$ be the largest element of $A_t$ below $\beta(t)$, and $\beta_+(t)$ the least one above $\beta(t)$, if there are such elements. By @lem:omin-germs and @thm:omin-monotonicity we can make $I$ smaller such that the following holds. Each of $\beta, \beta_-, \beta_+$ is a continuous function $I \to M$, or has a constant value $\pm\infty$, or is defined nowhere on $I$. And $\beta(t) \in A_t$ for all $t \in I$ or for none.

Fix $t_0 \in I$. Choose an interval $J$ around $\beta(t_0)$ such that $\beta_-(t_0)$ and $\beta_+(t_0)$ lie outside $J$ and are not ends of $J$. By continuity there is an interval $V$ around $t_0$ such that for $t \in V$ we have $\beta(t) \in J$, and $\beta_-(t)$ and $\beta_+(t)$ are not in $J$. So $A \cap (V \times J)$ is empty or the graph of $\beta$ on $V$, and $(t_0, \beta(t_0))$ is normal. This is a contradiction.

2. Let $t_0 \in I$ and $A_{t_0} = \{r_1 < \dots < r_k\}$. The pairs $(t_0, r_i)$ are normal. By continuity we can take disjoint intervals $J_i$ and the same interval $V$ around $t_0$ for all $i$. So over $V$ there are continuous functions $h_1 < \dots < h_k$ with graphs in $A$ and $h_i(t_0) = r_i$. We claim that $\lvert A_t \rvert = k$ for all $t$ near $t_0$.

Suppose that this is false, for example on the right. By @lem:omin-germs we have $\lvert A_t \rvert \geq k + 1$ on some interval $(t_0, q)$. Let $g_1(t) < \dots < g_{k+1}(t)$ be the first $k + 1$ elements of $A_t$. By @cor:omin-limits each $g_j(t)$ has a limit $s_j \in M_\infty$ for $t \to t_0$. The pair $(t_0, s_j)$ is normal, and each $V' \times J'$ around it contains points of $A$. So near it $A$ is the graph of a continuous function $h$, and $g_j(t) = h(t)$ for $t$ near $t_0$. Hence $s_j = h(t_0) \in A_{t_0}$. The set $A_{t_0}$ has $k$ elements, so two neighboring limits are equal, $s_j = s_{j+1}$. Then $g_j(t) = h(t) = g_{j+1}(t)$ near $t_0$, a contradiction.

So the number $\lvert A_t \rvert$ is constant near each point, and since $I$ is definably connected it is a constant $k$. Let $f_i(t)$ be the $i$-th element of $A_t$. Near $t_0$ we have $f_i = h_i$, so $f_i$ is continuous.
:::

## The induction

::: proof (Proof of @lem:omin-finiteness for $n$, from $\mathrm{I}_n$, $\mathrm{II}_n$ and $\mathrm{III}_d$ with $d < n$)
Let $G \subseteq M^n$ be the definable set of the good points.

*Step 1: each box $B \subseteq M^n$ contains a box that lies in $G$.* Write $B = B' \times I$ with $B' \subseteq M^{n-1}$. For $p \in B'$ let $A_p = \{(t, r) \in I \times M : (p, t, r) \in A\}$. Let $T$ be the set of all $(p, t) \in B$ such that $t$ is not good for $A_p$. By part 1 of @lem:omin-fiber-count each fiber $T_p$ is finite, so $T$ contains no box. By @lem:omin-boxes the set $B \setminus T$ contains a box, and we replace $B$ by it. Now by part 2 the number $\lvert A_{(p, t)} \rvert$ does not depend on $t \in I$. Fix one $t_0 \in I$. By $\mathrm{III}_{n-1}$ the numbers $\lvert A_{(p, t_0)} \rvert$ for $p \in B'$ have a common bound.

So $B$ is a union of finitely many definable sets on which $\lvert A_x \rvert$ is constant. By @lem:omin-boxes we can make $B$ smaller such that $\lvert A_x \rvert = k$ for all $x \in B$. Let $f_i(x)$ be the $i$-th element of $A_x$. By $\mathrm{II}_n$ and @lem:omin-boxes there is a smaller box on which $f_1, \dots, f_k$ are continuous. Over it $A$ is the union of the graphs of $f_1 < \dots < f_k$, so all its points are good.

*Step 2: the number $\lvert A_x \rvert$ is constant on each open cell $C \subseteq G$.* Let $W \subseteq C$ be a box. Let one coordinate of $x$ move in $W$, and fix the others. All points stay good for the restricted set. So $\lvert A_x \rvert$ does not change, by part 2 of @lem:omin-fiber-count. Two points of $W$ are joined by $n$ such moves. So $\lvert A_x \rvert$ is constant on $W$. For each $k$ the set of all $x \in C$ with $\lvert A_x \rvert = k$ is definable, and it is open and closed in $C$. Since $C$ is definably connected, one of these sets is $C$.

*Step 3.* Take a decomposition of $M^n$ that is compatible with $G$. An open cell $C$ of it contains a box, so by Step 1 it meets $G$ and lies in $G$. By Step 2 the number is constant on $C$. If $C$ has dimension $d < n$, use the map $p_C$. The set of all $(p_C(x), r)$ with $x \in C$ and $r \in A_x$ is a definable subset of $M^{d+1}$ with finite fibers. By $\mathrm{III}_d$ there is a bound. Finitely many cells have a common bound.
:::

::: proof (Proof of $\mathrm{I}_{n+1}$ from $\mathrm{I}_n$, $\mathrm{II}_n$ and $\mathrm{III}_n$)
Let $A_1, \dots, A_m \subseteq M^{n+1}$ be definable. Let $Y$ be the set of all $(x, r)$ such that, for some $i$, each interval around $r$ meets both $(A_i)_x$ and its complement. By o-minimality each fiber $Y_x$ is finite, so $\lvert Y_x \rvert \leq N$ for some $N$. Let $E_k$ be the set of all $x$ with $\lvert Y_x \rvert = k$, and let $f_{k,1} < \dots < f_{k,k}$ be the functions on $E_k$ that list $Y_x$. The points of $Y_x$ cut $M$ into $k + 1$ intervals. Each of these lies in $(A_i)_x$ or misses it, because it is definably connected.

So for $x \in E_k$ there are finitely many cases: which of the points $f_{k,j}(x)$ and which of the intervals lie in $(A_i)_x$, for each $i$. We cut $E_k$ into definable sets by these cases. By $\mathrm{II}_n$ there is for each $f_{k,j}$ a decomposition of $M^n$ on whose cells it is continuous. By $\mathrm{I}_n$ there is one decomposition of $M^n$ that is compatible with all cells of these decompositions and with all the cases. On each of its cells $C$ take the functions $f_{k,1}, \dots, f_{k,k}$ that belong to $C$. The graphs and bands over all $C$ form a decomposition of $M^{n+1}$ that is compatible with each $A_i$.
:::

::: proof (Proof of $\mathrm{II}_{n+1}$ from $\mathrm{I}_{n+1}$ and $\mathrm{II}_d$ with $d \leq n$)
Let $f \colon A \to M$ be definable with $A \subseteq M^{n+1}$. It is sufficient to write $A$ as a finite union of definable sets on which $f$ is continuous, since then $\mathrm{I}_{n+1}$ gives a decomposition compatible with them. We may treat the cells of a decomposition compatible with $A$ one by one. On a cell $C$ of dimension $d \leq n$ use $\mathrm{II}_d$ for the function $f \circ p_C^{-1}$ on the open cell $p_C(C) \subseteq M^d$. So let $C \subseteq A$ be an open cell.

Let $A^*$ be the definable set of the points of $C$ at which $f$ is continuous. We claim that each box $B \subseteq C$ meets $A^*$. Write $B = B' \times I$. For $p \in B'$ all but finitely many $t \in I$ are good for the function $f(p, \cdot)$ in the sense of the proof of @thm:omin-monotonicity. So the set of the $(p, t) \in B$ for which this fails contains no box. By @lem:omin-boxes we can make $B$ smaller such that for each $p \in B'$ the function $f(p, \cdot)$ is continuous on $I$ and constant or strictly monotone.

Let $S$ be the set of all $(p, t) \in B$ such that $f(\cdot, t)$ is not continuous at $p$. By $\mathrm{II}_n$ and @lem:omin-boxes each box in $B'$ contains, for fixed $t$, a box on which $f(\cdot, t)$ is continuous. So $S$ contains no box. We make $B$ smaller again and get $S \cap B = \emptyset$. By @lem:omin-joint the function $f$ is continuous on $B$. This proves the claim.

Take a decomposition compatible with $C$ and $A^*$. Each open cell of it in $C$ contains a box, so it meets $A^*$ and lies in it, and $f$ is continuous there. The other cells have dimension $\leq n$ and are treated above.
:::

The induction is complete, and with it @thm:omin-cell-decomposition and @lem:omin-finiteness. The theorem holds in particular for the semialgebraic sets of Chapter 6. For the circle it gives nothing new. For a set that a long formula with many quantifiers defines in some rich structure it is a strong statement, because the formula shows nothing of it.

::: check chk:omin-cells

1. Write the open triangle with the corners $(0, 0)$, $(1, 0)$ and $(0, 1)$ as a band over an interval.
2. How many cells has a decomposition of $M^2$ that is compatible with one given point $(a, b)$, if it has as few cells as possible?
3. Where does the proof of $\mathrm{I}_{n+1}$ use the finiteness lemma? What could go wrong without it?
:::
