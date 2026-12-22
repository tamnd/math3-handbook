---
title: Solutions
---

## Check yourself

::: answer chk:cpt-covers
1. The intervals $(-1, n)$ with $n \ge 1$ cover $[0, \infty)$, and finitely many of them have the union $(-1, N)$, which misses $N$. The intervals $(1/n, 1)$ with $n \ge 2$ cover $(0, 1)$, and finitely many of them have the union $(1/N, 1)$, which misses $1/(2N)$.
2. The set $L$ is closed by @prop:cpt-closed-bounded, so $K \cap L$ is a closed set of $X$ that lies inside the compact set $K$. By @prop:cpt-closed-subset it is compact.
3. No. The points $1/n$ tend to $0$, which is not in the set, so the set is not closed and not compact by @prop:cpt-closed-bounded. The point $1$ is already in the set, as $1/1$. With the point $0$ added, the set is compact. An open cover has a member $U$ that contains $0$ and a member $V$ that contains $1$. Then $U$ contains $1/n$ for all large $n$, and $V$ contains $1 + 1/n$ for all large $n$. Finitely many more members cover the remaining points.
:::

::: answer chk:cpt-sequential
1. The sequence $x_n = n$ has no convergent subsequence, since the terms of a subsequence are at pairwise distances at least $1$. A sequence in $\mathbb{Z}$ converges only when it is constant from some place on. So a sequence in $\mathbb{Z}$ has a convergent subsequence exactly when it takes some value infinitely often.
2. The terms lie on the unit circle, which is closed and bounded in $\mathbb{R}^2$. By @prop:cpt-rm-sequential some subsequence converges to a point of the circle. The limit lies on the circle because the circle is closed (@thm:mtop-closed-sequential).
3. A convergent subsequence is a Cauchy sequence, so two of its terms with large indices are at distance less than $\delta$. The terms of the sequence are at pairwise distances at least $\delta$, so this is impossible.
:::

::: answer chk:cpt-totally-bounded
1. For $d_\infty$ the ball $B(s, \tfrac14)$ is an open square of side $\tfrac12$. In each coordinate, the open intervals of length $\tfrac12$ about $0.2$, $0.5$ and $0.8$ cover $[0, 1]$. So the $9$ points $(a, b)$ with $a, b \in \{0.2, 0.5, 0.8\}$ form a $\tfrac14$-net. Fewer points do not suffice: the $9$ points $(i/2, j/2)$ with $i, j \in \{0, 1, 2\}$ are at pairwise distances at least $\tfrac12$, so no ball of radius $\tfrac14$ contains two of them. So $N([0, 1]^2, \tfrac14) = 9$.
2. Let $A$ be totally bounded and $\varepsilon > 0$. Take a finite $(\varepsilon/2)$-net $S$ of $A$. Each point $y$ of the closure of $A$ has a point $a \in A$ with $d(y, a) < \varepsilon/2$, and $a$ has a point $s \in S$ with $d(a, s) < \varepsilon/2$. So $d(y, s) < \varepsilon$, and $S$ is a finite $\varepsilon$-net of the closure.
3. The map $n \mapsto 2^{-n}$ is an isometry from this space onto the set of the powers $2^k$, $k \in \mathbb{Z}$, of $\mathbb{R}$. For $n = -k$ with $k \ge 1$ we get $d(n, 0) = 2^k - 1$, so the space is not bounded and not totally bounded. The part $\{ n \ge 0 \}$ is totally bounded, since its image lies in $[0, 1]$.
:::

::: answer chk:cpt-equivalence
1. The proof assumes that $\mathbb{R}$ is compact, and this assumption fails. For $x_n = n$, each $y \in \mathbb{R}$ has the ball $B(y, 1)$, which contains at most two terms. These balls cover $\mathbb{R}$, and a finite subcover would contain only finitely many terms, so it does not exist.
2. The number $\tfrac16$. For $x \le \tfrac12$ the ball $B(x, \tfrac16)$ in $[0, 1]$ lies in $[0, \tfrac23)$, and for $x \ge \tfrac12$ it lies in $(\tfrac13, 1]$. No larger number works, since a ball about $\tfrac12$ of radius more than $\tfrac16$ contains $\tfrac13$ and $\tfrac23$.
3. The closed unit ball of $\ell^2$ is complete and bounded, and it is not compact by @ex:cpt-l2-ball-not-tb. The set $\mathbb{N}$ with the discrete metric is another example. The interval $(0, 1)$ is totally bounded and not compact, since it is not complete.
:::

::: answer chk:cpt-heine-borel
1. The closed unit ball of $\mathbb{R}^5$ for $d_1$ is closed and bounded, so it is compact. The ring $1 \le d_2(x, 0) < 2$ misses the points with $d_2(x, 0) = 2$, which are limits of its points, so it is not closed and not compact. The graph is bounded, but the points $(0, y)$ with $|y| \le 1$ are limits of its points and do not lie on it, so it is not closed and not compact.
2. The set is closed in $\ell^2$, since limits keep the inequalities $|x_n| \le 2^{-n}$, as in the proof of @prop:cpt-hilbert-cube. For total boundedness, the proof of @prop:cpt-hilbert-cube works with $\sum_{n > N} 4^{-n}$ in place of $\sum_{n > N} 1/n^2$. By @cor:cpt-closed-totally-bounded the set is compact.
3. Cantor's intersection theorem (@thm:cmpl-cantor-intersection) needs nested nonempty closed sets with diameters that tend to $0$. With open cubes, the intersection could be empty, as the intervals $(0, 1/n)$ show.
:::

::: answer chk:cpt-products
1. A point of $F_{n+1}$ has $x_1 = \dots = x_{n+1} = 0$, so it lies in $F_n$. Each $F_n$ contains $0$ and $e^{(n+1)}$. A point of the intersection has all terms $0$, so the intersection is $\{0\}$.
2. Two of the points $e^{(k)}$ are at distance $\sqrt 2$, so a ball of radius $\tfrac12$ contains at most one of them and no sequence of different points of $G_n$ converges. So $G_n$ has no limit points outside itself and is closed. Each $G_n$ lies in the unit ball, $G_{n+1} \subseteq G_n$, and $e^{(k)} \notin G_{k+1}$, so the intersection is empty. This does not contradict @cor:cpt-nested-compact, since the sets $G_n$ are not compact.
3. The distance between $0, 0, 0, \dots$ and $1, 1, 1, \dots$ is $\sum_{n \ge 1} 2^{-n} = 1$. Two sequences that differ only in place $n$ are at distance $2^{-n}$.
:::

::: answer chk:cpt-cantor-set
1. The number $\tfrac14 = 0.020202\dots_3$ lies in $C$. The number $\tfrac{3}{10} = 0.02200220\dots_3$ lies in $C$, as the steps $0.9, 2.7, 2.1, 0.3$ of the multiplication by $3$ show. The number $\tfrac59$ lies in the removed interval $(\tfrac13, \tfrac23)$, so it does not lie in $C$. The number $\tfrac79 = 0.20222\dots_3$ lies in $C$, and it is the right end of the interval $[\tfrac23, \tfrac79]$ of $C_2$.
2. If $x = \sum_k a_k 3^{-k}$ with $a_k \in \{0, 2\}$, then $1 - x = \sum_k (2 - a_k) 3^{-k}$, since $\sum_k 2 \cdot 3^{-k} = 1$. The digits $2 - a_k$ again lie in $\{0, 2\}$. So $x \in C$ implies $1 - x \in C$ by @prop:cpt-cantor-digits, and the converse follows by applying this to $1 - x$.
3. The stage $C_{10}$ has $2^{10} = 1024$ intervals of length $3^{-10}$, with the total length $(2/3)^{10} = 1024/59049 \approx 0.0173$.
:::

## Exercises

::: solution exr:cpt-which-compact
1. The set $[0, 1] \cup [2, 3]$ is closed and bounded, so it is compact by @thm:cpt-heine-borel. The set $\mathbb{Q} \cap [0, 1]$ is not closed, and $[0, \infty)$ is not bounded. The set $\{ (-1)^n + 1/n \}$ has the points $1 + 1/n$ for even $n$ and $-1 + 1/n$ for odd $n$, which tend to $1$ and $-1$. These limits are not in the set, so it is not closed and not compact.
2. The unit circle, the arc and the closed triangle are closed and bounded, so they are compact. The open disc is not closed. The set $xy \ge 1$ is closed and not bounded, since it contains the points $(n, 1/n)$. These two sets are not compact.
3. A compact set that contains a set $S$ is closed, so it contains the closure of $S$. When $S$ is bounded, its closure is closed and bounded, and so it is the smallest compact set that contains $S$. This gives $[0, 1]$ for $\mathbb{Q} \cap [0, 1]$, and the set with the two points $\pm 1$ added for $\{ (-1)^n + 1/n \}$. No compact set contains $[0, \infty)$.
:::

::: solution exr:cpt-finite-subcover
1. Each $x \in [0, \tfrac12)$ lies in $(-1, \tfrac12)$, and each $x \in [\tfrac12, 1]$ lies in $(\tfrac13, 2)$. So the two sets $(-1, \tfrac12)$ and $(\tfrac13, 2)$ already cover $[0, 1]$.
2. Each $x \in [0, 1)$ has $x < 1 - 1/n$ for large $n$. The sets grow with $n$, so finitely many of them have the union $(-1, 1 - 1/N)$, which misses the point $1 - 1/N$ of $[0, 1)$.
3. The interval with centre $x_j$ contains $[x_j, x_{j+1})$, since $x_{j+1} = x_j + r(x_j)$. So the intervals for $j < J$ cover $[0, x_J)$, and the interval for $J$ contains $x_J$. Since $r(x) \ge 0.06$, each step is at least $0.06$ and $x_j \ge 0.06j$. The recursion $x_{j+1} = 1.08 x_j + 0.06$ gives $x_j = 0.75 (1.08^j - 1)$. So $x_{10} + r(x_{10}) = x_{11} \approx 0.9987 < 1$ and $x_{11} + r(x_{11}) \approx 1.1386 > 1$. The least $J$ is $11$, and the twelve intervals with $j = 0, \dots, 11$ are the coloured intervals of @fig:cpt-opening.
:::

::: solution exr:cpt-ternary-quarter
1. Multiplication by $3$ gives $\tfrac14 \to \tfrac34$ with the digit $0$, and $\tfrac34 \to \tfrac94$ with the digit $2$ and the rest $\tfrac14$. So $\tfrac14 = 0.020202\dots_3$ and $\tfrac34 = 0.202020\dots_3$. Both have only the digits $0$ and $2$, so both lie in $C$ by @prop:cpt-cantor-digits.
2. The intervals of $C_n$ have length $3^{-n}$ and their ends are multiples of $3^{-n}$, by induction on $n$. An end $k/3^n$ has a finite ternary form. The number $\tfrac14$ has a ternary form that does not end in zeros or in twos, so it is not of the form $k/3^n$, and it is not an end.
:::

::: solution exr:cpt-union
1. Let $K_1, \dots, K_n$ be compact and let $\mathcal{U}$ be an open cover of their union. It covers each $K_j$, so finitely many members cover $K_j$. Together these finitely many members cover the union.
2. Let $K$ be the intersection and $K_0$ one member of the family. Each member is closed by @prop:cpt-closed-bounded, so $K$ is a closed set of $X$ inside $K_0$, and it is compact by @prop:cpt-closed-subset.
3. The sets $[n, n + 1]$ with $n \in \mathbb{N}$ are compact, and their union $[0, \infty)$ is not bounded. The sets $\{1/n\}$ are compact, and their union is not closed.
4. The set $K \cap F$ is closed in $X$ and lies in $K$, so it is compact by @prop:cpt-closed-subset.
:::

::: solution exr:cpt-separable
1. Let $X$ be totally bounded. For each $n$ choose a finite $(1/n)$-net $S_n$ of $X$ with points of $X$, by @prop:cpt-net-inside. The union $S$ of the sets $S_n$ is countable. Each ball $B(x, r)$ contains a point of $S_n$ for $1/n < r$, so $S$ is dense.
2. The rationals form a countable dense set of $\mathbb{R}$. The integers are at pairwise distances at least $1$, so a ball of radius $\tfrac12$ contains at most one of them, and no finite family of such balls covers $\mathbb{R}$.
3. For each set $E \subseteq \mathbb{N}$ let $\chi_E$ be the sequence with the term $1$ at the places in $E$ and $0$ elsewhere. It lies in the unit ball of $\ell^\infty$. For $E \ne F$ some place lies in one set and not in the other, so $d_\infty(\chi_E, \chi_F) = 1$. There are uncountably many sets $E$. A ball of radius $\tfrac12$ contains at most one $\chi_E$, so no finite family of such balls covers the unit ball.
:::

::: solution exr:cpt-cantor-uncountable
1. The map $\varphi$ is a bijection from $\{0, 1\}^{\mathbb{N}}$ onto $C$, by @prop:cpt-cantor-digits. The set $\{0, 1\}^{\mathbb{N}}$ is uncountable by @thm:cantor-diagonal, so $C$ is uncountable.
2. The stage $C_n$ has $2^{n+1}$ ends, and a countable union of finite sets is countable. A countable subset of the uncountable set $C$ leaves uncountably many points of $C$ outside it. An example is $\tfrac14$, by @exr:cpt-ternary-quarter.
:::

::: solution exr:cpt-l1-ball
1. The unit vectors lie in $B$ and $d_1(e^{(m)}, e^{(n)}) = 2$ for $m \ne n$. No subsequence is a Cauchy sequence, so $B$ is not sequentially compact, and by @thm:cpt-sequential-equivalence it is not compact.
2. For $x \in \ell^1$ the terms tend to $0$, so $\max_k |x_k|$ exists. If it is less than $\tfrac12$, then the ball $B(x, \tfrac12 - \max_k |x_k|)$ lies in $U_0$, since $|y_k - x_k| \le d_1(y, x)$. So $U_0$ is open. The set $U_n$ is open by the same bound for the one term $n$. A point $x$ of $B$ outside $U_0$ has $|x_k| \ge \tfrac12 > \tfrac13$ for some $k$, so it lies in $U_k$. A finite subfamily lies among $U_0, U_1, \dots, U_n$ for some $n$, and $e^{(n+1)}$ lies in none of these sets.
3. Let $K$ be the set. It is closed, since a limit in $\ell^1$ is also a limit term by term, and limits keep the inequalities $|x_n| \le 2^{-n}$. The space $\ell^1$ is complete (@exr:cmpl-l1-complete), so by @cor:cpt-closed-totally-bounded it suffices to show that $K$ is totally bounded. Given $\varepsilon > 0$, choose $N$ with $2^{-N} < \varepsilon/2$. For $x \in K$, the tail $\sum_{n > N} |x_n|$ is at most $\sum_{n > N} 2^{-n} = 2^{-N}$. The truncations of the points of $K$ to the first $N$ terms form a bounded set of $\mathbb{R}^N$ with $d_1$. A finite $(\varepsilon/2)$-net of it is a finite $\varepsilon$-net of $K$, as in the proof of @prop:cpt-hilbert-cube.
:::

::: solution exr:cpt-discrete
1. A finite space is compact by @ex:cpt-first-examples. In the discrete metric each one-point set $\{x\} = B(x, \tfrac12)$ is open. These sets cover $X$, and a subcover must keep each of them. So a finite subcover exists only when $X$ is finite.
2. For each $x \in K$ choose $r_x > 0$ with $B(x, r_x) \cap K = \{x\}$. These balls cover $K$, and a finite subcover contains only finitely many points of $K$. Since they cover $K$, the set $K$ is finite.
3. If each point of an infinite compact metric space were isolated, part 2 would make the space finite.
:::

::: solution exr:cpt-compact-lean
The first statement is a lemma of Mathlib. The second takes the two parts of a compact set, and the third uses that $\mathbb{R}$ is a proper space, in which closed bounded sets are compact:

```lean
example : IsCompact (Set.Icc (0 : ℝ) 1) :=
  isCompact_Icc

example {X : Type*} [MetricSpace X] {K : Set X} (hK : IsCompact K) :
    IsClosed K ∧ Bornology.IsBounded K :=
  ⟨hK.isClosed, hK.isBounded⟩

example {K : Set ℝ} (hc : IsClosed K) (hb : Bornology.IsBounded K) :
    IsCompact K :=
  Metric.isCompact_of_isClosed_isBounded hc hb
```
:::

::: solution exr:cpt-lebesgue-fails
1. Let $\delta > 0$ and let $x \in (0, 1]$ with $x < \delta$. The ball $B(x, \delta)$ in $(0, 1]$ contains $(0, x]$. For each $n$ it contains the point $\min(x, 1/n)$ outside $(1/n, 2)$, so it lies in no member of the cover.
2. A bounded interval contains finitely many points of $A$, so $A$ has no limit points and is closed. Around $n$ and $n + 1/n$ take the intervals of radius $1/(3n)$. Each contains one point of $A$, so in the space $A$ these sets are the one-point sets. Given $\delta > 0$, choose $n > 1/\delta$. The ball $B(n, \delta)$ in $A$ contains $n$ and $n + 1/n$, so it lies in no member of the cover.
3. Let $\mathcal{U}$ be an open cover of $X$ with a Lebesgue number $\delta$. A finite $\delta$-net $\{ s_1, \dots, s_m \}$ of $X$ exists, and each ball $B(s_j, \delta)$ lies in some member $U_j$. The sets $U_1, \dots, U_m$ cover $X$. This is the step (2) implies (1) of @thm:cpt-sequential-equivalence.
:::

::: solution exr:cpt-tb-cauchy-subsequence
1. Let $A$ be totally bounded and $(x_n)$ a sequence in $A$. The proof of (3) implies (2) in @thm:cpt-sequential-equivalence uses only the finite covers by balls of radius $1/k$, and it gives a subsequence that is a Cauchy sequence. Conversely, let $A$ not be totally bounded. By @prop:cpt-net-inside, some $\varepsilon > 0$ has no finite $\varepsilon$-net of points of $A$. The greedy choice of @sec:cpt-totally-bounded gives a sequence with pairwise distances at least $\varepsilon$, and it has no Cauchy subsequence.
2. Let $X$ be totally bounded and $\widehat{X}$ its completion. A finite $\varepsilon$-net of $X$ is a finite $2\varepsilon$-net of $\widehat{X}$, since $X$ is dense in $\widehat{X}$, as in @chk:cpt-totally-bounded. So $\widehat{X}$ is complete and totally bounded, and it is compact by @thm:cpt-sequential-equivalence. Conversely, let $\widehat{X}$ be compact and let $\varepsilon > 0$. A finite $(\varepsilon/2)$-net of $\widehat{X}$ gives a finite cover of $X$ by balls of radius $\varepsilon/2$. Choose one point of $X$ in each ball that meets $X$. These points form a finite $\varepsilon$-net of $X$.
3. The set $\mathbb{Q} \cap [0, 1]$ lies in the totally bounded set $[0, 1]$, so it is totally bounded by the last step of part 2. Its completion is its closure $[0, 1]$ in the complete space $\mathbb{R}$.
:::

::: solution exr:cpt-hilbert-diagonal
1. Convergence for $d_2$ gives convergence of each term, since $|x^{(k)}_n - x_n| \le d_2(x^{(k)}, x)$. Conversely, let each term converge and let $\varepsilon > 0$. Choose $N$ with $\sum_{n > N} 1/n^2 < \varepsilon^2/2$. For $n > N$ both $x^{(k)}_n$ and $x_n$ lie in $[0, 1/n]$, so the tail of $d_2(x^{(k)}, x)^2$ is less than $\varepsilon^2/2$. The first $N$ terms give less than $\varepsilon^2/2$ for large $k$. So $d_2(x^{(k)}, x) < \varepsilon$ for large $k$.
2. By @thm:cpt-countable-product, the product of the compact intervals $[0, 1/n]$ is compact for the metric @eq:cpt-product-metric. So each sequence of $H$ has a subsequence that converges term by term to a point of $H$. By part 1 it converges for $d_2$. So $H$ is sequentially compact for $d_2$, and compact by @thm:cpt-sequential-equivalence.
3. The unit vectors $e^{(k)}$ lie in the closed unit ball, and each term $e^{(k)}_n$ tends to $0$ as $k \to \infty$. But $d_2(e^{(k)}, 0) = 1$, so they do not converge to $0$ for $d_2$, and no other limit is possible.
:::

::: solution exr:cpt-l2-tails
1. The space $\ell^2$ is complete, so by @cor:cpt-closed-totally-bounded it suffices to show that $K$ is totally bounded. Let $\varepsilon > 0$ and choose $N$ for $\varepsilon/2$ in the tail condition. The truncations $P(x) = (x_1, \dots, x_N, 0, \dots)$ of the points of $K$ form a bounded set of $\mathbb{R}^N$. It has a finite $(\varepsilon/2)$-net, and this is an $\varepsilon$-net of $K$, as in the proof of @prop:cpt-hilbert-cube.
2. Let $K$ be compact and $\varepsilon > 0$. It is totally bounded, so it has a finite $(\varepsilon/2)$-net $s^{(1)}, \dots, s^{(m)}$. Choose $N$ with $\sum_{n > N} (s^{(j)}_n)^2 < \varepsilon^2/4$ for each $j$. For $x \in K$, take $j$ with $d_2(x, s^{(j)}) < \varepsilon/2$. The tails satisfy the triangle inequality of $\ell^2$, so $(\sum_{n > N} x_n^2)^{1/2} < \varepsilon/2 + \varepsilon/2 = \varepsilon$.
3. The set is closed, as in the proof of @prop:cpt-hilbert-cube. If $\sum c_n^2$ converges, the set is bounded and its tails are at most $\sum_{n > N} c_n^2$, so it is compact by part 1. If $\sum c_n^2$ diverges, the truncations $(c_1, \dots, c_N, 0, \dots)$ lie in the set and have unbounded lengths. So the set is not bounded and not compact.
:::

::: solution exr:cpt-box-dimension
1. An interval of length $s$ lies in an interval of length $t > s$, so $N(t) \le N(s)$. For $3^{-n-1} \le s \le 3^{-n}$, @eq:cpt-cantor-boxes gives
$$ 2^{n-1} \le N(3^{-n}) \le N(s) \le N(3^{-n-1}) \le 2^{n+1} . $$
Also $n \log 3 \le \log(1/s) \le (n + 1) \log 3$. So
$$ \frac{(n - 1) \log 2}{(n + 1) \log 3} \le \frac{\log N(s)}{\log(1/s)} \le \frac{(n + 1) \log 2}{n \log 3} , $$
and both bounds tend to $\log 2 / \log 3$ as $n \to \infty$.
2. Each $D_n$ is a finite union of closed intervals, so $D$ is closed, and it lies in $[0, 1]$, so it is compact. The map $\sigma \mapsto \sum_k 3 \sigma_k 4^{-k}$ is an injection from $\{0, 1\}^{\mathbb{N}}$ into $D$, so $D$ is uncountable. The stage $D_n$ has $2^n$ intervals of length $4^{-n}$, and the gaps between them have length at least $2 \cdot 4^{-n}$. The argument of @eq:cpt-cantor-boxes gives $2^{n-1} \le N(4^{-n}) \le 2^n$. As in part 1, the ratio tends to $\log 2 / \log 4 = \tfrac12$.
:::

::: solution exr:cpt-cantor-sum
1. Write $z = \sum_k d_k 3^{-k}$ with $d_k \in \{0, 1, 2\}$. Choose $a_k, b_k \in \{0, 2\}$ with $d_k = (a_k + b_k)/2$: the pairs are $(0, 0)$ for $0$, $(0, 2)$ for $1$, and $(2, 2)$ for $2$. Put $x = \sum_k a_k 3^{-k}$ and $y = \sum_k b_k 3^{-k}$. Then $x, y \in C$ by @prop:cpt-cantor-digits, and $(x + y)/2 = z$.
2. By part 1, each number $2z$ with $z \in [0, 1]$ is a sum $x + y$, so $[0, 2] \subseteq C + C$. Since $C \subseteq [0, 1]$, also $C + C \subseteq [0, 2]$.
3. For $x, y \in C$ we have $x - y = x + (1 - y) - 1$, and $1 - y \in C$ by @chk:cpt-cantor-set. So $C - C = (C + C) - 1 = [-1, 1]$.
:::

::: solution exr:cpt-borel-countable
1. Each $J_k$ is open, so $K_n$ is the intersection of the closed set $[a, b]$ with a closed complement. It is nonempty, since $J_1, \dots, J_n$ do not cover $[a, b]$. The sets shrink as $n$ grows, since more intervals are removed.
2. The set $K_n$ is nonempty and bounded below by $a$, so it has an infimum $m_n$. The infimum is a limit of points of $K_n$, and $K_n$ is closed, so $m_n \in K_n$. Since $K_{n+1} \subseteq K_n$, we get $m_{n+1} \ge m_n$. The sequence is bounded by $b$, so it converges to some $m$ by the completeness of $\mathbb{R}$. For $k \ge n$ we have $m_k \in K_k \subseteq K_n$, and $K_n$ is closed, so $m \in K_n$.
3. The point $m$ lies in $[a, b]$, so it lies in some $J_k$. But $m \in K_k$, which contains no point of $J_k$. This contradiction proves the theorem.
4. Let $\mathcal{U}$ be an open cover of $[a, b]$. Let $\mathcal{J}$ be the family of the open intervals with rational ends that lie in some member of $\mathcal{U}$. Each $x \in [a, b]$ lies in a member $U$ and in a ball $B(x, r) \subseteq U$, and so in an interval of $\mathcal{J}$. The family $\mathcal{J}$ is countable, so by Borel's theorem finitely many of its intervals cover $[a, b]$. Each of them lies in a member of $\mathcal{U}$, and these finitely many members cover $[a, b]$.
:::

::: solution exr:cpt-cantor-image
1. The set $L$ is compact, so it is totally bounded. By @prop:cpt-net-inside it has a finite $(\varepsilon/2)$-net $s_1, \dots, s_r$ of points of $L$. The sets $L_i = \{ y \in L : d(y, s_i) \le \varepsilon/2 \}$ are closed, nonempty and of diameter at most $\varepsilon$, and they cover $L$. Choose $m$ with $2^m \ge r$ and repeat $L_r$ to get $2^m$ sets.
2. Proceed in stages. Suppose that the sets $K_w$ are built for the words of length at most $n_j$. For each word $w$ of length $n_j$, part 1 with $\varepsilon = 2^{-j}$ splits $K_w$ into $2^{m}$ pieces, with one $m$ for all these words. Index the pieces of $K_w$ by the words $wu$ with $u$ of length $m$. For a shorter word $u$, let $K_{wu}$ be the union of the pieces whose index starts with $wu$. These sets are closed and nonempty, and $K_{wu} = K_{wu0} \cup K_{wu1}$. Put $n_{j+1} = n_j + m$. The sets for words of length at least $n_{j+1}$ have diameter at most $2^{-j}$.
3. The sets $K_{\sigma_1 \dots \sigma_n}$ are nested, nonempty and closed, and their diameters tend to $0$. The compact space $K$ is complete, so by @thm:cmpl-cantor-intersection they have exactly one common point $g(\sigma)$. Let $y \in K$. Since $K_w = K_{w0} \cup K_{w1}$, the letters of $\sigma$ can be chosen one at a time with $y \in K_{\sigma_1 \dots \sigma_n}$ for each $n$, and then $g(\sigma) = y$. If $\sigma$ and $\tau$ agree in the first $n$ letters, then $g(\sigma)$ and $g(\tau)$ lie in the same set $K_w$ with $|w| = n$, and $d(g(\sigma), g(\tau)) \le \sup_{|w| = n} \operatorname{diam} K_w$.
4. The map $f$ is onto, since $g$ is onto and $\varphi$ is a bijection onto $C$. Let $x_k \to x$ in $C$. By the remark after @eq:cpt-cantor-map, for each $n$ the digits of $x_k$ and $x$ agree in the first $n$ places from some $k$ on. By part 3, $d(f(x_k), f(x)) \le \sup_{|w| = n} \operatorname{diam} K_w$ for these $k$, and this bound tends to $0$ as $n$ grows. So $f(x_k) \to f(x)$.
:::

::: solution exr:cpt-box-count
1. Write each left end as $a / 3^m$ with an integer $a$, and compute the box of side $3^{-n}$ as the integer quotient of $a$ by $3^{m-n}$. Integer division avoids the rounding errors of floating point at the ends of the boxes. The quotient has the first $n$ ternary digits of $a / 3^m$, which are $0$ or $2$. So the counts are $1, 2, 4, \dots, 1024$ for $n = 0, \dots, 10$.
2. The counts for $n = 4, \dots, 20$ are $10$, $16$, $28$, $42$, $70$, $102$, $154$, $240$, $362$, $570$, $887$, $1334$, $2145$, $3258$, $4952$, $7686$, $11281$. The least-squares slope is $0.6295$, and $\log 2 / \log 3 \approx 0.6309$.
3. A box of side $2^{-2k}$ fixes the first $k$ digits in base 4. A box of side $2^{-2k-1}$ also fixes the first binary digit of the next one, which tells $0$ from $3$. So the counts are $2^{\lceil n/2 \rceil}$, that is $4, 8, 8, 16, 16, \dots, 1024, 1024$. The slope over $n = 4, \dots, 20$ is $0.5$, since the extra halves at the odd $n$ lie symmetric about the middle of the range.
:::
