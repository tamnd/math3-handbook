---
title: Projection onto a closed convex set
---

A diet that misses a demand can be repaired by the nearest diet that meets it. In A1 the nearest point of a subspace was the orthogonal projection (@thm:best-approximation). This section shows that a nearest point exists in every nonempty closed convex set, that it is unique, and that it is characterized by an angle. The norm is the Euclidean norm.

::: theorem thm:cvxs-projection (Projection onto a closed convex set)
Let $C \subseteq \mathbb{R}^n$ be nonempty, closed and convex, and let $y \in \mathbb{R}^n$.

1. There is exactly one point $x \in C$ with $\lVert y - x \rVert \le \lVert y - z \rVert$ for all $z \in C$.
2. A point $x \in C$ is this nearest point if and only if
$$ \langle y - x , z - x \rangle \le 0 \qquad \text{for all } z \in C . $$ {#eq:cvxs-obtuse}
:::

::: proof
Existence. Choose $z_0 \in C$ and put $R = \lVert y - z_0 \rVert$. The set $C_R = C \cap \{ z : \lVert y - z \rVert \le R \}$ is closed and bounded, so it is compact by @thm:heine-borel, and it contains $z_0$. The continuous function $z \mapsto \lVert y - z \rVert$ has a smallest value on $C_R$ at some $x$, by @thm:extreme-value-rn. Points of $C$ outside $C_R$ are at a distance more than $R \ge \lVert y - x \rVert$, so $x$ is nearest in all of $C$.

Uniqueness. Let $x_1, x_2 \in C$ both have the smallest distance $d$. Their midpoint $m$ lies in $C$, and the parallelogram law $\lVert a + b \rVert^2 + \lVert a - b \rVert^2 = 2 \lVert a \rVert^2 + 2 \lVert b \rVert^2$ with $a = y - x_1$ and $b = y - x_2$ gives
$$ \lVert y - m \rVert^2 = \tfrac12 \lVert y - x_1 \rVert^2 + \tfrac12 \lVert y - x_2 \rVert^2 - \tfrac14 \lVert x_1 - x_2 \rVert^2 = d^2 - \tfrac14 \lVert x_1 - x_2 \rVert^2 . $$
Since $\lVert y - m \rVert \ge d$, this forces $x_1 = x_2$.

The criterion. Let $x$ be the nearest point, $z \in C$ and $0 < t \le 1$. The point $x + t (z - x)$ lies in $C$, so
$$ \lVert y - x \rVert^2 \le \lVert y - x - t (z - x) \rVert^2 = \lVert y - x \rVert^2 - 2t \langle y - x, z - x \rangle + t^2 \lVert z - x \rVert^2 . $$
Subtract $\lVert y - x \rVert^2$, divide by $2t$ and let $t \to 0$: this gives @eq:cvxs-obtuse. Conversely, if $x \in C$ satisfies @eq:cvxs-obtuse, then for every $z \in C$
$$ \lVert y - z \rVert^2 = \lVert y - x \rVert^2 - 2 \langle y - x, z - x \rangle + \lVert z - x \rVert^2 \ge \lVert y - x \rVert^2 . $$
:::

::: lean thm:cvxs-projection
:::

In a [[complete-metric-space|complete]] space with an inner product, such as $L^2$ of N6, Chapter 8, closed bounded sets need not be compact. There the nearest point is the limit of a minimizing sequence, which the parallelogram law shows to be a Cauchy sequence.

::: definition def:cvxs-projection (Projection onto a closed convex set)
Let $C \subseteq \mathbb{R}^n$ be nonempty, closed and convex. The map $P_C \colon \mathbb{R}^n \to C$ that sends $y$ to its nearest point in $C$ is the **projection onto a convex set**, here onto $C$. It is also called the metric projection.
:::

::: lean def:cvxs-projection
:::

The condition @eq:cvxs-obtuse says that the angle at $P_C(y)$ between the directions to $y$ and to any point of $C$ is at least a right angle. @fig:cvxs-projection shows this obtuse angle. If $y \in C$, then $P_C(y) = y$.

::: figure fig:cvxs-projection {fig=c4-cvxs-projection width=0.7}
The projection of $y = (3.6, 3.7)$ onto the convex polygon $C$ with the corners $(0, 0)$, $(3, 0)$, $(4, 2)$, $(2, 3)$ and $(0, 2)$ is $P_C(y) = (3, 2.5)$, the midpoint of the edge on the line $x + 2y = 8$. The vector $y - P_C(y) = (0.6, 1.2)$ is normal to that edge. For each $z \in C$ the angle at $P_C(y)$ between $y$ and $z$ is at least a right angle. For $z = (0, 0)$ the inner product $\langle y - P_C(y), z - P_C(y) \rangle$ is $-4.8$.
:::

::: proposition prop:cvxs-nonexpansive (The projection is nonexpansive)
Let $C$ be nonempty, closed and convex. For all $y, y' \in \mathbb{R}^n$,
$$ \lVert P_C(y) - P_C(y') \rVert \le \lVert y - y' \rVert . $$
:::

::: proof
Let $x = P_C(y)$ and $x' = P_C(y')$. By @eq:cvxs-obtuse with $z = x'$ and with $z = x$,
$$ \langle y - x, x' - x \rangle \le 0 , \qquad \langle y' - x', x - x' \rangle \le 0 . $$
Add the two: $\langle (y - y') - (x - x'), x' - x \rangle \le 0$, that is, $\lVert x - x' \rVert^2 \le \langle y - y', x - x' \rangle$. By the Cauchy-Schwarz inequality the right side is at most $\lVert y - y' \rVert \, \lVert x - x' \rVert$. Divide by $\lVert x - x' \rVert$ when it is not 0.
:::

::: lean prop:cvxs-nonexpansive
:::

So $P_C$ is a [[lipschitz-map|Lipschitz map]] with the constant 1, and in particular it is continuous. The gradient methods of Chapter 6 project after each step, and this property keeps their errors from growing.

## Projections in closed form

For the sets of the catalogue in @sec:cvxs-sets the projection has a formula. In each case @eq:cvxs-obtuse proves it.

1. A box $\{ x : l \le x \le u \}$ with $l \le u$. The projection clips each coordinate: $P(y)_i = \min(\max(y_i, l_i), u_i)$. For $z$ in the box, each term $(y_i - x_i)(z_i - x_i)$ of @eq:cvxs-obtuse is $\le 0$. Example: $(2, -1, 0.5)$ projects onto $(1, 0, 0.5)$ in the cube $[0, 1]^3$.
2. A ball $\{ x : \lVert x - c \rVert \le r \}$. If $y$ is outside, then $P(y) = c + r d / \lVert d \rVert$ with $d = y - c$, the point where the segment from $c$ to $y$ meets the sphere. Here $y - x = (\lVert d \rVert - r) d / \lVert d \rVert$, and for $z$ in the ball
$$ \Big\langle \frac{d}{\lVert d \rVert}, z - x \Big\rangle = \Big\langle \frac{d}{\lVert d \rVert}, z - c \Big\rangle - r \le \lVert z - c \rVert - r \le 0 . $$
3. A half-space $\{ x : \langle a, x \rangle \le \beta \}$ with $a \ne 0$. If $\langle a, y \rangle > \beta$, then $P(y) = y - \frac{\langle a, y \rangle - \beta}{\lVert a \rVert^2} \, a$, the foot of the perpendicular from $y$ to the hyperplane. The distance is $(\langle a, y \rangle - \beta)/\lVert a \rVert$, as in @prop:rn-distance-hyperplane. Here $y - x$ is a positive multiple of $a$, and $\langle a, z - x \rangle = \langle a, z \rangle - \beta \le 0$.
4. An affine set $\{ x : Ax = b \}$, where the $m \times n$ matrix $A$ has linearly independent rows. Then $P(y) = y - A^{\mathsf T} (A A^{\mathsf T})^{-1} (Ay - b)$. Here $y - x = A^{\mathsf T} w$ and $A(z - x) = 0$, so $\langle y - x, z - x \rangle = 0$.
5. A subspace $V$. With $z$ and $2x - z$ both in $V$, @eq:cvxs-obtuse becomes $\langle y - x, z - x \rangle = 0$ for all $z \in V$, that is, $y - x \perp V$. This is the [[orthogonal-projection|orthogonal projection]] of A1 (@def:orthogonal-projection).

The first two cases are a few lines of code. The functions `ProjectBox` and `ProjectBall` of the package `convex` do them, and the test `TestNonexpansive` checks @prop:cvxs-nonexpansive on 500 random pairs of points for the ball, a box and the simplex below.

::: algorithm alg:cvxs-project-box-ball (The projections onto a box and onto a ball) {lean="none: the routine works with floating point numbers, and Mathlib has no specification for its output"}
1. box: for $i = 1, \dots, n$: $x_i \leftarrow \min(\max(y_i, l_i), u_i)$
2. ball: $d \leftarrow y - c$
3. if $\lVert d \rVert \le r$: return $y$, else return $c + r d / \lVert d \rVert$
:::

```go file=examples/C4/convex/convex.go region=project-box-ball
x := make([]float64, len(y))
for i, v := range y {
    x[i] = math.Min(math.Max(v, lo[i]), hi[i]) // clip each coordinate to [lo_i, hi_i]
}
```

## The projection onto the simplex

The standard simplex $\Delta_n$ of @eq:cvxs-simplex has no formula of this kind, but its projection is almost as cheap. It shifts all coordinates down by one number $\tau$ and cuts the negative ones off.

::: proposition prop:cvxs-simplex-projection (The projection onto the simplex) {lean="none: the formula for the projection on the simplex needs a long sorting argument that Mathlib does not have"}
Let $y \in \mathbb{R}^n$. There is exactly one number $\tau$ with $\sum_{i=1}^n \max(y_i - \tau, 0) = 1$, and
$$ P_{\Delta_n}(y)_i = \max(y_i - \tau, 0) \qquad (i = 1, \dots, n) . $$ {#eq:cvxs-simplex-projection}
Let $u_1 \ge u_2 \ge \dots \ge u_n$ be the coordinates of $y$ in decreasing order and $S_k = u_1 + \dots + u_k$. The numbers $k$ with $u_k > (S_k - 1)/k$ are $1, 2, \dots, k^*$ for some $k^* \ge 1$, and $\tau = (S_{k^*} - 1)/k^*$.
:::

::: proof
The function $g(\tau) = \sum_i \max(y_i - \tau, 0)$ is continuous and nonincreasing. It is 0 for $\tau \ge \max_i y_i$, it tends to $\infty$ as $\tau \to -\infty$, and it decreases strictly where it is positive. So $g(\tau) = 1$ has exactly one solution. Let $x$ be the point @eq:cvxs-simplex-projection. Then $x \ge 0$ and $\sum_i x_i = g(\tau) = 1$, so $x \in \Delta_n$. If $x_i > 0$, then $y_i - x_i = \tau$. If $x_i = 0$, then $y_i \le \tau$ and $y_i - x_i = y_i \le \tau$. For $z \in \Delta_n$ this gives
$$ \langle y - x, z \rangle = \sum_i (y_i - x_i) z_i \le \tau \sum_i z_i = \tau \qquad \text{and} \qquad \langle y - x, x \rangle = \sum_{x_i > 0} \tau x_i = \tau , $$
so $\langle y - x, z - x \rangle \le 0$, and $x = P_{\Delta_n}(y)$ by @thm:cvxs-projection.

For the rule, put $h(k) = k u_k - S_k + 1$, so that $u_k > (S_k - 1)/k$ exactly when $h(k) > 0$. Then $h(1) = 1$ and
$$ h(k + 1) - h(k) = (k + 1) u_{k+1} - u_{k+1} - k u_k = k (u_{k+1} - u_k) \le 0 , $$
so $h$ is nonincreasing, and the $k$ with $h(k) > 0$ are $1, \dots, k^*$. Let $\tau = (S_{k^*} - 1)/k^*$. Then $h(k^*) > 0$ gives $u_{k^*} > \tau$. If $k^* < n$, then $h(k^* + 1) \le 0$ gives $k^* u_{k^*+1} \le S_{k^*} - 1$, that is, $u_{k^*+1} \le \tau$. So exactly the $k^*$ largest coordinates exceed $\tau$, and $g(\tau) = S_{k^*} - k^* \tau = 1$.
:::

For $y = (1, 1, 1)$, $k^* = 3$, $\tau = \frac23$ and $P(y) = (\frac13, \frac13, \frac13)$. For $y = (0.5, 1.5, -1)$, $k^* = 1$, $\tau = \frac12$ and $P(y) = (0, 1, 0)$. The rule appeared in a paper of M. Held, P. Wolfe and H. Crowder on subgradient methods [@held1974].

::: algorithm alg:cvxs-project-simplex (The projection onto the standard simplex by sorting) {lean="none: the routine works with floating point numbers and sorts them, and Mathlib has no specification for its output"}
1. sort the coordinates of $y$ into $u_1 \ge \dots \ge u_n$; $S \leftarrow 0$
2. for $k = 1, \dots, n$:
3. | $S \leftarrow S + u_k$, $t \leftarrow (S - 1)/k$
4. | if $u_k > t$: $\tau \leftarrow t$
5. return $x$ with $x_i = \max(y_i - \tau, 0)$
:::

The sort costs $O(n \log n)$ operations and the rest $O(n)$. Since the $k$ with $u_k > t$ come first, the last $t$ kept is $\tau$. The function `ProjectSimplex` runs the algorithm, and the test `TestProjectSimplex` checks the two examples above. The test `TestProjectSimplexCriterion` checks @eq:cvxs-obtuse at the corners $e_1, \dots, e_n$ for 200 random points; this is enough, since every $z \in \Delta_n$ is a convex combination of the corners and @eq:cvxs-obtuse is affine in $z$.

```go file=examples/C4/convex/convex.go region=project-simplex
n := len(y)
u := append([]float64(nil), y...)
sort.Sort(sort.Reverse(sort.Float64Slice(u))) // u₁ ≥ u₂ ≥ ... ≥ uₙ
sum, tau := 0.0, 0.0
for k := 1; k <= n; k++ {
    sum += u[k-1]
    t := (sum - 1) / float64(k) // the threshold if the k largest coordinates stay positive
    if u[k-1]-t > 0 {
        tau = t // the largest such k gives τ
    }
}
x := make([]float64, n)
for i, v := range y {
    x[i] = math.Max(v-tau, 0)
}
```

::: check chk:cvxs-projection
1. Project $(2, 3)$ onto the box $[0, 1] \times [0, 2]$ and onto the disc of radius 2 around $(0, 0)$.
2. Project $(1, 2, 3)$ onto the half-space $x_1 + x_2 + x_3 \le 3$.
3. Project $(2, 0, -1)$ and $(0.4, 0.3, 0.2)$ onto $\Delta_3$.
:::
