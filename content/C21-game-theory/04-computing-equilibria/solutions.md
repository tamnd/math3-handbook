---
title: Solutions
---

## Check yourself

::: answer chk:lmkh-opening
1. No. Against row $1$ the column player gets $3, 4, 1$, so column $2$ is better than column $1$.
2. Five: four pairs of size $1$ and one of size $2$.
3. The row player gets $\frac52$, since $A y = \frac52 \mathbf 1$, and the column player gets $3$.
:::

::: answer chk:lmkh-supports
1. No. Against row $1$ both columns give the column player $1$, so the pure strategy $e_1$ has two best responses.
2. By @prop:lmkh-supports, only pairs of equal size: $2 \cdot 3 = 6$ pairs of size $1$ and $\binom22 \binom32 = 3$ of size $2$, so $9$.
3. Part 1 of @prop:lmkh-supports says that the supports of an equilibrium have equal size.
:::

::: answer chk:lmkh-polytopes
1. Only the label $3$. Here $x_3 = 0$, and both columns give $\frac9{10} < 1$.
2. The point $0$ of $P$ has the labels $1, \dots, m$, and the point $0$ of $Q$ has $m + 1, \dots, m + n$.
3. The vertices $(\frac1{10}, \frac3{10})$ and $(\frac18, \frac14)$, where $4 y_1 + 2 y_2 = 1$.
:::

::: answer chk:lmkh-algorithm
1. The label $4$ belongs to $y_1 = 0$, so the first step is in $Q$. It moves $v$ along the $y_1$ axis to $(\frac16, 0)$ and picks up the label $1$.
2. The node $(0, 0)$ has degree $1$, and the walk leaves it by its only edge. To come back the walk would need a second edge at $(0, 0)$.
3. The total number is odd, so the number of the other equilibria is odd. In particular there is a third one.
:::

::: answer chk:lmkh-long-paths
1. With $3d/2 = 12$ we get $N(8, 1) = f_{12} - 1 = 377 - 1 = 376$.
2. One is an odd number.
3. Its supports are full, so a loop that starts with the pair of size $d$ finds it at the first test.
:::

::: answer chk:lmkh-ppad
1. For $x \ne 0^n$ both equations of a solution hold. For $x = 0^n$ we get $\operatorname{pred}(\operatorname{succ}(0^n)) = \operatorname{succ}(0^n) \ne 0^n$. So $0^n$ is the only solution: it is the end of a line with no edge.
2. With $\operatorname{succ}(0^n) \ne 0^n$ it makes sure that no edge goes into $0^n$, so that $0^n$ is a known start. Without it, a cyclic permutation $\operatorname{succ}$ of all strings with its inverse $\operatorname{pred}$ would be an instance without solutions.
3. The map $g$: it reads the pair $(u, v)$ from the string and returns $(\bar x, \bar y)$.
:::

::: answer chk:lmkh-approximate
1. Yes. Both regrets are at most $\frac12 \le \frac34$.
2. With $x = e_k$ the regret of the column player can be $1$, for example if $B_{kj} = 0$ and $B_{kl} = 1$ for some $l$. The mixture keeps half of the row $i$, against which $j$ is best.
3. $k = \lceil 1200 \ln 10^6 \rceil = \lceil 16578.6 \rceil = 16579$.
:::

::: answer chk:lmkh-classes
1. The linear program of @alg:lpsx-game uses that the gain of one player is the loss of the other. In a general game the two problems of the players are not dual to each other, and the condition that each used strategy is a best response is not linear.
2. A solution exists, since the set of equilibria is compact and the payoff sum is continuous. But no fast test is known that a given equilibrium has the maximum sum, so the problem is not known to be in TFNP.
:::

::: answer chk:lmkh-next
1. An equilibrium of a zero-sum game, by linear programming; a Nash equilibrium of a bimatrix game is PPAD-complete.
2. @thm:lmkh-ppad-complete: Nash equilibria are hard to find, while correlated equilibria solve a linear program.
:::

## Exercises

::: solution exr:lmkh-two-by-two
The best column against rows $1$ and $2$ is $2$ and $1$, and the best row against columns $1$ and $2$ is $1$ and $2$. So in each pure pair one player gains by a change: at $(1, 1)$ and $(2, 2)$ the column player, at $(1, 2)$ and $(2, 1)$ the row player. For the full supports the column player is indifferent when $2 x_2 = x_1$, so $x = (\frac23, \frac13)$, and the row player when $2 y_1 = y_2$, so $y = (\frac13, \frac23)$. Both are positive, so this is the only equilibrium.
:::

::: solution exr:lmkh-labels-two-by-two
Now $A = \begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix}$ and $B = \begin{pmatrix} 1 & 2 \\ 3 & 1 \end{pmatrix}$. $P$ has $x_1 + 3 x_2 \le 1$ (label $3$) and $2 x_1 + x_2 \le 1$ (label $4$), with the vertices $(0, 0)$, $(\frac12, 0)$, $(0, \frac13)$, $(\frac25, \frac15)$ and the labels $\{ 1, 2 \}$, $\{ 2, 4 \}$, $\{ 1, 3 \}$, $\{ 3, 4 \}$. $Q$ has $3 y_1 + y_2 \le 1$ (label $1$) and $y_1 + 2 y_2 \le 1$ (label $2$), with the vertices $(0, 0)$, $(\frac13, 0)$, $(0, \frac12)$, $(\frac15, \frac25)$ and the labels $\{ 3, 4 \}$, $\{ 1, 4 \}$, $\{ 2, 3 \}$, $\{ 1, 2 \}$. Besides $(0, 0)$ the only completely labeled pair is $[(\frac25, \frac15) \mid (\frac15, \frac25)]$, the equilibrium of @exr:lmkh-two-by-two. For $k = 1$: $u \to (\frac12, 0)$ picks up $4$; $v \to (0, \frac12)$ picks up $2$; $u \to (\frac25, \frac15)$ picks up $3$; $v \to (\frac15, \frac25)$ picks up $1$.
:::

::: solution exr:lmkh-degenerate
Row $1$ gives $2$ against every $y$ and row $2$ gives $y_1 \le 1$, so row $2$ is never a best response and every equilibrium has $x = e_1$. Against $e_1$ both columns give $1$, so every $y$ is a best response. So the equilibria are the pairs $(e_1, y)$ with $y \in \Delta_2$. For $y = (\frac12, \frac12)$ the supports have the sizes $1$ and $2$. The condition fails at $x = e_1$: $|\mathrm{BR}_2(e_1)| = 2 > 1 = |\operatorname{supp} e_1|$.
:::

::: solution exr:lmkh-eol-eight
The edges are $000 \to 011 \to 101$, $110 \to 001$ and the cycle $010 \to 111 \to 010$. The string $100$ has $\operatorname{succ}(100) = \operatorname{pred}(100) = 100$ and is a single node. The solutions are $001$ and $101$, with $\operatorname{pred}(\operatorname{succ}(x)) \ne x$, and $110$, with $\operatorname{succ}(\operatorname{pred}(110)) = 001 \ne 110$. The walk visits $000$, $011$, $101$ and stops at $101$ after two steps.
:::

::: solution exr:lmkh-support-three
The best columns against the rows $1, 2, 3$ are $2, 3, 3$, and the best rows against the columns $1, 2, 3$ are $1, 3, 2$. A pure pair is an equilibrium only if each strategy is best against the other, and this holds only for $(2, 3)$. So $8$ pure pairs fail in step 3. For size $2$ the pair $(\{ 1, 3 \}, \{ 1, 2 \})$ is the equilibrium of @sec:lmkh-opening, and the other eight fail as follows.

| $I$ | $J$ | Failure |
| --- | --- | --- |
| $1, 2$ | $1, 2$ | $x = (0, 1, 0)$ is not positive on $I$ |
| $1, 2$ | $1, 3$ | $x = (\frac13, \frac23, 0)$; column $2$ gives $\frac{10}3 > 3$ |
| $1, 2$ | $2, 3$ | $y = (0, 1, 0)$ is not positive on $J$ |
| $1, 3$ | $1, 3$ | $y = (-\frac12, 0, \frac32)$ |
| $1, 3$ | $2, 3$ | $x = (\frac25, 0, \frac35)$; column $1$ gives $3 > \frac{14}5$ |
| $2, 3$ | $1, 2$ | $x = (0, 1, 0)$ |
| $2, 3$ | $1, 3$ | no solution: $3 (x_2 + x_3) = 4 (x_2 + x_3)$ |
| $2, 3$ | $2, 3$ | $x = (0, 2, -1)$ |
:::

::: solution exr:lmkh-by-hand
$P$ has $x_1 + x_2 + 3 x_3 \le 1$ (label $4$) and $4 x_1 + 2 x_2 + 2 x_3 \le 1$ (label $5$). Its vertices are $0$ $\{ 1, 2, 3 \}$, $(\frac14, 0, 0)$ $\{ 2, 3, 5 \}$, $(0, \frac12, 0)$ $\{ 1, 3, 5 \}$, $(0, 0, \frac13)$ $\{ 1, 2, 4 \}$, $(\frac1{10}, 0, \frac3{10})$ $\{ 2, 4, 5 \}$ and $(0, \frac14, \frac14)$ $\{ 1, 4, 5 \}$. $Q$ has $3 y_1 + y_2 \le 1$, $4 y_1 + 3 y_2 \le 1$ and $2 y_1 + 5 y_2 \le 1$ (labels $1, 2, 3$), with the vertices $0$ $\{ 4, 5 \}$, $(\frac14, 0)$ $\{ 2, 5 \}$, $(0, \frac15)$ $\{ 3, 4 \}$ and $(\frac17, \frac17)$ $\{ 2, 3 \}$. Row $2$ strictly dominates row $1$, so $(A y)_1 < (A y)_2 \le 1$ for $y \ne 0$, and no point of $Q$ has the label $1$. The only equilibrium is $\bar x = (0, \frac12, \frac12)$, $\bar y = (\frac12, \frac12)$. The paths, with the new label after each vertex:

| $k$ | Steps | Path |
| --- | --- | --- |
| $1$ | $5$ | $u = (\frac14, 0, 0)$ $5$; $v = (0, \frac15)$ $3$; $u = (\frac1{10}, 0, \frac3{10})$ $4$; $v = (\frac17, \frac17)$ $2$; $u = (0, \frac14, \frac14)$ $1$ |
| $2$ | $4$ | $u = (0, \frac12, 0)$ $5$; $v = (0, \frac15)$ $3$; $u = (0, \frac14, \frac14)$ $4$; $v = (\frac17, \frac17)$ $2$ |
| $3$ | $4$ | $u = (0, 0, \frac13)$ $4$; $v = (\frac14, 0)$ $2$; $u = (0, \frac14, \frac14)$ $5$; $v = (\frac17, \frac17)$ $3$ |
| $4$ | $4$ | $v = (\frac14, 0)$ $2$; $u = (0, \frac12, 0)$ $5$; $v = (\frac17, \frac17)$ $3$; $u = (0, \frac14, \frac14)$ $4$ |
| $5$ | $4$ | $v = (0, \frac15)$ $3$; $u = (0, 0, \frac13)$ $4$; $v = (\frac17, \frac17)$ $2$; $u = (0, \frac14, \frac14)$ $5$ |
:::

::: solution exr:lmkh-different-ends
$P$ has $2 x_1 + x_2 \le 1$ (label $3$) and $x_1 + 3 x_2 \le 1$ (label $4$), with the vertices $(\frac12, 0)$ $\{ 2, 3 \}$, $(0, \frac13)$ $\{ 1, 4 \}$ and $(\frac25, \frac15)$ $\{ 3, 4 \}$ besides $0$. $Q$ has $3 y_1 + y_2 \le 1$ (label $1$) and $y_1 + 2 y_2 \le 1$ (label $2$), with $(\frac13, 0)$ $\{ 1, 4 \}$, $(0, \frac12)$ $\{ 2, 3 \}$ and $(\frac15, \frac25)$ $\{ 1, 2 \}$. For $k = 1$ the path is $u = (\frac12, 0)$, $v = (\frac13, 0)$, and for $k = 3$ it is $v = (\frac13, 0)$, $u = (\frac12, 0)$: both end at $(e_1, e_1)$. For $k = 2$ and $k = 4$ the same steps on the axes of $x_2$ and $y_2$ end at $(e_2, e_2)$. The third equilibrium is $[(\frac25, \frac15) \mid (\frac15, \frac25)]$, that is $\bar x = (\frac23, \frac13)$, $\bar y = (\frac13, \frac23)$. In $G_1$ drop its label $1$ in $Q$: $v \to (0, \frac12)$ picks up $3$; then $u \to (0, \frac13)$ picks up $1$. So this path of $G_1$ joins the mixed equilibrium to $(e_2, e_2)$.
:::

::: solution exr:lmkh-dominant
Let $(x, y)$ be an equilibrium. For $i \ne 1$, $(A y)_1 > (A y)_i$, so row $i$ is not a best response, and $x_i = 0$ by @prop:sgam-support. So $x = e_1$. The columns in $\operatorname{supp} y$ are best responses to $e_1$, and by nondegeneracy $e_1$ has one best response $j$. So $y = e_j$. Conversely, $(e_1, e_j)$ is an equilibrium, since row $1$ is best against every $y$. So the game has exactly one equilibrium, in agreement with @prop:lmkh-odd.
:::

::: solution exr:lmkh-half-tight
From row $1$: row $1$ of $B$ is $(0, 1)$, so $j = 2$, and column $2$ of $A$ is $(0, 1)$, so $k = 2$. Then $x = (\frac12, \frac12)$ and $y = e_2$. The row player gets $\frac12$ and could get $1$, and the column player gets $\frac12$ from each column. So the largest regret is $\frac12$. From row $2$ we get $j = k = 1$, $y = e_1$, and again the regret $\frac12$ of the row player. The pair $x = y = (\frac12, \frac12)$ is an exact equilibrium.
:::

::: solution exr:lmkh-late-support
Here $A_{ij} = c(j - i)$, with $c(0) = 2$, $c(1) = 1$, $c(2) = 3$ and indices mod $3$, and $B_{ij} = c(i - j)$. So the shift maps the game to itself, and a pair $(I, J)$ to a pair that passes or fails the same tests. The best row against column $j$ is $i = j + 1$, and the best column against row $i$ is $j = i + 1$. Both together give $i = i + 2$, so no pure pair is an equilibrium. A pair of size $2$ is $I = [3] \setminus \{ a \}$, $J = [3] \setminus \{ b \}$, and up to the shift $a = 3$. For $b = 3$ the column player needs $2 x_1 + x_2 = 3 x_1 + 2 x_2$, so $x_1 + x_2 = 0$: no solution. For $b = 2$, $x = (\frac23, \frac13, 0)$, and column $2$ gives $\frac83 > \frac53$. For $b = 1$, $y = (0, \frac23, \frac13)$, and row $3$ gives $\frac83 > \frac53$. So all $9$ pairs of size $2$ fail. Every row of $A$ and every column of $B$ sums to $6$, so $A \frac13 \mathbf 1 = B^{\mathsf T} \frac13 \mathbf 1 = 2 \cdot \mathbf 1$, and the uniform pair is an equilibrium. By @prop:lmkh-supports it is the only one, and the loop reaches it at the $19$th pair.
:::

::: solution exr:lmkh-random-games
From the folder `examples`, the command `LMKH_EX11=1000 go test -v -timeout 30m -run Exercise11 ./C21/lemke/` runs the test `TestExercise11`, with the seed $11$. Our run took about $12$ minutes, more than the default limit of $10$, and `-v` prints the results. The table counts the games by the number of distinct equilibria that the $20$ paths found.

| Equilibria | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| ------------ | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- |
| Games | 37 | 117 | 287 | 272 | 183 | 76 | 22 | 4 | 2 |

The mean is $3.795$. Over the $20000$ paths the length had the minimum $2$, the median $8$, the mean $10.68$ and the maximum $95$. So on random games the paths are short, far below the bound $\binom{20}{10}^2$ on the number of vertex pairs, and the long paths of @thm:lmkh-savani-von-stengel come from a special structure.
:::

::: solution exr:lmkh-lmm-constant
Each of the $2n$ events has a probability of at most $2 e^{-k \varepsilon^2 / 2}$, so their union has a probability of at most $4 n e^{-k \varepsilon^2 / 2}$. This is less than $1$ exactly when $k > 2 \ln(4n) / \varepsilon^2$, and the rest of the proof does not change. For $n \ge 3$ we have $4 < n^2$, so $2 \ln(4n) < 6 \ln n$, and every $k \ge 6 \ln n / \varepsilon^2$ works. For $n = 100$ and $\varepsilon = 0.1$ the bounds are $k = 1199$ from $200 \ln 400 \approx 1198.3$, $k = 2764$ from $600 \ln 100 \approx 2763.1$, and $k = 5527$ from the text.
:::

::: solution exr:lmkh-sperner-eol
Call a door of a cell an entry of the cell if the crossing goes into the cell, and an exit if not. A door in two cells is an exit of one and an entry of the other. By @lem:nfix-doors, part 2, the only door in one cell is the door on the bottom, and the drawing makes it an entry. Go around a cell counterclockwise. If the labels on a side read $0$ then $1$, the side is an entry, and if they read $1$ then $0$, an exit. A cell with the labels $0, 0, 1$ or $0, 1, 1$ has one side of each kind and one side with equal labels. A fully labeled cell has one door: an entry if its labels read $0, 1, 2$ and an exit if they read $0, 2, 1$.

Code a cell by its base and permutation, as in @lem:nfix-kuhn-cells. Let $\operatorname{succ}(C)$ be the cell across the exit of $C$ and $\operatorname{pred}(C)$ the cell across its entry, and let $\operatorname{succ}(O)$ be the cell of the bottom door and $\operatorname{pred}(O) = O$ for the outside $O$. Where a door is missing, and on strings that code no cell, the map returns its argument. The circuits evaluate $\lambda$ at three points and apply the rules of @lem:nfix-kuhn-cells, so their size is polynomial in $\log k$ and in the size of $\lambda$. The edges are the crossings. A cell with two doors has an edge in and an edge out, and a cell without doors is a single node. So a solution is a cell with exactly one door, and by @lem:nfix-doors it is fully labeled. The graph is a union of paths and cycles. The path from $O$ and the other paths each have one end, and only the other paths have a start other than $O$. So the ends outnumber the starts by one.
:::

::: solution exr:lmkh-symmetric
With $B = C^{\mathsf T}$ we get $P = \{ x \ge 0 : C x \le \mathbf 1 \} = S$, and also $Q = S$. Let $z \in S$ have all labels, and look at the pair $(z, z)$. A row $i$ is a label of $x = z$ if $z_i = 0$ and of $y = z$ if $(C z)_i = 1$. A column $n + j$ is a label of $x = z$ if $(C z)_j = 1$ and of $y = z$ if $z_j = 0$. So $(z, z)$ is completely labeled, and by @prop:lmkh-labels $(\bar z, \bar z)$ is an equilibrium. For the path, read the labels of $S$ as the labels of $P$, with $n + j$ read as $j$. By @lem:lmkh-simple each vertex of $S$ lies on exactly $n$ inequalities, and dropping one of them leads along an edge to a new inequality. Let $H_k$ join the vertices whose labels include $[n] \setminus \{ k \}$ along these edges. A vertex with all $n$ labels has one allowed edge, the one that drops $k$, and $0$ is such a vertex. Any other vertex of $H_k$ has the label $h \ne k$ twice and two allowed edges. The proof of @thm:lmkh-lemke-howson now shows that the path from $0$ ends at a vertex $z \ne 0$ with all $n$ labels.
:::

::: solution exr:lmkh-index
Let $w$ be a vertex of a simple polytope in $\mathbb{R}^d$, on the facets with the independent normals $N_1, \dots, N_d$. Leave facet $i$ along the edge with the direction $t$: then $N_j^{\mathsf T} t = 0$ for $j \ne i$ and $N_i^{\mathsf T} t < 0$. At the other end a new facet with the normal $N'$ becomes tight, so $N'^{\mathsf T} t > 0$. Write $N' = \sum_j \alpha_j N_j$. Then $N'^{\mathsf T} t = \alpha_i N_i^{\mathsf T} t$, so $\alpha_i < 0$. If $N'$ replaces $N_i$ in the same column, the determinant is multiplied by $\alpha_i$, and its sign changes.

Apply this to $P \times Q$, where a step of $G_k$ is an edge of the product. At a node $w$ of a path, let $e$ be the facet that the path leaves next. Let $M(w, e)$ have $e$ in column $k$ and each other facet in the column of its label. At a node that is not completely labeled, the second facet with the shared label $h$ is in column $h$. Let $\sigma(w, e) = \operatorname{sgn} \det M(w, e)$. The step replaces $e$ by the new facet $e'$ in column $k$, and the sign changes. If the label $h'$ of $e'$ is $k$, the path ends, and the matrix is that of the end in label order. If not, the path next leaves the other facet $f$ with the label $h'$, which is in column $h'$, and $M(w', f)$ comes from swapping the columns $k$ and $h'$, so the sign changes back. So $\sigma$ is constant along the path. At the start, $M$ is the matrix in label order, so $\sigma$ is the sign of the start, and the end has the opposite sign. In $G_1$ the paths pair the completely labeled pairs, $(0, 0)$ among them, into pairs of opposite sign. So the equilibria with the sign opposite to that of $(0, 0)$ are one more than the others.
:::

::: solution exr:lmkh-lean-eol
Suppose that no string is a solution of the first kind, so that $\operatorname{pred}(\operatorname{succ}(x)) = x$ for all $x$. Then $\operatorname{succ}$ is injective, since $\operatorname{succ}(x) = \operatorname{succ}(x')$ gives $x = \operatorname{pred}(\operatorname{succ}(x)) = \operatorname{pred}(\operatorname{succ}(x')) = x'$. And $\operatorname{succ}$ misses $0^n$: $\operatorname{succ}(x) = 0^n$ gives $x = \operatorname{pred}(0^n) = 0^n$, and then $\operatorname{succ}(0^n) = 0^n$, which the instance excludes. This contradicts the theorem below, with $V = \{ 0, 1 \}^n$ and the point $0^n$. Lean 4 with Mathlib accepts this file.
```lean
import Mathlib

/-- A map of a finite type into itself that misses a point is not injective. -/
theorem eol_total {V : Type*} [Finite V] (s : V → V) (src : V) (h : ∀ x, s x ≠ src) :
    ¬ Function.Injective s := by
  intro hs
  obtain ⟨x, hx⟩ := (Finite.injective_iff_surjective.mp hs) src
  exact h x hx
```
:::
