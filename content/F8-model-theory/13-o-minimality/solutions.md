---
title: Solutions
---

## Check yourself

::: answer chk:omin-opening
1. We have $x^4 - 5x^2 + 4 = (x^2 - 1)(x^2 - 4)$. This is $\leq 0$ if and only if $1 \leq x^2 \leq 4$. The set is $[-2, -1] \cup [1, 2]$, the union of the points $-2, -1, 1, 2$ and the intervals $(-2, -1)$ and $(1, 2)$.
2. All pieces except the region between the two arcs. These are $12$ pieces.
3. No. The sign of $\sin(1/x)$ changes at each of the points $1/(k\pi)$ with $k = 1, 2, 3, \dots$. So the set and its complement alternate infinitely often near $0$. A finite union of points and intervals changes only at finitely many places.
:::

::: answer chk:omin-definition
1. For $c \in M$ the set $\{c\}$ is defined by $x = c$. It is not a union of intervals, since an interval is infinite.
2. The set $\{x : f(x) = 0\}$ is definable, so it is a finite union of points and intervals. A zero that is not inside an interval of zeros is one of the finitely many points.
3. No. The element $\sqrt{2}$ is positive in this field. Suppose that it has a square root $a + b \sqrt{2}$ with rational $a$, $b$. Then $a^2 + 2b^2 = 0$, so $a = b = 0$, a contradiction. So the field is not real closed (@thm:rcfm-equivalents), and by @thm:omin-groups-fields it is not o-minimal.
:::

::: answer chk:omin-choice
1. The projection to the first coordinate is $(-1, 1)$. It has no least element, so the recipe takes the midpoint $0$. The fiber over $0$ is $(-1, 1)$, and again the midpoint is $0$. The point is $(0, 0)$.
2. If $D$ has a least element $a$, it can happen that no interval $(a, q)$ lies in $D$. An example is $D = \{0\} \cup (1, 2)$ with $a = 0$. Then there is no $q > a$ with $(a, q) \subseteq D$, and $b$ is not defined.
3. No. The set $X$ is given by $xy = 1$ and $x \geq 0$, since $xy = 1$ excludes $x = 0$. Both conditions define closed sets, so $X$ is closed. The curve comes near the line $x = 0$, but its second coordinate goes to $\infty$ there.
:::

::: answer chk:omin-monotonicity
1. The cuts are $-1$, $0$ and $1$. The function decreases on $(-\infty, -1)$, increases on $(-1, 0)$, decreases on $(0, 1)$ and increases on $(1, \infty)$.
2. At the beginning: for $y \neq x$ injectivity excludes $f(y) = f(x)$, so there are only four cases. In Case 3 it is used again, for $f(d) \neq f(x)$ and for $f(\beta(x)) \neq f(x)$.
3. By @cor:omin-limits the limit $s$ exists in $M_\infty$. If $s > 1$, then $f(x) > 1$ for all $x$ near $0$, which is false. If $s < 0$, then $f(x) < 0$ near $0$, which is false too. So $0 \leq s \leq 1$, and $s \in M$.
:::

::: answer chk:omin-cells
1. It is the band $(0, 1 - x)$ over the interval $(0, 1)$, that is the set of all $(x, y)$ with $0 < x < 1$ and $0 < y < 1 - x$.
2. There are $5$ cells. The point $a$ must be a cell of $M^1$, and over it $(a, b)$ must be a cell. So the columns over $(-\infty, a)$, $\{a\}$ and $(a, \infty)$ have $1$, $3$ and $1$ cells.
3. It gives a bound for $\lvert Y_x \rvert$, so there are only finitely many sets $E_k$. Without a bound infinitely many sets $E_k$ could be nonempty, and we would get infinitely many cells.
:::

::: answer chk:omin-consequences
1. Two: the open disc and the set $x^2 + y^2 > 1$.
2. We have $y^4 - 2y^2 = (y^2 - 1)^2 - 1$. So $Z_c$ is empty for $c < -1$, and it has $2$ points for $c = -1$, $4$ for $-1 < c < 0$, $3$ for $c = 0$ and $2$ for $c > 0$. The largest number is $4$, and the numbers $0, 2, 3, 4$ occur.
3. The proof writes a sentence with the variables $z_1, \dots, z_{2K}$. One sentence has a fixed number of variables, so one $K$ must be sufficient for all $a$ at the same time.
:::

::: answer chk:omin-dimension
1. The set $X$ consists of the point $(0, 0)$ and four open half-lines. So $\dim X = 1$ and $E(X) = 1 - 4 = -3$.
2. Both sets have dimension $1$ and Euler characteristic $0$, so neither number excludes it. A definable bijection exists (@exr:omin-circle-bijection).
3. The set $X$ is the disjoint union of $X \setminus \{a\}$ and $\{a\}$, and $E(\{a\}) = 1$. So part 2 of @thm:omin-euler gives $E(X) = E(X \setminus \{a\}) + 1$. The plane has $E = 1$, so without two points it has $-1$.
:::

::: answer chk:omin-exponential
1. In $\mathbb{R}_{\mathrm{an}}$ it is definable. The function that is $\sin(100u)$ for $u \in [-1, 1]$ and $0$ elsewhere is a restricted analytic function, and we put $x = 100u$. In the ordered field $\mathbb{R}$ it is not. Suppose that it is. As in the proof of @prop:rcfm-growth its graph lies in the union of the zero sets of finitely many nonzero polynomials. So one polynomial $P \neq 0$ satisfies $P(x, \sin x) = 0$ for infinitely many $x \in [0, 100]$. This function of $x$ is analytic on $\mathbb{R}$, so it is $0$ everywhere. If $y$ divides $P$, we divide by it: the equation still holds where $\sin x \neq 0$, and by continuity everywhere. So let $y$ not divide $P$. At $x = k\pi$ we get $P(k\pi, 0) = 0$ for all integers $k$. Hence the polynomial $P(x, 0)$ is $0$, and $y$ divides $P$, a contradiction.
2. The points are $(n, 2^n)$ with $n \in \mathbb{Z}$. The height is $\max(\lvert n \rvert, 2^{\lvert n \rvert}) = 2^{\lvert n \rvert}$. It is at most $T$ if and only if $\lvert n \rvert \leq \log_2 T$. So there are $2 \lfloor \log_2 T \rfloor + 1$ of them, less than each power $T^{\varepsilon}$ for large $T$.
3. It is $2$. Two points are shattered: the four subsets are cut out by intervals that contain none, one or both of them. By @prop:omin-vc-dimension with $k = 1$ no set of three points is shattered.
:::

::: answer chk:omin-computing
1. Here $P = xy - 1$, $\ell = x$ and $\rho = 1$, and the factor $c_1$ is $1$. So $s = x$, and the only cut is $0$. It comes from the leading coefficient $\ell$: the root $1/x$ goes to infinity there. The columns have $3$, $1$ and $3$ cells, together $7$.
2. For $p_1 = x(y - 1)$ we have $c_1 = x$ and $P = y - 1$, with $\ell = \rho = 1$. Without $c_1$ there would be no cut. But $p_1$ is $0$ on the whole line $x = 0$, and it has different signs on the band $y > 1$ for $x < 0$ and for $x > 0$.
3. It runs the algorithm for $p_1, \dots, p_m$. Each cell has one sign for each $p_i$, so it lies in each of the two sets or misses it. The sets are disjoint if and only if no cell satisfies both conditions.
:::

## Exercises

::: solution exr:omin-square
Over the points $0$ and $1$ of the first axis the fiber of the square is $[0, 1]$, and outside $[0, 1]$ it is empty. So $0$ and $1$ must be cuts. In each column over $\{0\}$, $(0, 1)$ and $\{1\}$ take the graphs of the constants $0$ and $1$. The columns have $1, 5, 5, 5, 1$ cells, together $17$. Fewer are not possible, since the set $[0, 1]$ in a fiber needs its two ends as points of the decomposition.

In the square lie three cells of each of the three middle columns, so $9$ cells: $4$ points, $4$ sides without ends and the open square. So $E([0, 1]^2) = 4 - 4 + 1 = 1$.
:::

::: solution exr:omin-which
The structure $(\mathbb{Q}, <)$ is o-minimal by @ex:omin-examples. The structure $(\mathbb{Z}, <)$ is not, because its order is not dense, and the definition asks for a dense order. The structure $(\mathbb{R}, <, \mathbb{Q})$ is not: the definable set $\mathbb{Q}$ is infinite and contains no interval, against @lem:omin-germs.
:::

::: solution exr:omin-segment
The set $S$ consists of the point $(0, 0)$ and the graph of $x \mapsto x$ on $(0, 1)$. So $\dim S = 1$ and $E(S) = 1 - 1 = 0$. The set $S \cup \{(1, 1)\}$ has one more point, so its Euler characteristic is $1$. By part 4 of @thm:omin-euler there is no definable bijection.
:::

::: solution exr:omin-two-cuts
Let $f(x) = 0$ for $x \leq 0$, $f(x) = x$ for $0 < x < 1$ and $f(x) = 1$ for $x \geq 1$. The function is continuous. Its graph is defined by these three cases with the parameters $0$ and $1$ and the order. With the cuts $0$ and $1$ it is constant, strictly increasing and constant. Both cuts are needed, because no interval around $0$ or around $1$ has $f$ constant or strictly monotone on it.
:::

::: solution exr:omin-subgroup
1. Let $H$ be a definable subgroup with an element $h \neq 0$. It contains all $nh$ with $n \in \mathbb{Z}$, so it is infinite, and by @lem:omin-germs it contains an interval $(u, v)$. We may take $u, v \in \mathbb{R}$. Let $\varepsilon = v - u$. If $\lvert z \rvert < \varepsilon$, then $z$ is the difference of two elements of $(u, v)$, so $z \in H$. For $r \in \mathbb{R}$ there is an integer $n \geq 1$ with $\lvert r / n \rvert < \varepsilon$. So $r / n \in H$, and $r = n \cdot (r / n) \in H$.
2. Let $H = \{x \in \mathbb{R} : f(x) = f(1) x\}$. It is definable, because $f$ and the multiplication are definable. It is a subgroup, since both sides are additive in $x$. It contains $1$. By 1 it is $\mathbb{R}$.
:::

::: solution exr:omin-circle-bijection
For $0 \leq t < \frac{1}{2}$ let $x = 1 - 4t$ and $h(t) = (x, \sqrt{1 - x^2})$. For $\frac{1}{2} \leq t < 1$ let $x = 4t - 3$ and $h(t) = (x, -\sqrt{1 - x^2})$. In the first case $x$ runs once through $(-1, 1]$, and we get the upper half of the circle with $(1, 0)$ and without $(-1, 0)$. In the second case $x$ runs once through $[-1, 1)$, and we get the lower half with $(-1, 0)$ and without $(1, 0)$. So $h$ is a bijection onto the circle. It is definable in the ordered field.

It is continuous. At $t = \frac{1}{2}$ both formulas have the limit $(-1, 0)$. The inverse is not continuous at $(1, 0)$: for $t \to 1$ the point $h(t)$ converges to $(1, 0) = h(0)$, but $t$ does not converge to $0$. No other bijection is continuous with a continuous inverse either. Without the point $\frac{1}{2}$ the set $[0, 1)$ is not connected, and the circle without one point is connected.
:::

::: solution exr:omin-inverse
1. The graph of $f^{-1}$ is $\{(y, x) : (x, y) \in \Gamma(f)\}$, so it is definable. Let $f(x) < f(x')$. Then $x < x'$, since $x \geq x'$ would give $f(x) \geq f(x')$. So $f^{-1}$ is strictly increasing.
2. Let $Y = f((a, b))$. If $Y$ is an interval, then $f$ is a bijection between two intervals that keeps the order in both directions. It maps the intervals inside $(a, b)$ onto the intervals inside $Y$. So $f$ is continuous.

Now let $f$ be continuous. By @prop:omin-supremum and @lem:omin-connected the set $Y$ is definably connected. If $u < d < v$ with $u, v \in Y$ and $d \notin Y$, then $\{y \in Y : y < d\}$ and $\{y \in Y : y > d\}$ would divide $Y$ into two nonempty open definable sets. So $Y$ contains all points between two of its points. It has no largest element, because for $x \in (a, b)$ there is $x' \in (x, b)$ and $f(x') > f(x)$. In the same way it has no least element. Let $u$ be the infimum of $Y$, or $-\infty$, and let $v$ be the supremum of $Y$, or $\infty$. Then $Y = (u, v)$.
:::

::: solution exr:omin-isolated
Let $A_0$ be the set of the isolated points of $A$. It is definable: $a \in A_0$ means that $a \in A$ and that there are $u < a < v$ such that no $y \in A$ with $y \neq a$ satisfies $u < y < v$. Suppose that $A_0$ is infinite. By @lem:omin-germs it contains an interval $J$. Let $a \in J$, and let $K$ be an interval with $K \cap A = \{a\}$. Then $K \cap J$ is an interval around $a$. It is infinite, because the order is dense, and it is contained in $K \cap A$. This is a contradiction.
:::

::: solution exr:omin-closure
A point $x \in M^n$ lies in the closure of $X$ if and only if each box around $x$ meets $X$. We can use boxes with ends in $M$, since each box around $x$ contains such a box around $x$. So the closure is defined by this condition: for all $a_1, b_1, \dots, a_n, b_n$ with $a_i < x_i < b_i$ for each $i$ there is $y \in X$ with $a_i < y_i < b_i$ for each $i$. This is a formula.

The closure of a cell is in general not a cell. The closure of the cell $(0, 1)$ in $\mathbb{R}$ is $[0, 1]$, and the cells in $\mathbb{R}$ are the points and the intervals.
:::

::: solution exr:omin-boundary
1. The boundary $F$ is definable, by a formula like the one of @exr:omin-closure. Suppose that $\dim F = 2$. By @thm:omin-dimension the set $F$ contains a box $B$. It is the union of $B \cap X$ and $B \setminus X$, so by @lem:omin-boxes one of them contains a box $B_1$. Let $x \in B_1$. The box $B_1$ around $x$ misses $M^2 \setminus X$ or misses $X$. So $x \notin F$, a contradiction.
2. The set $\mathbb{R}^2 \setminus \{(0, 0)\}$ is open. Its boundary is $\{(0, 0)\}$, and this set has dimension $0$.
:::

::: solution exr:omin-two-lines
A line that is not vertical has the equation $y = ax + b$, and a vertical line has the equation $x = c$.

*Two lines that are not vertical and cross.* Then $P = (y - ax - b)(y - a'x - b')$ up to a constant factor, and $\rho$ is $0$ only at the first coordinate of the common point. The columns have $5$, $3$ and $5$ cells, together $13$.

*Two parallel lines that are not vertical.* Here $\rho$ is a constant $\neq 0$. There is no cut, and the only column has $5$ cells.

*One vertical line.* The vertical line gives the factor $c_1 = x - c$ of $s$ and no factor of $P$. The cut is $c$, and the columns have $3$, $3$ and $3$ cells, together $9$.

*Two vertical lines.* Then $P = 1$, and there are two cuts. Each of the $5$ columns has one cell, together $5$.
:::

::: solution exr:omin-rational-plane
Divide the plane by the lines $x = 0$, $y = 0$ and $y = x$. For $x < 0$ we get the five pieces $y < x$, $y = x$, $x < y < 0$, $y = 0$ and $y > 0$. For $x = 0$ we get $y < 0$, $y = 0$ and $y > 0$. For $x > 0$ we get $y < 0$, $y = 0$, $0 < y < x$, $y = x$ and $y > x$. These are $5 + 3 + 5 = 13$ pieces. Each is definable with the parameter $0$, so each of their $2^{13} = 8192$ unions is definable too. Different choices of pieces give different unions, because the pieces are disjoint and not empty.

Let $(x, y)$ and $(x', y')$ lie in the same piece. Then the numbers $0, x, y$ have the same order as $0, x', y'$, with the same equalities. So the map $0 \mapsto 0$, $x \mapsto x'$, $y \mapsto y'$ keeps the order. Extend it to an increasing bijection $\mathbb{Q} \to \mathbb{Q}$: linear with rational coefficients between two neighboring points, and a translation to the left of the least point and to the right of the largest one. This is an automorphism of $(\mathbb{Q}, <)$ that fixes $0$ and maps $(x, y)$ to $(x', y')$. By @thm:dfn-automorphism a set that is definable with the parameter $0$ contains both points or neither. So it is a union of pieces.
:::

::: solution exr:omin-sine-integers
The number $\pi$ is the least positive zero of the sine. So $\{\pi\}$ is defined by "$x > 0$, $\sin x = 0$, and $\sin y \neq 0$ for all $y$ with $0 < y < x$". The zeros of the sine are the numbers $n \pi$ with $n \in \mathbb{Z}$. Hence $\mathbb{Z} = \{x : \sin(\pi x) = 0\}$ is definable. A real number $x$ is rational if and only if there are $m, n \in \mathbb{Z}$ with $n \neq 0$ and $nx = m$. So $\mathbb{Q}$ is definable.
:::

::: solution exr:omin-same-numbers
*Intervals.* All intervals of $M$ are in definable bijection with $(0, 1)$. For $a, b \in M$ the map $x \mapsto \frac{x - a}{b - a}$ maps $(a, b)$ onto $(0, 1)$. The map $x \mapsto \frac{x - a}{1 + x - a}$ maps $(a, \infty)$ onto $(0, 1)$, with the inverse map $u \mapsto a + \frac{u}{1 - u}$. The map $x \mapsto -x$ reduces $(-\infty, b)$ to this case. The map $x \mapsto \frac{x}{1 + \lvert x \rvert}$ maps $M$ onto $(-1, 1)$.

*Normal form.* Decompose $X$ into cells. Since $\dim X = 1$, there are $p$ points and $q \geq 1$ cells of dimension $1$, and $E(X) = p - q$. By @lem:omin-open-cell a cell $C$ of dimension $1$ is mapped by $p_C$ bijectively onto an interval. So $X$ is a disjoint union of $p$ points and $q$ definable sets that are in definable bijection with $(0, 1)$. Let $p'$ and $q'$ be such numbers for $Y$.

*The same numbers.* The interval $(0, 1)$ is the disjoint union of $(0, \frac{1}{2})$, $\{\frac{1}{2}\}$ and $(\frac{1}{2}, 1)$. So we can replace one set of dimension $1$ in $X$ by two such sets and a point. This raises $p$ and $q$ by $1$. We do this in $X$ or in $Y$ until $q = q'$. Since $p - q = E(X) = E(Y) = p' - q'$, now also $p = p'$.

*The bijection.* Map the $p$ points of $X$ to the $p$ points of $Y$ in any order, and each of the $q$ other parts of $X$ onto a part of $Y$ by way of $(0, 1)$. The graph of the whole map is a finite union of definable sets. So the map is a definable bijection.
:::

::: solution exr:omin-real-power
1. The logarithm is definable in $\mathbb{R}_{\mathrm{exp}}$ as the inverse function of $\exp$. So $g(x) = \exp(\sqrt{2} \, \log x)$ is definable. Each set that is definable in the structure with $+$, $\cdot$, $<$ and $g$ is definable in $\mathbb{R}_{\mathrm{exp}}$. By @thm:omin-wilkie the structure is o-minimal.
2. Suppose that $g$ is definable in the ordered field. By the proof of @prop:rcfm-growth each point of its graph is a zero of one of finitely many nonzero polynomials. Their product $P = \sum_{i, j} a_{ij} x^i y^j$ is not $0$, and $P(x, g(x)) = 0$ for all $x > 0$. So $\sum_{i, j} a_{ij} x^{i + j \sqrt{2}} = 0$ for all $x > 0$. The exponents $i + j \sqrt{2}$ for different pairs $(i, j)$ are different, because $\sqrt{2}$ is irrational. Let $e = i_0 + j_0 \sqrt{2}$ be the largest one with $a_{i_0 j_0} \neq 0$. Divide by $x^e$ and let $x \to \infty$. All other terms go to $0$, and we get $a_{i_0 j_0} = 0$, a contradiction.
3. The structure is an o-minimal expansion of the ordered field $\mathbb{R}$. So by the theorem each of its definable functions is bounded by a power for large $x$, or $\exp$ is definable in it. The function $g$ does not decide this, since $g(x) \leq x^2$ for $x \geq 1$. In both cases such a function can be definable. One would need a statement about all functions that are definable from $g$.
:::

::: solution exr:omin-circle-group
1. For $x, y \in G$ the element $x \oplus y$ is the only element of $G$ that differs from $x + y$ by an integer. So $(x \oplus y) \oplus z$ and $x \oplus (y \oplus z)$ both differ from $x + y + z$ by an integer, and they are equal. The unit is $0$. The inverse of $x \neq 0$ is $1 - x$. The two cases of the definition are formulas in $+$, $<$ and the parameter $1$.
2. For small $t > 0$ we have $(\frac{1}{2} - t) \oplus \frac{1}{2} = 1 - t$. This does not converge to $\frac{1}{2} \oplus \frac{1}{2} = 0$ for $t \to 0$.
3. Suppose that $*$ is a continuous group operation on $G$. For $c \in G$ the map $x \mapsto c * x$ is continuous, and its inverse $x \mapsto c^{-1} * x$ is continuous too. Choose $c = \frac{1}{2} * 0^{-1}$, where $0^{-1}$ is the inverse of the element $0$ for $*$. Then the map takes $0$ to $\frac{1}{2}$. So it is a homeomorphism from $G \setminus \{0\} = (0, 1)$ onto $G \setminus \{\frac{1}{2}\}$. The first set is connected, and the second one is not, a contradiction.
4. Let $h(t) = (\cos 2\pi t, \sin 2\pi t)$. This is a bijection from $[0, 1)$ to the circle. Since $h$ has the period $1$, the point $h(x \oplus y)$ is the point for the angle $2\pi x + 2\pi y$. By the addition formulas the operation on the circle takes $(u, v)$ and $(u', v')$ to $(uu' - vv', uv' + vu')$. This is continuous.
:::

::: solution exr:omin-patterns
*Part 1.* By @cor:omin-uniform there is $k$ such that each $Z_x$ is a union of at most $k$ points and intervals. A point or an interval contains with $p_i < p_j$ also all $p_l$ between them. So it meets $F$ in a block or in the empty set.

*Part 2.* Let $F' \subseteq F$. Its maximal blocks are the fewest blocks with the union $F'$, because a block inside $F'$ lies in a maximal one. There are $n + 1$ gaps: before $p_1$, between neighbors, and after $p_n$. Each maximal block begins at one gap and ends at another. Two maximal blocks have an element of $F \setminus F'$ between them, so $j$ blocks use $2j$ different gaps. In the other direction, let $2j$ gaps be given. Take the elements between the first and the second gap, between the third and the fourth, and so on. This gives a set with $j$ maximal blocks. So there are $\binom{n+1}{2j}$ sets.

*Part 3.* Each pattern has at most $k$ maximal blocks. So the number of patterns is at most
$$ \sum_{j=0}^{k} \binom{n+1}{2j} \leq \sum_{j=0}^{k} \frac{(n+1)^{2j}}{(2j)!} \leq (n+1)^{2k} \sum_{j=0}^{k} \frac{1}{(2j)!} \leq 2 (n+1)^{2k} . $$
The last step uses $(2j)! \geq 2^j$, so the sum is at most $1 + \frac{1}{2} + \frac{1}{4} + \dots = 2$.

*Part 4.* Let $\varepsilon_1, \dots, \varepsilon_n \in \{0, 1\}$ and $a = \pi (1 + \sum_i \varepsilon_i 10^i)$. For $x = 10^{-j}$ we have
$$ \frac{ax}{\pi} = \sum_{i > j} \varepsilon_i 10^{i - j} + \varepsilon_j + r , \qquad r = 10^{-j} + \sum_{i < j} \varepsilon_i 10^{i - j} . $$
The first sum is an even integer. The number $r$ satisfies $0 < r \leq 10^{-1} + \dots + 10^{-j} < 1$. So $\sin(ax) = \sin(\pi (\varepsilon_j + r))$ is positive for $\varepsilon_j = 0$ and negative for $\varepsilon_j = 1$. Hence $S_a$ contains $10^{-j}$ if and only if $\varepsilon_j = 0$. All $2^n$ choices of the $\varepsilon_i$ give different patterns.

*Part 5.* For each $k$ we have $2^n > 2 (n+1)^{2k}$ for large $n$. So by 3 and 4 no structure on $\mathbb{R}$ in which the family of the sets $S_a$ is definable is o-minimal. An example is the field $\mathbb{R}$ with the sine.
:::

::: solution exr:omin-two-circles
The function `circle(a)` of the test file gives the polynomial $(x - a)^2 + y^2 - 1$. The test `TestTwoCircles` has these numbers for the columns:

```go file=examples/F8/cad/omin_cad_test.go region=circles
for d, want := range map[int64][]int{
    1: {1, 3, 5, 7, 9, 5, 9, 7, 5, 3, 1},
    2: {1, 3, 5, 3, 5, 3, 1},
    3: {1, 3, 5, 3, 1, 1, 1, 3, 5, 3, 1},
} {
    got := Counts(Decompose([]Poly2{circle(0), circle(d)}))
    if !slices.Equal(got, want) {
        t.Errorf("d = %d: %v, want %v", d, got, want)
    }
}
```

The test passes. The sums are $55$ cells for $d = 1$, $21$ for $d = 2$ and $27$ for $d = 3$.

By hand: for $P = (y^2 + x^2 - 1)(y^2 + (x - d)^2 - 1)$ the roots in $y$ have the squares $1 - x^2$ and $1 - (x - d)^2$. Two roots meet if one of these is $0$, at $\pm 1$ and $d \pm 1$, or if the two are equal, at $\frac{d}{2}$. These are the cuts.

*Let $0 < d < 2$.* The cuts are $-1 < d - 1 < \frac{d}{2} < 1 < d + 1$. At $\frac{d}{2}$ the circles cross in two points. The columns have $1, 3, 5, 7, 9, 5, 9, 7, 5, 3, 1$ cells, together $55$, as for $d = 1$.

*Let $d = 2$.* The numbers $d - 1$, $\frac{d}{2}$ and $1$ are equal, and the circles touch in $(1, 0)$. The columns have $1, 3, 5, 3, 5, 3, 1$ cells, together $21$.

*Let $d > 2$.* The cuts are $-1 < 1 < \frac{d}{2} < d - 1 < d + 1$. At $\frac{d}{2}$ the roots that meet are not real, so no real root changes there. The columns have $1, 3, 5, 3, 1, 1, 1, 3, 5, 3, 1$ cells, together $27$. Without the cut $\frac{d}{2}$ there is a decomposition with $25$ cells.
:::
