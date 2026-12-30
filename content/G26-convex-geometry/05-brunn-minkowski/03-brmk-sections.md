---
title: Sections of a body
---

## Parallel sections

Let $K$ be a convex body in $\mathbb{R}^n$, $n \ge 2$, and let $u$ be a unit vector. We cut $K$ by the hyperplanes $\langle x, u \rangle = s$. Choose an orthonormal basis $w_1, \dots, w_{n-1}, u$ of $\mathbb{R}^n$. The map $(y, s) \mapsto \sum_i y_i w_i + s u$ is orthogonal, so it keeps volumes (@thm:cvar-linear). Through it we may assume $u = e_n$ and write the points of $\mathbb{R}^n$ as $x = (y, s)$ with $y \in \mathbb{R}^{n-1}$. The *section* of $K$ at height $s$ is
$$ K(s) = \{ y \in \mathbb{R}^{n-1} : (y, s) \in K \} , \qquad v(s) = \operatorname{vol}_{n-1}(K(s)) . $$
Each $K(s)$ is compact and convex. On the compact set $K$ the continuous function $\langle x, u \rangle$ has a least value $a$ and a greatest value $b$ (@thm:extreme-value-rn). The segment between two points where these values are taken lies in $K$, since $K$ is convex. The function is affine on it, so it takes each value in $[a, b]$ there. So $K(s)$ is nonempty exactly for $a \le s \le b$.

On the Borel sets of $\mathbb{R}^n = \mathbb{R}^{n-1} \times \mathbb{R}$ Lebesgue measure is the product $\operatorname{vol}_{n-1} \otimes \operatorname{vol}_1$. Both measures give each box its volume, and the argument of @ex:fub-product-examples, part 2, works with @prop:fub-borel-plane in $\mathbb{R}^{j + k}$. A compact set is a Borel set. So @thm:fub-product-measure says that $v$ is measurable and
$$ \operatorname{vol}(K) = \int_a^b v(s) \, ds . $$ {#eq:brmk-cavalieri}

::: example ex:brmk-tetrahedron (A tetrahedron cut parallel to two edges)
Let $T = \operatorname{conv}\{(0, 0, 0), (1, 0, 0), (0, 0, 1), (0, 1, 1)\}$ and $u = e_3$. The edges from $(0, 0, 0)$ to $(1, 0, 0)$ and from $(0, 0, 1)$ to $(0, 1, 1)$ lie in the planes $s = 0$ and $s = 1$. The section at height $s$ is the convex hull of the points where the four other edges cross the plane, so
$$ T(s) = [0, 1 - s] \times [0, s] , \qquad v(s) = s(1 - s) = 4s(1 - s) \, v(\tfrac12) . $$
The root $r(s) = v(s)^{1/2}$ satisfies $r^2 + (s - \frac12)^2 = \frac14$, so its graph is a half circle, and $r$ is concave. The sections at $s = \frac14$ and $s = \frac34$ are a wide and a tall rectangle of area $\frac{3}{16}$, and half of their sum is the square $T(\frac12) = [0, \frac12]^2$, as in @fig:brmk-sections.
:::

::: figure fig:brmk-sections {fig=g26-brmk-sections width=0.85}
(a) The tetrahedron $T$ of @ex:brmk-tetrahedron with its sections at the heights $\frac14$, $\frac12$ and $\frac34$. (b) The two outer sections, $[0, \frac34] \times [0, \frac14]$ and $[0, \frac14] \times [0, \frac34]$, and the middle section $[0, \frac12]^2$ with a dashed outline, which is half of their sum.
:::

The theorem below is **Brunn's theorem on sections**. It turns the inequality of the last section into a statement on one function of one variable.

::: theorem thm:brmk-sections (Brunn's theorem on sections) {lean="none: Mathlib has no Brunn-Minkowski inequality"}
Let $K \subseteq \mathbb{R}^n$, $n \ge 2$, be a convex body, let $u$ be a unit vector, and let $v$ and $[a, b]$ be as above.

1. The function $r = v^{1/(n-1)}$ is concave on $[a, b]$.
2. The function $v$ is continuous on the closed interval $[a, b]$.
3. If $K$ has interior points, then $a < b$ and $v(s) > 0$ for $a < s < b$.
:::

::: proof
*Part 1.* Let $s, s' \in [a, b]$ and $0 \le t \le 1$. If $y \in K(s)$ and $y' \in K(s')$, then $(1 - t)(y, s) + t(y', s')$ lies in $K$, since $K$ is convex. So
$$ (1 - t) K(s) + t K(s') \subseteq K((1 - t)s + t s') . $$
The sets $K(s)$ and $K(s')$ are nonempty and compact. Form 2 of @cor:brmk-measurable in $\mathbb{R}^{n-1}$ gives $r((1 - t)s + ts') \ge (1 - t) r(s) + t r(s')$, so $r$ is concave (@def:convex-function).

*Part 2.* First we show $\limsup_j v(s_j) \le v(s)$ for $s_j \to s$ in $[a, b]$. Let $\varepsilon > 0$, and let $B'$ be the closed unit ball of $\mathbb{R}^{n-1}$. We claim that $K(s_j) \subseteq K(s) + \varepsilon B'$ for all large $j$. If not, then for infinitely many $j$ there is a $y_j \in K(s_j)$ at a distance more than $\varepsilon$ from $K(s)$. The points $(y_j, s_j)$ lie in the compact set $K$, so a subsequence converges to a point $(y, s) \in K$. Then $y \in K(s)$, while the distance of $y$ from $K(s)$ is at least $\varepsilon$. This is a contradiction. So $\limsup_j v(s_j) \le \operatorname{vol}_{n-1}(K(s) + \varepsilon B')$. For $\varepsilon \downarrow 0$ the compact sets $K(s) + \varepsilon B'$ decrease to the closed set $K(s)$, and @thm:salg-continuity gives $\operatorname{vol}_{n-1}(K(s) + \varepsilon B') \to v(s)$.

Next, let $s' \in [a, b]$ lie between $s$ and an end $e$ of $[a, b]$, so $s' = (1 - \lambda) s + \lambda e$ with $0 \le \lambda \le 1$. By part 1, $r(s') \ge (1 - \lambda) r(s) + \lambda r(e) \ge (1 - \lambda) r(s)$. For $s' \to s$ we have $\lambda \to 0$, so $\liminf r(s') \ge r(s)$ from each side. With the first step, $r$ and $v = r^{n-1}$ are continuous on $[a, b]$.

*Part 3.* Let $x_0 + \rho B \subseteq K$ with $\rho > 0$, and put $s_0 = \langle x_0, u \rangle$. Then $a \le s_0 - \rho < s_0 + \rho \le b$, and $K(s_0)$ contains a ball of radius $\rho$ in $\mathbb{R}^{n-1}$, so $r(s_0) > 0$. For $a < s \le s_0$ write $s = (1 - \lambda) a + \lambda s_0$ with $0 < \lambda \le 1$. Then $r(s) \ge \lambda r(s_0) > 0$ by part 1, and the same argument works for $s_0 \le s < b$.
:::

So $v$ is continuous on $[a, b]$ and $0$ outside it. At an end of $[a, b]$ it can jump from $0$ to a positive value, as for a cylinder $D \times [0, 1]$, where $v = \operatorname{vol}_{n-1}(D)$ on all of $[0, 1]$. The function $v$ itself need not be concave: a cone in $\mathbb{R}^3$ with its apex at height $1$ and a disc of radius $1$ at height $0$ has $v(s) = \pi (1 - s)^2$, which is convex.

::: corollary cor:brmk-symmetric-section (The central section is the largest) {lean="none: Mathlib has no Brunn-Minkowski inequality"}
Let $K = -K$ be a convex body in $\mathbb{R}^n$, $n \ge 2$, and let $u$ be a unit vector. Then $v(s) \le v(0)$ for all $s$: the section through $0$ orthogonal to $u$ has the largest volume among the sections orthogonal to $u$.
:::

::: proof
Since $K = -K$, the section at $-s$ is $-K(s)$, so $v(-s) = v(s)$ and $[a, b] = [-b, b]$. For $|s| \le b$ part 1 of @thm:brmk-sections gives $r(0) \ge \frac12 r(s) + \frac12 r(-s) = r(s)$. Outside $[-b, b]$ the function $v$ is $0$.
:::

The cylinder $[-1, 1]^n$ shows that other sections can be as large as the central one. @exr:brmk-symmetric-section asks when this happens.

## Half-spaces through the centroid

Let $K$ have interior points. Its *centroid* is the point $c(K) = \frac{1}{\operatorname{vol}(K)} \int_K x \, dx$, where the integral is taken coordinate by coordinate. The coordinates are bounded on $K$, so the integrals exist. A translation $K + z$ has the centroid $c(K) + z$. In the coordinates above, Fubini's theorem (@thm:fub-fubini) gives
$$ \langle c(K), u \rangle = \frac{1}{\operatorname{vol}(K)} \int_a^b s \, v(s) \, ds . $$ {#eq:brmk-centroid-height}

::: example ex:brmk-triangle-pyramid (A triangle and a pyramid)
Let $T$ be a triangle, and let $u$ be orthogonal to one side, pointing toward the opposite corner. The sections are the chords parallel to this side, with lengths $v(s) = \ell (1 - s/h)$ on $[0, h]$. By @eq:brmk-centroid-height the centroid has the height $h/3$. The part above it is a triangle similar to $T$ with the factor $\frac23$, so it has the part $\frac49$ of the area.

The pyramid $P = \operatorname{conv}\{(\pm 1, \pm 1, 0), (0, 0, 1)\}$ has the square sections $v(s) = 4(1 - s)^2$ on $[0, 1]$. So $\operatorname{vol}(P) = \frac43$, and the centroid has the height $\frac34 \int_0^1 4s(1 - s)^2 \, ds = \frac14$. The part above it is $\int_{1/4}^1 4(1 - s)^2 \, ds = \frac43 \cdot \frac{27}{64}$, the part $\frac{27}{64}$ of the volume.
:::

The two parts $\frac49$ and $\frac{27}{64}$ are $(n/(n + 1))^n$ for $n = 2$ and $n = 3$. **Grünbaum's inequality** says that no half-space through the centroid holds less. The numbers $(n/(n + 1))^n$ are $\frac12$, $\frac49$, $\frac{27}{64}$, $0.4096$ for $n = 1, 2, 3, 4$, and they decrease to $1/e$. So in each dimension a half-space through the centroid holds more than $1/e$ of the volume, a remark that Grünbaum makes [@grunbaum1960, Remark (iii)].

::: theorem thm:brmk-grunbaum (Grünbaum's inequality) {lean="none: Mathlib has no Brunn-Minkowski inequality"}
Let $K \subseteq \mathbb{R}^n$, $n \ge 1$, be a convex body with interior points and centroid $c$. Each closed half-space $H$ with $c \in H$ satisfies
$$ \operatorname{vol}(K \cap H) \ge \Big( \frac{n}{n + 1} \Big)^n \operatorname{vol}(K) . $$
:::

The proof compares $K$ with a cone, through the function $r$.

1. Put $c = 0$, and let $g$ be the linear function with $g(0) = r(0)$ whose cone has the same volume as $K$ above the height $0$.
2. Concavity gives $r \le g$ below $0$, and one change of sign of $r - g$ above $0$.
3. So the cone, continued below $0$ to the volume of $K$, has its centroid at a height $m \ge 0$.
4. The part of the cone above $m$ is $(n/(n + 1))^n$ of the volume, and it lies above $0$.

::: proof
For $n = 1$ the body is an interval, its centroid is the midpoint, and each half-space through it holds half the length. Let $n \ge 2$. Write $H = \{ \langle x, u \rangle \ge \beta \}$ with a unit vector $u$ and $\beta \le \langle c, u \rangle$. A larger $\beta$ makes $K \cap H$ smaller, so we may take $\beta = \langle c, u \rangle$. After a translation $c = 0$ and $\beta = 0$. Let $v$, $[a, b]$ and $r = v^{1/(n-1)}$ be as in @thm:brmk-sections. So $r$ is concave and continuous on $[a, b]$ and positive on $(a, b)$. By @eq:brmk-centroid-height, $\int_a^b s v(s) \, ds = 0$, and so $a < 0 < b$.

Let $V = \operatorname{vol}(K)$, $V_+ = \int_0^b v$ and $V_- = \int_a^0 v$. Put $\rho = r(0) > 0$, $\gamma = n V_+ / \rho^{n-1} > 0$ and $g(s) = \rho(1 - s/\gamma)$. Then
$$ \int_0^\gamma g(s)^{n-1} \, ds = \frac{\rho^{n-1} \gamma}{n} = V_+ . $$

*Below $0$.* We show $r \le g$ on $[a, 0]$. Let $r(s_1) > g(s_1)$ with $a \le s_1 < 0$. For $0 < s \le b$ write $0 = (1 - \lambda) s_1 + \lambda s$ with $0 < \lambda < 1$. Concavity of $r$ and linearity of $g$ give
$$ (1 - \lambda) g(s_1) + \lambda g(s) = g(0) = r(0) \ge (1 - \lambda) r(s_1) + \lambda r(s) > (1 - \lambda) g(s_1) + \lambda r(s) . $$
So $r < g$ on $(0, b]$. Then $g > 0$ on $(0, b]$, so $b < \gamma$. Both functions are continuous, so $V_+ = \int_0^b r^{n-1} < \int_0^b g^{n-1} < V_+$, a contradiction.

*Above $0$.* The function $\varphi = r - g$ is concave on $[0, b]$ with $\varphi(0) = 0$. By @lem:mvt-three-chords, applied to the convex function $-\varphi$, the slope $\varphi(s)/s$ decreases on $(0, b]$. So the set of $s \in (0, b]$ with $\varphi(s) \ge 0$ is an interval $(0, s^*]$, or empty with $s^* = 0$. If $b > \gamma$, then $\varphi(\gamma) = r(\gamma) \ge 0$ gives $r \ge g$ on $[0, \gamma]$, and $r > 0$ on $(\gamma, b)$. Then $V_+ \ge \int_0^\gamma g^{n-1} + \int_\gamma^b r^{n-1} > V_+$. So $b \le \gamma$.

Let $R = r$ on $[a, b]$ and $R = 0$ elsewhere, and let $G = g$ on $(-\infty, \gamma]$ and $G = 0$ on $(\gamma, \infty)$. On $[0, \infty)$ the difference $R^{n-1} - G^{n-1}$ is $\ge 0$ on $[0, s^*]$ and $\le 0$ after $s^*$, and its integral is $V_+ - V_+ = 0$. So
$$ \int_0^\infty s \big( R^{n-1} - G^{n-1} \big) \, ds = \int_0^\infty (s - s^*) \big( R^{n-1} - G^{n-1} \big) \, ds \le 0 , $$
since the two factors have opposite signs at each $s$. On $(-\infty, 0]$ the function $s \mapsto \int_s^0 g^{n-1}$ is continuous and decreasing, with the values $0$ at $s = 0$ and $\infty$ at $-\infty$. Choose $a'$ with $\int_{a'}^0 g^{n-1} = V_-$. Since $r \le g$ on $[a, 0]$, we get $a' \ge a$. Put $G_- = g$ on $[a', 0]$ and $G_- = 0$ below $a'$. Now $R^{n-1} - G_-^{n-1}$ is $\le 0$ on $[a', 0]$ and $\ge 0$ below $a'$, with integral $0$. In the same way
$$ \int_{-\infty}^0 s \big( R^{n-1} - G_-^{n-1} \big) \, ds = \int_{-\infty}^0 (s - a') \big( R^{n-1} - G_-^{n-1} \big) \, ds \le 0 . $$

*The cone.* Add the two inequalities. With $w = g^{n-1}$ on $[a', \gamma]$ they give
$$ 0 = \int_a^b s \, v(s) \, ds \le \int_{a'}^\gamma s \, w(s) \, ds = m V , \qquad \int_{a'}^\gamma w = V_- + V_+ = V , $$
which defines $m$, so $m \ge 0$. Put $\eta = \gamma - a'$. The substitution $\tau = \gamma - s$ and $w = (\rho/\gamma)^{n-1} \tau^{n-1}$ give
$$ \gamma - m = \frac{\int_0^\eta \tau^n \, d\tau}{\int_0^\eta \tau^{n-1} \, d\tau} = \frac{n \eta}{n + 1} , \qquad \frac1V \int_m^\gamma w(s) \, ds = \Big( \frac{\gamma - m}{\eta} \Big)^n = \Big( \frac{n}{n + 1} \Big)^n . $$
Since $m \ge 0$, we get $\operatorname{vol}(K \cap H) = V_+ = \int_0^\gamma w \ge \int_m^\gamma w = (n/(n + 1))^n V$.
:::

The function $w = g^{n-1}$ is the section function of a cone over an $(n - 1)$-ball with its apex at the height $\gamma$, and @fig:brmk-centroid shows the plane case. If $r$ is linear and $0$ at $b$, then $r = g$, $b = \gamma$ and $a = a'$. All the inequalities of the proof are then equalities. @exr:brmk-grunbaum-cones shows that equality holds only for such cones. The theorem is due to Grünbaum [@grunbaum1960, Theorem 2 and its proof in Section 3]. His proof compares $K$ with a cone as well, after it replaces each section by an $(n - 1)$-ball of the same volume, and he notes that the bound cannot be improved [@grunbaum1960, Remark (i)].

::: figure fig:brmk-centroid {fig=g26-brmk-centroid width=0.9}
(a) A plane body $K$ with its centroid at $0$ and the line $s = 0$. (b) The triangle with the chord lengths $g(s)$: it has the same area as $K$ above $s = 0$ and the same area below. Its centroid lies at the height $m \ge 0$, and above $m$ it holds $\frac49$ of its area.
:::

The program finds the least part over $720$ directions through the centroid of a polygon. Over $200$ random polygons the least value it found was $0.444444447$, a little above $\frac49$.

```go file=examples/G26/brunn/brunn.go region=grunbaum
// GrunbaumRatio returns the least area fraction of P on one side of a line
// through the centroid, over m directions, and the direction where it
// occurs.
func GrunbaumRatio(P []Point, m int) (float64, Point) {
    c := Centroid(P)
    total := Area(P)
    best, arg := 1.0, Point{}
    for k := 0; k < m; k++ {
        t := 2 * math.Pi * float64(k) / float64(m)
        u := Point{math.Cos(t), math.Sin(t)}
        r := Area(Clip(P, u, c.Dot(u))) / total
        if r < best {
            best, arg = r, u
        }
    }
    return best, arg
}
```

::: check chk:brmk-sections

1. Find $v(s)$ for the ball $B$ in $\mathbb{R}^3$ and $u = e_3$, and check that $v^{1/2}$ is concave.
2. Find the least part of the area that a line through the centroid cuts from the square $[0, 1]^2$.
3. Why does the proof of @thm:brmk-grunbaum need $r(0) > 0$?
:::
