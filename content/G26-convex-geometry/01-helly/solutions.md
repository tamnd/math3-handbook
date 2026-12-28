---
title: Solutions
---

## Check yourself

::: answer chk:cvxh-opening

1. The largest left end is $4$, and the smallest right end is $4.5$. The common part of all five intervals is $[4, 4.5]$.
2. A point lies in both intervals exactly when $\max(a, c) < x < \min(b, d)$. So the common part is the open interval $(\max(a, c), \min(b, d))$, which is not empty since the intervals meet. The proof fails at its first step: the largest left end $\max(a, c)$ is not in the open intervals.
3. Take $x \ge 0$, $y \ge 0$ and $x + y \le -1$. The points $(0, 0)$, $(0, -1)$ and $(-1, 0)$ show that each two meet. If $x \ge 0$ and $y \ge 0$, then $x + y \ge 0 > -1$, so the three have no common point.
:::

::: answer chk:cvxh-hulls

1. $(2, 1) = \frac12 (4, 0) + \frac14 (0, 4) + \frac14 (0, 0)$, and $\frac12 + \frac14 + \frac14 = 1$.
2. No. The numbers $1, -2, 1$ give $(0, 0) - 2(1, 1) + (2, 2) = 0$ and $1 - 2 + 1 = 0$. The hull is the segment from $(0, 0)$ to $(2, 2)$, of dimension $1$.
3. The set $\Delta$ lies in the plane $x_1 + x_2 + x_3 = 1$, so $\operatorname{int}\Delta = \varnothing$. The affine hull is this plane, and $\operatorname{relint}\Delta$ is the set of the points $\lambda_1 e_1 + \lambda_2 e_2 + \lambda_3 e_3$ with all $\lambda_i > 0$ and $\lambda_1 + \lambda_2 + \lambda_3 = 1$.
:::

::: answer chk:cvxh-caratheodory

1. The relation is $(0, 0) - (2, 0) - (0, 2) + (2, 2) = 0$. Subtract $t$ times it from the weights $\frac14, \frac14, \frac14, \frac14$. The weights $\frac14 - t$ at $(0, 0)$ and $(2, 2)$ become $0$ first, at $t = \frac14$. So $(1, 1) = \frac12 (2, 0) + \frac12 (0, 2)$.
2. The three segments lie on the lines $x = 0$, $y = 0$ and $x + y = 1$. The point has $x = y = \frac13 \ne 0$ and $x + y = \frac23 \ne 1$.
3. The hull is the strip $0 \le y \le 1$: a point $(x, y)$ of it is $(1 - y)(x, 0) + y(x, 1)$, and the strip is convex. It is closed.
:::

::: answer chk:cvxh-radon-helly

1. The relation $3 \cdot 0 - 5 \cdot 2 + 2 \cdot 5 = 0$ has $3 - 5 + 2 = 0$. The partition is $\{0, 5\}$ and $\{2\}$, and the Radon point is $(3 \cdot 0 + 2 \cdot 5)/5 = 2$.
2. In the plane the theorem asks that each three sets meet. With three sets this is the whole family, and the three sides have no common point. So the hypothesis fails.
3. The half-lines are closed and convex, and each finitely many of them meet, but none of them is compact.
:::

::: answer chk:cvxh-uses

1. The depth is $1$. Each closed half-plane that contains $(2, 2)$ contains this corner, and the half-plane $x + y \ge 4$ contains no other corner.
2. With $D = 2$ and $n = 2$ the radius is $2\sqrt{2/6} = 2/\sqrt{3} \approx 1.1547$.
3. A vertical line meets at most one of the segments. A line $y = mx + h$ that meets the first two has $0 \le h \le 1$ and $0 \le m + h \le 1$. At $x = 2$ its height is $2(m + h) - h \le 2 < 5$.
:::

::: answer chk:cvxh-separation

1. The nearest points are $(1, 0.5)$ and $(1, 1)$. For the second one, $\langle (2, 3) - (1, 1), y - (1, 1) \rangle = (y_1 - 1) + 2(y_2 - 1) \le 0$ on the square, so @prop:cvxh-nearest applies.
2. On the disc $x + y$ has the largest value $\sqrt{2}$, and at $(2, 2)$ it is $4$. So the line separates strictly exactly when $\sqrt{2} < c < 4$.
3. No. The relative interiors $(0, 2) \times \{0\}$ and $(1, 3) \times \{0\}$ meet, so the converse in @thm:cvxh-separation excludes a proper separation.
:::

::: answer chk:cvxh-extreme

1. Let the half-plane be $\{\langle u, x \rangle \ge c\}$ with $u \ne 0$, and take $v \ne 0$ with $\langle u, v \rangle = 0$. For each point $x$ of it, $x \pm v$ also lie in it, and $x$ is their midpoint.
2. The values at the corners are $0$, $2 - 3 = -1$ and $1 + 3 = 4$. By @cor:cvxh-linear-max the largest value is $4$, at $(1, -1)$.
3. The origin is $\frac12 (0, 0, 1) + \frac12 (0, 0, -1)$.
:::

::: answer chk:cvxh-tverberg

1. Take $\{1, 5\}$, $\{2, 4\}$ and $\{3\}$. All three hulls contain $3$.
2. The pairs $\{-2, 3\}$ and $\{1, -1\}$ have $0$ in their hull, and the pairs $\{-2, -1\}$ and $\{1, 3\}$ do not.
3. The number $s$ is the total weight of each part. Since $s > 0$, each part has a point, and we may divide by $s$ to get a convex combination for each part.
:::

## Exercises

::: solution exr:cvxh-five-hulls

1. The segment from $(0, 0)$ to $(2, 1)$, since a segment is convex.
2. The closed unit disc. It is convex by the triangle inequality. A point $x$ with $0 < \lVert x \rVert \le 1$ is $\frac{1 + \lVert x \rVert}{2} \frac{x}{\lVert x \rVert} + \frac{1 - \lVert x \rVert}{2} \frac{-x}{\lVert x \rVert}$, and $0$ is the midpoint of $(1, 0)$ and $(-1, 0)$.
3. The segment from $(0, 0)$ to $(2, 0)$.
4. The set $\{y \ge x^2\}$. It is convex, since $x^2$ is a convex function. If $y > x^2$, put $d = \sqrt{y - x^2}$. Then $(x, y)$ is the midpoint of $(x - d, (x - d)^2)$ and $(x + d, (x + d)^2)$.
5. The whole plane, since $(a, b) = \frac12 (2a, 0) + \frac12 (0, 2b)$.
:::

::: solution exr:cvxh-relint
A segment $[p, q]$ with $p \ne q$ has the affine hull the line $pq$. Its relative interior is the open segment, and its interior in $\mathbb{R}^2$ is empty. A closed disc in a plane of $\mathbb{R}^3$ has this plane as affine hull. Its relative interior is the open disc in the plane, and its interior in $\mathbb{R}^3$ is empty. A point $\{p\}$ is its own affine hull and its own relative interior. Its interior is empty for $n \ge 1$, and it is $\{p\} = \mathbb{R}^0$ for $n = 0$.
:::

::: solution exr:cvxh-radon-four
The relation $2(0, 0) + (4, 0) + (0, 4) - 4(1, 1) = 0$ has $2 + 1 + 1 - 4 = 0$. The positive coefficients give the part $\{(0, 0), (4, 0), (0, 4)\}$, and the negative one gives $\{(1, 1)\}$. Divide by $4$: $(1, 1) = \frac12 (0, 0) + \frac14 (4, 0) + \frac14 (0, 4)$. The Radon point is $(1, 1)$, inside the triangle. The program prints `[3] [0 1 2] (1, 1)`, with the indices counted from $0$, which is the same partition.
:::

::: solution exr:cvxh-closed-plus-compact
The set is convex, since $(1 - t)(a + b) + t(a' + b') = ((1 - t)a + ta') + ((1 - t)b + tb')$. Let $a_k + b_k \to z$ with $a_k \in A$ and $b_k \in B$. By @def:compact-rn a subsequence of $(b_k)$ tends to some $b \in B$. Along it $a_k \to z - b$, and $z - b \in A$ since $A$ is closed. So $z = (z - b) + b \in A + B$.

For the example, $xy \ge 1$ and $x > 0$ give $y > 0$. Conversely a point $(s, y)$ with $y > 0$ is $(1/y, y) + (s - 1/y, 0)$. So the sum is the open half-plane $y > 0$. It is not closed, since $(0, 1/k) \to (0, 0)$.
:::

::: solution exr:cvxh-intervals
For each pair $i \ne j$ choose a point $x_{ij} = x_{ji}$ in $I_i \cap I_j$. Let $J_i$ be the closed interval from the least to the largest of the points $x_{ij}$ with $j \ne i$. Since $I_i$ is convex, $J_i \subseteq I_i$. The intervals $J_i$ and $J_j$ both contain $x_{ij}$, so each two of them meet. By @prop:cvxh-intervals they have a common point, and this point lies in all $I_i$.

The intervals $(0, 1/k]$ for $k = 1, 2, \dots$ are nested, so each finitely many of them meet. A common point $x$ would have $0 < x \le 1/k$ for all $k$, which is not possible.
:::

::: solution exr:cvxh-ten-points
The program prints `(71/15, 71/15) 4`: the point $q = (\frac{71}{15}, \frac{71}{15})$ has depth $4$. By hand we find four disjoint sets of the points whose hulls contain $q$.

1. $q = \frac{71}{120} x_{10}$ lies on the segment from $x_1 = (0, 0)$ to $x_{10} = (8, 8)$.
2. $q = \frac{7}{15} x_2 + \frac{8}{15} x_5$, since $7 \cdot 9 + 8 \cdot 1 = 71$ and $7 \cdot 1 + 8 \cdot 8 = 71$.
3. The midpoint of $x_3$ and $x_4$ is $(8, 8)$, and $x_6 = (3, 3)$. The segment between them lies in the triangle $x_3 x_4 x_6$ and contains $q$, since $3 \le \frac{71}{15} \le 8$.
4. The midpoint of $x_7$ and $x_9$ is $(4.5, 4.5)$, and the midpoint of $x_7$ and $x_8$ is $(5.5, 5.5)$. The segment between them lies in the triangle $x_7 x_8 x_9$ and contains $q$, since $4.5 \le \frac{71}{15} \le 5.5$.

Let $H$ be a closed half-plane with $q \in H$. If $H$ had no point of one of the four sets, the open half-plane outside $H$ would contain the hull of this set and so $q$. So $H$ contains at least $4$ of the points, and $q$ has depth at least $4$, as the program says. This is the bound $\lceil 10/3 \rceil = 4$ of @thm:cvxh-centerpoint, and the four sets form a Tverberg partition with $r = 4$, as in @thm:cvxh-tverberg with $N = 3 \cdot 3 + 1 = 10$.
:::

::: solution exr:cvxh-translates
If $K = \varnothing$, each $v$ works. Otherwise let $D_i = \{v : v + K \subseteq C_i\}$. It is convex. Indeed, if $v, w \in D_i$, $k \in K$ and $0 \le t \le 1$, then $(1 - t)v + tw + k = (1 - t)(v + k) + t(w + k) \in C_i$. The hypothesis says that each $n + 1$ of the sets $D_i$ meet. By @thm:cvxh-helly there is a vector $v$ in all of them, and $v + K$ lies in all $C_i$.
:::

::: solution exr:cvxh-no-interior
Let $C \subseteq \mathbb{R}^2$ be convex with $\operatorname{int} C = \varnothing$. Suppose $C$ has three points that are not on one line. Their triangle $T$ lies in $C$, and $\operatorname{aff} T = \mathbb{R}^2$. By @prop:cvxh-relative-interior the set $\operatorname{relint} T = \operatorname{int} T$ is not empty, and $\operatorname{int} T \subseteq \operatorname{int} C$. This is a contradiction. So if $C$ has two points $p \ne q$, all its points lie on the line $pq$, and if it has fewer, it lies in each line through its point.
:::

::: solution exr:cvxh-prescribed
Write $x = \lambda_0 a + \sum_{i = 1}^{m} \lambda_i a_i$ with $a_i \in A$, all $\lambda_i \ge 0$, $\sum_{i = 0}^{m} \lambda_i = 1$, where $\lambda_0 = 0$ is allowed. Choose such a form with $m$ least, and suppose $m \ge n + 1$. Then all $\lambda_i > 0$ for $i \ge 1$. The $m + 1 \ge n + 2$ points $a, a_1, \dots, a_m$ have an affine relation $(\mu_0, \dots, \mu_m) \ne 0$ by @lem:cvxh-affine-relation. Change its sign if needed so that $\mu_0 \le 0$. Since $\sum_i \mu_i = 0$ and not all $\mu_i$ are $0$, some $\mu_i$ with $i \ge 1$ is positive. Let $t$ be the least ratio $\lambda_i/\mu_i$ over the $i \ge 1$ with $\mu_i > 0$. The weights $\lambda_i - t\mu_i$ give $x$ again. They are at least $0$, the weight $\lambda_0 - t\mu_0 \ge \lambda_0$ stays at $a$, and one weight with $i \ge 1$ is $0$. This contradicts the choice of $m$. So $m \le n$.
:::

::: solution exr:cvxh-lean-radon
Multiply out: $(c - b)a - (c - a)b + (b - a)c = ca - ab - cb + ab + bc - ac = 0$, and $(c - b) - (c - a) + (b - a) = 0$. If $a < c$, the coefficients $c - b \ge 0$ at $a$ and $b - a \ge 0$ at $c$ are the positive side, and $-(c - a) < 0$ at $b$ is the negative side. So the partition is $\{a, c\}$ and $\{b\}$, with the Radon point
$$b = \frac{c - b}{c - a}\, a + \frac{b - a}{c - a}\, c.$$
In Lean the hull of two points is a segment, and on the line a segment is a closed interval.

```lean
theorem radon_line (a b c : ℝ) (h1 : a ≤ b) (h2 : b ≤ c) :
    b ∈ convexHull ℝ ({a, c} : Set ℝ) := by
  rw [convexHull_pair, segment_eq_Icc (h1.trans h2)]
  exact ⟨h1, h2⟩

theorem radon_line_relation (a b c : ℝ) :
    (c - b) * a - (c - a) * b + (b - a) * c = 0 ∧ (c - b) - (c - a) + (b - a) = 0 := by
  constructor <;> ring
```
:::

::: solution exr:cvxh-unique-coordinates
Let $\sum_i \lambda_i v_i = \sum_i \mu_i v_i$ with $\sum_i \lambda_i = \sum_i \mu_i = 1$. Then $\sum_i (\lambda_i - \mu_i)v_i = 0$ and $\sum_i (\lambda_i - \mu_i) = 0$. This is an affine relation of the points $v_i$, so all $\lambda_i - \mu_i$ are $0$.
:::

::: solution exr:cvxh-exposed
Let $H = \{\langle u, x \rangle = c\}$ with $\langle u, y \rangle \ge c$ on $C$ and $C \cap H = \{x\}$. If $x = (1 - t)y + tz$ with $y, z \in C$ and $0 < t < 1$, then as in @sec:cvxh-extreme both $y$ and $z$ lie in $C \cap H$, so $y = z = x$. So $x$ is extreme.

Let $K = \operatorname{conv} P$ with $P$ finite, and let $x \in \operatorname{ext} K$. Then $x \in P$, by @sec:cvxh-extreme. If $P = \{x\}$, each hyperplane through $x$ exposes it. Otherwise let $Q = P \setminus \{x\}$. If $x \in \operatorname{conv} Q$, then $x$ is an extreme point of $\operatorname{conv} Q$, so $x \in Q$, which is false. So $x \notin \operatorname{conv} Q$, and this hull is compact by @cor:cvxh-hull-compact. Part 1 of @thm:cvxh-separation gives $u$ and $c$ with $\langle u, x \rangle > c > \langle u, y \rangle$ for all $y \in \operatorname{conv} Q$. A point of $K$ is $\lambda x + (1 - \lambda)y$ with $y \in \operatorname{conv} Q$. Its value of $\langle u, \cdot \rangle$ is less than $\langle u, x \rangle$ unless $\lambda = 1$. So the hyperplane $\langle u, \cdot \rangle = \langle u, x \rangle$ supports $K$ and meets it only at $x$.

Let $K$ be the hull of the two discs $D_\pm$ about $(\pm 1, 0)$, and $x = (1, 1)$. All points of the discs have $y \le 1$, and only $(\pm 1, 1)$ have $y = 1$. A point of $K$ is a convex combination of points of the discs, and it has $y = 1$ only if all the points with positive weight have $y = 1$. So $K \cap \{y = 1\}$ is the segment from $(-1, 1)$ to $(1, 1)$. If $x = (1 - t)p + tq$ with $p, q \in K$ and $0 < t < 1$, then $p$ and $q$ lie in this segment, and $x$ is its end, so $p = q = x$. Thus $x$ is extreme. A hyperplane $\langle u, \cdot \rangle = \langle u, x \rangle$ that supports $K$ at $x$ also supports $D_+$ at $x$. On $D_+$ the function $\langle u, \cdot \rangle$ is largest only at $(1, 0) + u/\lVert u \rVert$, so $u/\lVert u \rVert = (0, 1)$. The only supporting line at $x$ is $y = 1$, and it meets $K$ in a segment. So $x$ is not exposed.
:::

::: solution exr:cvxh-hexagon
The closure of $A$ has the same diameter, and it is compact by @thm:heine-borel, so we take $A$ compact. For a unit vector $u$ let $M(u)$ and $m(u)$ be the largest and the least value of $\langle u, a \rangle$ on $A$, and $c(u) = (M(u) + m(u))/2$. For $a, b \in A$ we have $\langle u, a - b \rangle \le \lVert a - b \rVert \le 1$, so $M(u) - m(u) \le 1$ and
$$A \subseteq S(u) = \{x : \lvert \langle u, x \rangle - c(u) \rvert \le \tfrac12\}.$$
Let $R$ be the largest norm on $A$. Then $\langle u, a \rangle \le \langle v, a \rangle + R\lVert u - v \rVert$, so $\lvert M(u) - M(v) \rvert \le R\lVert u - v \rVert$, and the same holds for $m$. So $c$ is continuous. Also $M(-u) = -m(u)$, so $c(-u) = -c(u)$.

Let $u(\theta) = (\cos\theta, \sin\theta)$. The sum formulas give $u(\theta + \frac{\pi}{3}) = u(\theta) + u(\theta + \frac{2\pi}{3})$. Put
$$g(\theta) = c(u(\theta)) - c(u(\theta + \tfrac{\pi}{3})) + c(u(\theta + \tfrac{2\pi}{3})).$$
Since $u(\theta + \pi) = -u(\theta)$, we get $g(\theta + \frac{\pi}{3}) = c(u(\theta + \frac{\pi}{3})) - c(u(\theta + \frac{2\pi}{3})) - c(u(\theta)) = -g(\theta)$. The continuous function $g$ takes the values $g(0)$ and $-g(0)$ at the ends of $[0, \frac{\pi}{3}]$. By @thm:intermediate-value there is $\theta$ with $g(\theta) = 0$.

Fix this $\theta$, and let $u_0, u_1, u_2$ be $u(\theta)$, $u(\theta + \frac{\pi}{3})$, $u(\theta + \frac{2\pi}{3})$ with the numbers $c_0, c_1, c_2$. The vectors $u_0$ and $u_2$ are linearly independent, so the lines $\langle u_0, x \rangle = c_0$ and $\langle u_2, x \rangle = c_2$ meet at one point $p$. Then $\langle u_1, p \rangle = c_0 + c_2 = c_1$, since $g(\theta) = 0$. So
$$A \subseteq p + \{x : \lvert \langle u_k, x \rangle \rvert \le \tfrac12 \text{ for } k = 0, 1, 2\}.$$
The six lines $\langle \pm u_k, x \rangle = \frac12$ touch the circle of radius $\frac12$ about $0$ at the points $\pm\frac12 u_k$, which are $60$ degrees apart. So the set is the regular hexagon with the inradius $\frac12$, and opposite sides are at the distance $1$.

The circumradius of this hexagon is $\frac12/\cos 30^\circ = 1/\sqrt{3} \approx 0.5774$. This is the radius of @thm:cvxh-jung for $n = 2$ and $D = 1$, so the hexagon gives a second proof of Jung's theorem in the plane.
:::

::: solution exr:cvxh-arcs
Let $e(\varphi) = (\cos\varphi, \sin\varphi)$. A closed arc of length $\ell$ with $0 \le \ell < 2\pi$ is a set $e([\beta, \beta + \ell])$.

Let all arcs be shorter than $2\pi/3$, and let $A_1 = e([\alpha, \alpha + \ell_1])$. Another arc $A_i$ meets $A_1$ at a point $e(\varphi)$ with $\alpha \le \varphi \le \alpha + \ell_1$. Choose $\beta_i$ with $A_i = e(J_i)$, $J_i = [\beta_i, \beta_i + \ell_i]$ and $\varphi \in J_i$. Then $J_i$ lies in the open interval $U = (\alpha - \frac{2\pi}{3}, \alpha + \ell_1 + \frac{2\pi}{3})$, of length less than $2\pi$. On $U$ the map $e$ is one-to-one. So if $A_i$ and $A_j$ meet, then $J_i$ and $J_j$ meet. By @prop:cvxh-intervals the intervals $J_i$ have a common point $\varphi^\ast$, and $e(\varphi^\ast)$ lies in all arcs.

The arcs $e([0, \frac{2\pi}{3}])$, $e([\frac{2\pi}{3}, \frac{4\pi}{3}])$ and $e([\frac{4\pi}{3}, 2\pi])$ have the length $2\pi/3$. Each two of them meet at a common end, and that end is not in the third arc. So the three have no common point.

Let $m \ge 3$ and $0 < \varepsilon < \pi/m$. Let $I_k$ be the open arc $e((\frac{2\pi k}{m} - \varepsilon, \frac{2\pi(k + 1)}{m} + \varepsilon))$ for $k = 0, \dots, m - 1$, and let $A_k$ be the closed arc that is its complement, of length $2\pi - \frac{2\pi}{m} - 2\varepsilon > 0$. The arcs $I_k$ cover the circle, so the $A_k$ have no common point. The point $e(\frac{2\pi(j + 1/2)}{m})$ has the distance at least $\pi/m > \varepsilon$ along the circle from each arc $e([\frac{2\pi k}{m}, \frac{2\pi(k+1)}{m}])$ with $k \ne j$. So it lies in no $I_k$ with $k \ne j$, and it lies in all $A_k$ with $k \ne j$. Thus no number of arcs to test works for all arcs.
:::

::: solution exr:cvxh-tverberg-sharp
Let $r \ge 2$, and let $v_0, \dots, v_n$ be affinely independent. Take each $v_k$ exactly $r - 1$ times, which gives $(r - 1)(n + 1)$ points. Suppose that $r$ parts have hulls with a common point $p$. By @exr:cvxh-unique-coordinates, $p = \sum_k \beta_k v_k$ with unique weights $\beta_k$. For each part, $p$ is a convex combination of its points. Collect the weights of equal points. This writes $p$ as $\sum_k \gamma_k v_k$, where $\gamma_k = 0$ if $v_k$ is not in the part. By uniqueness $\gamma_k = \beta_k$. Choose $k$ with $\beta_k > 0$. Then each of the $r$ parts has a copy of $v_k$, but there are only $r - 1$ copies.
:::

::: solution exr:cvxh-kirchberger-sharp
Let $v_0 = -(e_1 + \dots + e_n)$ and $v_k = e_k$ for $k = 1, \dots, n$. As for the vectors $w_j$ in @sec:cvxh-tverberg, their only linear relations have equal coefficients, so they are affinely independent, and $\sum_k v_k = 0$. Let $P = \{0\}$ and $Q = \{v_0, \dots, v_n\}$.

The sets cannot be separated strictly. If $\langle u, 0 \rangle < c < \langle u, v_k \rangle$ for all $k$, then the average $\langle u, 0 \rangle$ of the values $\langle u, v_k \rangle$ is greater than $c$, a contradiction.

Now drop one point. If we drop $0$, only points of $Q$ remain, and a hyperplane far away works. If we drop $v_j$, suppose $0 = \sum_{k \ne j} \mu_k v_k$ with $\sum_{k \ne j}\mu_k = 1$. Subtract $\frac{1}{n + 1}\sum_k v_k = 0$. This gives an affine relation with the coefficient $-\frac{1}{n + 1}$ at $v_j$, which is not possible. So $0$ is not in the compact set $\operatorname{conv}\{v_k : k \ne j\}$, and part 1 of @thm:cvxh-separation separates them strictly. Sets with fewer points are separated by the same hyperplanes.
:::

::: solution exr:cvxh-steinitz
First, $0 \in \operatorname{int}\operatorname{conv} A$ gives $\operatorname{pos} A = \mathbb{R}^n$. Indeed, $\operatorname{conv} A$ contains a ball about $0$ of some radius $\varepsilon$. For $v \ne 0$ the vector $\frac{\varepsilon}{2\lVert v \rVert}v$ is in $\operatorname{conv} A \subseteq \operatorname{pos} A$, and so is $v$.

Second, if $\operatorname{pos} B = \mathbb{R}^n$, then $0 \in \operatorname{int}\operatorname{conv} B$. If not, @lem:cvxh-point-separation gives $u \ne 0$ with $\langle u, x \rangle \ge 0$ on $\operatorname{conv} B$. Then $\langle u, x \rangle \ge 0$ on $\operatorname{pos} B = \mathbb{R}^n$, but $\langle u, -u \rangle < 0$.

Now $A$ spans $\mathbb{R}^n$. Take a largest linearly independent set $y_1, \dots, y_k$ in $A$. It spans $A$, since a point of $A$ outside its span could be added. So $k = n$. The vector $w = -(y_1 + \dots + y_n)$ is in $\operatorname{pos} A$. By @cor:cvxh-caratheodory-cone, $w$ is a nonnegative combination of at most $n$ points $z_l \in A$. Let $B$ be the set of the points $y_i$ and $z_l$, at most $2n$ points. A vector $v = \sum_i c_i y_i$ is
$$v = \sum_i (c_i + t) y_i + t w, \quad t = \max(0, -c_1, \dots, -c_n),$$
with coefficients at least $0$. Since $w \in \operatorname{pos} B$, we get $v \in \operatorname{pos} B$. So $\operatorname{pos} B = \mathbb{R}^n$, and $0 \in \operatorname{int}\operatorname{conv} B$.

For $A = \{\pm e_1, \dots, \pm e_n\}$ the hull is the set $\sum_i \lvert x_i \rvert \le 1$, which contains the ball of radius $1/\sqrt{n}$ about $0$. If $B \subseteq A$ has fewer than $2n$ points, it misses one point, say $e_1$. Then all points of $B$ have $x_1 \le 0$, and $0$ is not an interior point of $\operatorname{conv} B$. The other cases are the same.
:::

::: solution exr:cvxh-fractional-helly
Write $x <_{\mathrm{lex}} y$ if the first coordinate in which $x$ and $y$ differ is smaller in $x$. A nonempty compact set $K$ has exactly one least point in this order. Indeed, take the least first coordinate on $K$, then the least second coordinate on the compact part where the first one is least, and so on.

Step 1. For each $m$, the set $L_m = \{x : x <_{\mathrm{lex}} m\}$ is convex. Let $x, y \in L_m$ and $z = (1 - t)x + ty$ with $0 < t < 1$. Let $i$ be the first coordinate in which $x$ or $y$ differs from $m$. Before $i$ the coordinates of $z$ and $m$ agree. At $i$ we have $x_i \le m_i$ and $y_i \le m_i$, since both points are below $m$, and one of the two is strict. So $z_i < m_i$ and $z <_{\mathrm{lex}} m$.

Step 2. Let $S$ be a family of $n + 1$ of the sets with a common point, and let $m$ be the least point of $\bigcap S$. The $n + 2$ convex sets of $S$ and $L_m$ have no common point. By @thm:cvxh-helly some $n + 1$ of them have no common point. These include $L_m$, since the sets of $S$ meet. So $n$ sets of $S$ form a family $T$ with $\bigcap T \cap L_m = \varnothing$. Since $m \in \bigcap T$, the point $m$ is also the least point of $\bigcap T$. So $S = T \cup \{C_i\}$ with $C_i$ that contains the least point of $\bigcap T$.

Step 3. Give each of the at least $\alpha\binom{N}{n + 1}$ families $S$ such a family $T$. There are $\binom{N}{n}$ families $T$, so one $T$ is given to at least
$$\alpha\binom{N}{n + 1}\Big/\binom{N}{n} = \frac{\alpha(N - n)}{n + 1}$$
families $S$. They have distinct sets $C_i$ outside $T$, and each of these contains the least point $p$ of $\bigcap T$. So $p$ lies in at least $n + \frac{\alpha(N - n)}{n + 1} \ge \frac{\alpha N}{n + 1}$ sets, since $n \ge \frac{\alpha n}{n + 1}$.

The survey [@deloera2019, Section 3.2, Fractional Helly theorem] states the stronger fraction $1 - (1 - \alpha)^{1/(d + 1)}$ for $N$ convex sets in $\mathbb{R}^d$. It names Katchalski and Liu as the first, describes their use of the lexicographic least point, and says that the weak fraction $\alpha/(d + 1)$ follows by counting.
:::
