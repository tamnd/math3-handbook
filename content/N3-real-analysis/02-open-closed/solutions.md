---
title: Solutions
---

## Check yourself

::: answer chk:mtop-open-sets
1. The set $\{x_1 x_2 > 0\}$ is the union of the open first quadrant and the open third quadrant. A point $x$ of the first quadrant has the ball of radius $\min(x_1, x_2)$ about it inside the quadrant, and the third quadrant is the same. The point $(1, 0)$ lies in $\{x_1 x_2 \ge 0\}$, and each ball about it contains $(1, -r/2)$, where $x_1 x_2 < 0$.
2. No: each interval about a rational number contains irrational numbers. With the discrete metric each set is open, so $\mathbb{Q}$ is open.
3. Let $s = \sup_k |x_k| < 1$ and $r = 1 - s$. If $d_\infty(x, y) < r/2$, then $|y_k| \le s + r/2$ for each $k$, so $\sup_k |y_k| < 1$. So $B(x, r/2)$ lies in the set.
:::

::: answer chk:mtop-convergence
1. The limit is $(0, 2)$, since $d_1(x_n, (0, 2)) = 1/n + 1/n^2 \le 2/n$. The choice $N = 200$ works.
2. The distance $d_\infty(x_n, 0) = 1/n$, so $x_n \to 0$. Also $d_\infty(y_n, 0) = 1/n$, so $y_n \to 0$.
3. The partial sum is $(3^n - 1)/2$, and $|\tfrac{3^n - 1}{2} - (-\tfrac12)|_3 = |\tfrac{3^n}{2}|_3 = 3^{-n}$. So the limit is $-\tfrac12$.
:::

::: answer chk:mtop-closed-sets
1. $\mathbb{Z}$ is closed, with no limit points. The set $\{1/n\}$ is not closed: its only limit point is $0$, which it misses. The set $\{0\} \cup \{1/n\}$ is closed, with the limit point $0$.
2. If $x_n$ lies on the circle and $x_n \to x$, then each coordinate converges, and $x_{n,1}^2 + x_{n,2}^2 = 1$ gives $x_1^2 + x_2^2 = 1$ in the limit.
3. If $x_n \to x$ in $\ell^\infty$, then $x_{n,k} \to x_k$ for each $k$, and a limit of numbers $\ge 0$ is $\ge 0$. By @thm:mtop-closed-sequential the set is closed.
:::

::: answer chk:mtop-closure
1. The interior is empty, since each interval about $1/n$ contains points outside the set. The closure is $\{0\} \cup \{1/n\}$, and the boundary is the closure.
2. The interior is the punctured open disc $0 < x^2 + y^2 < 1$. The closure is the closed disc $x^2 + y^2 \le 1$. The boundary is the circle $x^2 + y^2 = 1$ with the origin.
3. Both sets contain $A$ and $B$. The set $\overline{A} \cup \overline{B}$ is closed and contains $A \cup B$, so it contains $\overline{A \cup B}$ by @thm:mtop-closure-limits. Conversely $\overline{A} \subseteq \overline{A \cup B}$, since each ball that meets $A$ meets $A \cup B$, and the same for $B$.
:::

::: answer chk:mtop-dense
1. Yes: for $x < y$ there is a rational $q \ne 0$ between $x/\sqrt 2$ and $y/\sqrt 2$, and $q \sqrt 2$ is an irrational number in $(x, y)$. Yes: for $x < y$ choose $k$ with $2^{-k} < y - x$; some multiple $m/2^k$ lies in $(x, y)$.
2. For $x \in \ell^1$, the truncation $(x_1, \dots, x_N, 0, \dots)$ is at $d_1$ distance $\sum_{k > N} |x_k|$, which tends to 0. In $\ell^\infty$ the sequence $(1, 1, 1, \dots)$ is at distance at least 1 from each sequence with finitely many nonzero terms.
3. No. For an integer $n$, $\tfrac12 - n = \tfrac{1 - 2n}{2}$, and $1 - 2n$ is odd, so $|\tfrac12 - n|_2 = 2$. The ball $B(\tfrac12, 1)$ contains no integer.
:::

::: answer chk:mtop-equivalent
1. In $\mathbb{R}^3$, $d_1 \le 3\, d_\infty$, so $s = r/3$ works.
2. No. For the 2-adic metric $2^n \to 0$, and for the usual metric $2^n$ has no limit. By @prop:mtop-equivalent-same-open the metrics are not equivalent.
3. The map $x \mapsto x^3$ is a strictly increasing bijection of $\mathbb{R}$, continuous with a continuous inverse. So $x_n \to x$ exactly when $x_n^3 \to x^3$, and part 3 of @prop:mtop-equivalent-same-open applies. The ratio $|x^3 - y^3|/|x - y| = x^2 + xy + y^2$ takes all values in $(0, \infty)$, so neither metric is at most a constant times the other.
:::

::: answer chk:mtop-subspaces
1. Yes, since $(0, 1] = [-1, 1] \cap (0, 2)$ is the trace of an open set. In $[0, 1]$ it is $[0, 1] \cap (0, 2)$, so it is open. In $(0, 2)$ it is $(0, 2) \cap [0, 1]$, so it is closed.
2. The point $1/n$ has the ball of radius $\tfrac{1}{n} - \tfrac{1}{n+1}$ about it, which meets the subspace only in $1/n$. Each ball about $0$ contains $1/n$ for large $n$, so $\{0\}$ is not open.
3. The open sets are the sets $\{ (x, 0) : x \in U \}$ with $U$ open in $\mathbb{R}$, since the disc $B((x, 0), r)$ meets the axis in the interval of radius $r$ about $x$.
:::

## Exercises

::: solution exr:mtop-open-closed-practice
1. $(0, 1]$ is neither: no interval about 1 lies in it, and $0$ is a limit of its points. $\mathbb{Z}$ is closed and not open. $\{1/n\}$ is neither, since it misses its limit point $0$. The irrational numbers form a set that is neither, since each interval contains rational and irrational numbers.
2. $\{xy > 1\}$ is open, as the set where a continuous function exceeds 1; directly, if $xy > 1$ the product stays above 1 for points close enough. The disc without its vertical diameter, $\{x^2 + y^2 \le 1, x \ne 0\}$ is neither: $(1, 0)$ lies in it with points outside it nearby, and $(0, \tfrac12)$ is a limit of its points. $\mathbb{Q} \times \mathbb{Q}$ is neither.
3. $\{x_1 > 0\}$ is open: the ball of radius $x_1$ about $x$ lies in it. $\{x_k > 0 \text{ for each } k\}$ is neither. It is not open, as in @ex:mtop-open-sets with $x_k = 1/k$. It is not closed, since $\tfrac1n (1, 1, \dots) \to 0$.
:::

::: solution exr:mtop-linf-limits
1. $d_\infty(x_n, 0) = 1/n$, so $x_n \to 0$.
2. The limit is $x = (1, \tfrac12, \tfrac13, \dots)$, since $d_\infty(x_n, x) = \tfrac{1}{n+1}$.
3. A limit would have the coordinates of $(1, 1, 1, \dots)$, but $d_\infty(x_n, (1, 1, \dots)) = 1$. So there is no limit.
4. A limit in $\ell^1$ would also be the limit of each coordinate, so it would be $(1, \tfrac12, \tfrac13, \dots)$, which is not in $\ell^1$. So the sequence has no limit in $\ell^1$.
:::

::: solution exr:mtop-closure-practice
1. Interior $\emptyset$, closure $[0, 1]$, boundary $[0, 1]$.
2. The function $y - x^2$ is continuous, so the interior is the set itself, the closure is $\{y \le x^2\}$, and the boundary is the parabola $y = x^2$.
3. Each $1/m = \tfrac{1}{2m} + \tfrac{1}{2m}$ lies in $A$. The limit points are the numbers $1/m$ and $0$, so the closure is $A \cup \{0\}$. The interior is empty, since $A$ is countable, and the boundary is $A \cup \{0\}$.
4. Each set is open and closed, so $\operatorname{int} A = \overline{A} = A$ and $\partial A = \emptyset$.
:::

::: solution exr:mtop-boundary-closed
1. By part 4 of @thm:mtop-closure-limits, $X \setminus \operatorname{int} A = \overline{X \setminus A}$. So $\partial A = \overline{A} \setminus \operatorname{int} A = \overline{A} \cap \overline{X \setminus A}$, an intersection of closed sets. The formula is the same for $A$ and $X \setminus A$.
2. If $A$ is open and closed, $\overline{A} = A = \operatorname{int} A$, so $\partial A = \emptyset$. If $\partial A = \emptyset$, then $\overline{A} \subseteq \operatorname{int} A \subseteq A \subseteq \overline{A}$, so all three are equal.
3. A point is in $\operatorname{int} A$ when some ball lies in $A$, in $\operatorname{int}(X \setminus A)$ when some ball misses $A$, and in $\partial A$ when neither happens.
4. For $A = \mathbb{Q}$, $\partial A = \mathbb{R}$ and $\partial \mathbb{R} = \emptyset$.
:::

::: solution exr:mtop-derived-closed
1. A ball about $x$ of radius less than the least positive distance from $x$ to the finitely many points of $A$ contains no point of $A$ other than $x$. So $A' = \emptyset \subseteq A$, and $A$ is closed.
2. Let $x$ be a limit point of $A'$ and $r > 0$. The ball $B(x, r)$ contains a point $y \in A'$, and a ball about $y$ inside $B(x, r)$ contains infinitely many points of $A$ by @prop:mtop-limit-point-sequence. So $x \in A'$, and $A'$ contains its limit points.
3. The first formula is part 1 of @thm:mtop-closure-limits. For the second, a ball with infinitely many points of $A \cup B$ has infinitely many points of $A$ or of $B$. If $x$ is not in $A' \cup B'$, some ball about $x$ has finitely many points of $A$ and another finitely many of $B$, and the smaller ball has finitely many of $A \cup B$.
:::

::: solution exr:mtop-normed-ball-closure
1. The closure lies in $\overline{B}(x, r)$, which is closed. If $d(x, y) = r$, the points $y_t = x + t(y - x)$ for $0 < t < 1$ have $d(x, y_t) = t r < r$ and $d(y_t, y) = (1 - t) r \to 0$. So $y$ is in the closure. For the interior: if $d(x, y) = r$, the points $x + t(y - x)$ with $t > 1$ are near $y$ and outside $\overline{B}(x, r)$, so $y$ is not interior.
2. The values of $|\cdot|_2$ are $0$ and the powers of 2, so $|x|_2 < 1$ exactly when $|x|_2 \le \tfrac12$. Closed balls are closed, so $B(0, 1)$ is closed and equals its closure. It misses $1$, which lies in $\overline{B}(0, 1)$.
3. Let $d(x, y) \ge r$. If $z \in B(x, r) \cap B(y, r)$, the ultrametric rule gives $d(x, y) \le \max(d(x, z), d(z, y)) < r$, a contradiction. So $B(y, r)$ misses $B(x, r)$, and the complement of $B(x, r)$ is open.
:::

::: solution exr:mtop-integers-open
1. $B(n, \tfrac12) \cap \mathbb{Z} = \{n\}$, so each set of one point is open, and so is each union of them. Each complement is then open too. A convergent sequence of integers has $|x_n - x| < \tfrac12$ for large $n$, which leaves one integer.
2. The function $n \mapsto 1/n$ is injective, so $d$ is a metric by @ex:ms-metric-from-injection. The ball of radius $\tfrac1n - \tfrac{1}{n+1}$ about $n$ is $\{n\}$, so each set is open for $d$, as for $\delta$. But $d(n, n+1) \to 0$ while $\delta(n, n + 1) = 1$.
3. $\{2\} = Y \cap (1, 3)$ is open and $\{2\} = Y \cap [2, 2]$ is closed. Its complement $[0, 1)$ in $Y$ is then closed and open.
:::

::: solution exr:mtop-arctan-metric
1. The function $\arctan$ is injective, so $d$ is a metric by @ex:ms-metric-from-injection. It is continuous and strictly increasing, with a continuous inverse $\tan$ on $(-\pi/2, \pi/2)$. So $x_n \to x$ exactly when $\arctan x_n \to \arctan x$, and part 3 of @prop:mtop-equivalent-same-open applies.
2. $d(x, y) < \pi$ for all $x$ and $y$, while $|x - y|$ is unbounded. So $|x - y| \le b\, d(x, y)$ fails for each $b$.
3. $\arctan n \to \pi/2$, so $d(m, n) \to 0$. If $n \to x$ for $d$, then $\arctan n \to \arctan x < \pi/2$, a contradiction.
:::

::: solution exr:mtop-closed-lean
Mathlib has both facts, and the second needs the property `∀ᶠ n in atTop, x n ∈ s`, which holds for all `n`:

```lean
example {X : Type*} [MetricSpace X] (a : X) (r : ℝ) :
    IsClosed (Metric.closedBall a r) :=
  Metric.isClosed_closedBall

example {X : Type*} [MetricSpace X] {s : Set X} (hs : IsClosed s)
    {x : ℕ → X} {a : X} (hx : ∀ n, x n ∈ s)
    (ha : Filter.Tendsto x Filter.atTop (nhds a)) : a ∈ s :=
  hs.mem_of_tendsto ha (Filter.Eventually.of_forall hx)
```
:::

::: solution exr:mtop-binary-compute
1. Two different words differ at some place, where the letters are 0 and 1, so the largest difference is 1. The program checks $2^n (2^n - 1)/2$ pairs, about $8 \cdot 10^6$ for $n = 12$.
2. At place $k$ the words $v$ and $w_k$ differ, so $d_\infty(v, w_k) = 1$.
3. Let $x_1, x_2, \dots$ be points of $\ell^\infty$. Round each term of $x_n$ to the nearer of 0 and 1, and let $v$ differ from the rounded $x_k$ at place $k$. Then $|v_k - x_{k,k}| \ge \tfrac12$, so $x_k \notin B(v, \tfrac12)$ for each $k$. So the sequence misses one of the balls, as in the proof of @thm:mtop-linf-not-separable.
:::

::: solution exr:mtop-countable-base
1. Let $U$ be open and $x \in U$, with $B(x, 2/m) \subseteq U$. Choose $a \in D$ with $d(a, x) < 1/m$. Then $x \in B(a, 1/m) \subseteq B(x, 2/m) \subseteq U$. So $U$ is the union of the balls $B(a, 1/m) \subseteq U$ with $a \in D$, a countable family.
2. Choose a point in each nonempty member of the base. Each ball contains a member, so it contains a chosen point, and the chosen points form a countable dense set.
3. The traces on $Y$ of a countable base of $X$ form a countable base of $Y$ by @prop:mtop-relatively-open, and part 2 applies.
4. The set $\mathbb{Q} \times (\mathbb{Q} \setminus \{0\})$ is dense in $\mathbb{R}^2$ and misses the axis. So the dense set of $X$ does not give one for $Y$, and the proof goes through the base.
:::

::: solution exr:mtop-open-sets-of-r
1. Each interval in the union contains $x$, so the union is an interval, and it is open as a union of open sets. If $I_x$ and $I_y$ meet, then $I_x \cup I_y$ is an open interval in $U$ that contains $x$, so it lies in $I_x$. In the same way it lies in $I_y$, and $I_x = I_y$.
2. A rational number in each interval gives an injection from the set of the intervals into $\mathbb{Q}$, which is countable. Each point $x$ of $U$ lies in $I_x$, so $U$ is their union.
3. No. An open square is not a union of disjoint open discs: two of the discs would be needed, and the square cannot split into two disjoint nonempty open sets, as Chapter 6 shows.
:::

::: solution exr:mtop-sequences-c0
1. Let $x_n \in c_0$ and $x_n \to x$ in $\ell^\infty$. Given $\varepsilon$, choose $n$ with $d_\infty(x_n, x) < \varepsilon/2$, and then $K$ with $|x_{n,k}| < \varepsilon/2$ for $k \ge K$. Then $|x_k| < \varepsilon$ for $k \ge K$, so $x \in c_0$.
2. The sequences of rational numbers with finitely many nonzero terms form a countable set. Given $x \in c_0$ and $\varepsilon$, choose $K$ with $|x_k| < \varepsilon$ for $k > K$, and rational $q_k$ within $\varepsilon$ of $x_k$ for $k \le K$. Then $d_\infty(x, q) < \varepsilon$.
3. The indicator functions $\chi_S$ of the subsets $S$ of $X$ are pairwise at distance 1. An infinite set $X$ contains a copy of $\mathbb{N}$, so it has uncountably many subsets by @cor:card-power-nat-uncountable. The proof of @thm:mtop-linf-not-separable then works.
:::

::: solution exr:mtop-cantor-set
1. Each $C_n$ is a finite union of closed intervals, so it is closed, and $C$ is an intersection of closed sets. The set $C_n$ contains no interval longer than $3^{-n}$, so $C$ contains no interval.
2. Let $x \in C$ and $r > 0$. Choose $n$ with $3^{-n} < r$. The point $x$ lies in an interval of $C_n$ of length $3^{-n}$, and both of its ends lie in $C$. One of them differs from $x$ and lies in $B(x, r)$.
3. The first $n$ ternary digits of $x$ fix the interval of $C_n$ that contains $x$. Removing the middle thirds removes the numbers that need a digit 1 at some place. The map from $\{0, 1\}^{\mathbb{N}}$ that sends $(b_k)$ to $\sum 2 b_k 3^{-k}$ is injective onto $C$, so $C$ is uncountable by @thm:cantor-diagonal.
:::

::: solution exr:mtop-derived-sets
1. $A' = \{0\} \cup \{1/m : m \ge 1\}$, $A^{(2)} = \{0\}$ and $A^{(3)} = \emptyset$.
2. The set of the sums $1/n_1 + \dots + 1/n_k$ with all $n_i \ge 1$. Its derived set is the set of such sums with $k - 1$ terms together with 0, and induction gives $A^{(k)} = \{0\}$.
3. Let $A_k$ be a set as in part 2, scaled to lie in $[0, \tfrac12]$, and let $A = \bigcup_k (k + A_k)$. Then $A^{(j)}$ contains the point $k$ exactly when $k \ge j$, so each $A^{(j)}$ is nonempty and no point lies in all of them.
:::

::: solution exr:mtop-cantor-bendixson
1. Let $x \in F \setminus P$. Some interval about $x$ meets $F$ in a countable set, and a smaller interval $J$ with rational ends contains $x$ and does the same. There are countably many such $J$, and $F \setminus P$ lies in the union of the countable sets $F \cap J$.
2. A condensation point of $F$ is a limit point of $F$, so it lies in $F$, which is closed. If $x$ is a limit point of $P$, each ball about $x$ contains a ball about a point of $P$, so it has uncountably many points of $F$; thus $P$ is closed. If $x \in P$ and $B(x, r)$ met $P$ only in $x$, then $B(x, r) \cap F$ would lie in $\{x\}$ together with $B(x, r) \cap (F \setminus P)$, which is countable by part 1, a contradiction.
3. $F = P \cup (F \setminus P)$.
:::

::: solution exr:mtop-perfect-uncountable
1. Start with a closed interval $I_\emptyset$ of length at most 1 whose interior meets $P$. Given $I_s$, its interior meets $P$ in a point $x$, which is not isolated, so the interior has two different points $y$ and $z$ of $P$. Choose disjoint closed intervals about $y$ and $z$ inside $I_s$, with $y$ and $z$ inside them and lengths at most $2^{-|s| - 1}$.
2. The intervals along $\sigma$ are nested and closed with lengths tending to 0, so by the nested interval property (@prop:reals-nested-intervals) they meet in one point $f(\sigma)$. Each contains a point of $P$, and these points converge to $f(\sigma)$, so $f(\sigma) \in P$ since $P$ is closed. If $\sigma \ne \tau$ differ first at place $n$, then $f(\sigma)$ and $f(\tau)$ lie in disjoint intervals.
3. By part 2 and @thm:cantor-diagonal, $P$ is uncountable. An uncountable closed set is a perfect set and a countable set by @exr:mtop-cantor-bendixson, and the perfect part is nonempty, so it contains such a copy.
:::
