---
title: Bonnesen's inequality
---

The isoperimetric inequality says that $L^2 - 4\pi A \ge 0$ for a plane convex body with perimeter $L$ and area $A$. In the plane a stronger fact holds: the difference also bounds how far the body is from a disc. We measure this distance by the inradius $r$ and the circumradius $R$ of @def:isym-radii.

::: theorem thm:isym-bonnesen (Bonnesen's inequality) {lean="none: Mathlib has no perimeter of a convex body"}
Let $K \subseteq \mathbb{R}^2$ be a convex body with area $A$, perimeter $L$, inradius $r$ and circumradius $R$. Then
$$ L^2 - 4\pi A \ge \pi^2 (R - r)^2 . $$ {#eq:isym-bonnesen}
:::

This is **Bonnesen's inequality**. If $L^2 = 4\pi A$, then $R = r$. Since $K$ is compact, the supremum and the infimum in @def:isym-radii are attained, so there are discs $x + rB \subseteq K$ and $y + rB \supseteq K$. Two such discs with the same radius must be the same disc, so $K$ is a disc. This gives the case of equality of @thm:isym-isoperimetric in the plane again. For the unit square, $L^2 - 4\pi A = 16 - 4\pi = 3.4336$ and $\pi^2 (\frac{\sqrt2}{2} - \frac12)^2 = 0.4233$. For the rectangle with sides $2$ and $1$, the two numbers are $36 - 8\pi = 10.8673$ and $\pi^2 (\frac{\sqrt5}{2} - \frac12)^2 = 3.7699$.

## Counting points on circles

The proof counts the points where a circle of radius $t$ meets the boundary, as in @fig:isym-bonnesen, and integrates this number over the centres of the circles. For $x \in \mathbb{R}^2$ and $t > 0$ let $C(x, t) = \{y : |y - x| = t\}$. For a set $E \subseteq \mathbb{R}^2$ let $N_E(x)$ be the number of points of $E \cap C(x, t)$, a number in $\{0, 1, 2, \dots\} \cup \{\infty\}$.

::: lemma lem:isym-segment-count (Circles that meet a segment) {lean="none: Mathlib has no such integral"}
Let $e$ be a segment of length $a$ in the plane, and let $t > 0$. Then $\int_{\mathbb{R}^2} N_e(x) \, dx = 4at$.
:::

::: proof
By @prop:cvar-rotation and the invariance of the area under translations we may let $e = [0, a] \times \{0\}$. Let $x = (x_1, x_2)$. If $|x_2| > t$, the circle $C(x, t)$ misses the line $\mathbb{R} \times \{0\}$. If $|x_2| < t$, it meets this line at the two points $x_1 \pm s$ with $s = \sqrt{t^2 - x_2^2}$. So, outside the null set $|x_2| = t$, $N_e(x)$ is the number of the points $x_1 + s$ and $x_1 - s$ that lie in $[0, a]$. For a fixed $x_2$ the integral over $x_1$ is $a + a$. By @thm:fub-tonelli the integral is $\int_{-t}^{t} 2a \, dx_2 = 4at$.
:::

::: figure fig:isym-bonnesen {fig=g26-isym-bonnesen width=0.75}
A convex polygon $P$ and a circle of radius $t$ with $r \le t \le R$. Its centre $x$ lies in $P + tB$, and the circle meets the boundary of $P$ in an even number of points, here four.
:::

## The proof

::: proof
Step 1: polygons. Let $P$ be a convex polygon with interior points, area $A$, perimeter $L$, inradius $r$ and circumradius $R$, and let $r \le t \le R$, $t > 0$. The boundary $\partial P$ is the union of the edges, and a point of $\partial P$ that is not a corner lies in exactly one edge. So $N_{\partial P}(x) = \sum_e N_e(x)$ unless $x$ has the distance $t$ from a corner, and these $x$ form a null set. Each $N_e$ is measurable by the formula in the proof of @lem:isym-segment-count, so $N_{\partial P}$ is measurable too, and the lemma gives
$$ \int_{\mathbb{R}^2} N_{\partial P}(x) \, dx = 4Lt . $$

Step 2: each circle with centre in $P + tB$ meets $\partial P$. Let $x \in P + tB$, so some point of $P$ lies in the disc $x + tB$, and suppose that $C = C(x, t)$ misses $\partial P$. The circle is connected and lies in the union of the disjoint open sets $\operatorname{int} P$ and $\mathbb{R}^2 \setminus P$, so it lies in one of them. If $C \subseteq \operatorname{int} P$, then a whole neighbourhood $C + \varepsilon B$ lies in $P$, since $C$ is compact. The disc $x + (t + \varepsilon)B$ is the convex hull of the circle $C(x, t + \varepsilon)$, which lies in $C + \varepsilon B$, so $x + (t + \varepsilon)B \subseteq P$. Then $r \ge t + \varepsilon > r$, which is false. If $C \subseteq \mathbb{R}^2 \setminus P$, then the connected set $P$ misses $C$ and meets the open disc $x + \operatorname{int}(tB)$, so it lies in this open disc. Since $P$ is compact, $P \subseteq x + (t - \varepsilon)B$ for some $\varepsilon > 0$. Then $R \le t - \varepsilon < R$, which is false.

Step 3: almost every such circle meets $\partial P$ at least twice. Let $Z$ be the union of the circles of radius $t$ about the corners of $P$ and of the lines at the distance $t$ from the lines of the edges. It is a null set. Let $x \in (P + tB) \setminus Z$ and $C = C(x, t)$. Each line meets $C$ in at most two points, so $N_{\partial P}(x)$ is finite. Each point $y \in C \cap \partial P$ lies in the relative interior of an edge $e$, and $C$ is not tangent to the line of $e$ at $y$. Near $y$ the polygon $P$ is the half-plane of $e$, because by part 1 of @thm:pltp-facets the inequalities of the other edges are strict at $y$. So on $C$ near $y$ the points on one side of $y$ lie in $\operatorname{int} P$, and those on the other side lie outside $P$. Between two neighbouring meeting points the open arc of $C$ misses $\partial P$, so it lies in $\operatorname{int} P$ or outside $P$. Thus, once around $C$, the arcs change between inside and outside at each meeting point, and the number of changes is even. By step 2 it is at least $1$, so $N_{\partial P}(x) \ge 2$.

Step 4: the quadratic. By step 3 and step 1, $2\operatorname{vol}(P + tB) \le \int_{P + tB} N_{\partial P} \le 4Lt$. In the plane @thm:mixv-steiner and @def:isym-surface-area give $\operatorname{vol}(P + tB) = A + Lt + \pi t^2$. So
$$ q(t) = \pi t^2 - L t + A = \pi \Big( t - \frac{L}{2\pi} \Big)^2 - \frac{L^2 - 4\pi A}{4\pi} \le 0 \quad \text{for } r \le t \le R . $$ {#eq:isym-bonnesen-quadratic}
The value $q(r) \le 0$ gives $L^2 - 4\pi A \ge 0$, and then $q(t) \le 0$ holds exactly for $t$ between the two roots $\frac{L}{2\pi} \pm \frac{1}{2\pi}\sqrt{L^2 - 4\pi A}$. Both $r$ and $R$ lie in this interval, so $R - r \le \frac1\pi \sqrt{L^2 - 4\pi A}$, which is @eq:isym-bonnesen for $P$.

Step 5: all convex bodies. If $K$ is a segment of length $a$, then $L = 2a$, $A = 0$, $r = 0$ and $R = \frac{a}{2}$, and $4a^2 \ge \frac{\pi^2 a^2}{4}$. If $K$ is a point, both sides are $0$. So let $K$ have interior points, and let $0 \in \operatorname{int} K$ after a translation. By part 2 of @thm:cbod-polytopes there are polygons $P_k$ with $P_k \subseteq K \subseteq (1 + \frac1k)P_k$. They have interior points, and $P_k \to K$. The area is continuous by @prop:cbod-volume, and the perimeter by part 1 of @prop:isym-surface-area. The radii are continuous too: let $d_H(M, N) \le \varepsilon$. If $N \subseteq y + RB$, then $M \subseteq N + \varepsilon B \subseteq y + (R + \varepsilon) B$. If $x + \varrho B \subseteq N$ with $\varrho \ge \varepsilon$, then $h_M \ge h_N - \varepsilon \ge h_{x + (\varrho - \varepsilon)B}$ on unit vectors, so $x + (\varrho - \varepsilon) B \subseteq M$ by @eq:cbod-body-of-h. So $|R(M) - R(N)| \le \varepsilon$ and $|r(M) - r(N)| \le \varepsilon$. Now let $k \to \infty$ in @eq:isym-bonnesen for $P_k$.
:::

The quadratic @eq:isym-bonnesen-quadratic says more than @eq:isym-bonnesen. For example, $q(r) \le 0$ gives $L^2 - 4\pi A \ge (L - 2\pi r)^2$ (@exr:isym-bonnesen-r). For the unit square $L - 2\pi r = 4 - \pi = 0.8584$, and $(4 - \pi)^2 = 0.7369$ is a better bound than $0.4233$.

The idea of counting meeting points with moving circles is the integral-geometric proof of Santaló. Gage [@gage2024] reviews it, writes the quadratic as the Bonnesen functional $B(r) = -\pi r^2 + Lr - A = -q(r)$, and gives a new way to show $B \ge 0$ on the whole interval from $r$ to $R$. In step 2 above we used the definitions of $r$ and $R$ for this.

::: check chk:isym-bonnesen

1. Check @eq:isym-bonnesen for the equilateral triangle with side $1$, where $r = \frac{1}{2\sqrt3}$ and $R = \frac{1}{\sqrt3}$.
2. Where does step 3 use that $x \notin Z$?
3. For which plane convex bodies is the right side of @eq:isym-bonnesen equal to $0$?
:::
