---
title: Hopf's lemma and the strong maximum principle
---

## The derivative at the boundary

The weak principle allows that $u$ takes its maximum on the boundary and inside too. For harmonic functions this forces $u$ to be constant. The proof in N9 used means over spheres. Hopf found a proof that needs only the weak principle and a good comparison function. It starts at the boundary. At a point $x_0$ of the boundary where $u$ is largest, the derivative in the direction of the outward normal is not negative. The next lemma, a general form of [[hopf-boundary-lemma|Hopf's lemma]] in N9, says that it is positive.

::: lemma lem:emx-hopf (Hopf's lemma)
Let $B = B_R(y)$ be a ball, $x_0 \in \partial B$ and $\nu = (x_0 - y) / R$. Let $L$ be uniformly elliptic in nondivergence form in $B$ with bounded coefficients. Let $u$ be of class $C^2$ on $B$ and continuous on $B \cup \{ x_0 \}$, with $Lu \le 0$ in $B$ and $u(x) < u(x_0)$ for all $x \in B$. Suppose that one of these holds:

1. $c = 0$ in $B$;
2. $c \ge 0$ in $B$ and $u(x_0) \ge 0$;
3. $u(x_0) = 0$, and $c$ has any sign.

Then
$$ \liminf_{t \to 0^+} \frac{u(x_0) - u(x_0 - t \nu)}{t} > 0 . $$ {#eq:emx-hopf}
:::

::: proof
*Preparation.* The ball $B_{R/2}(x_0 - \frac R2 \nu)$ touches $\partial B$ only at $x_0$. We replace $B$ by this ball. Then $u$ is continuous on $\bar B$ and $u < u(x_0)$ on $\bar B \setminus \{ x_0 \}$. Let its center be $0$, and call its radius $R$ again.

*One operator for the three cases.* Let $m = u(x_0)$ and $w = u - m$, so $w < 0$ in $B$. Let $L_+ = L_0 + c_+$, where $L_0 = L - c$. Then $L_+ w \le 0$ in $B$. In the cases 1 and 2 we have $c_+ = c$ and $L_+ w = Lu - cm \le 0$. In case 3 $w = u \le 0$ and $L_+ u = Lu + c_- u \le 0$.

*The comparison function.* In the ring $D = \{ \frac R2 < |x| < R \}$ let
$$ h(x) = e^{-k |x|^2} - e^{-k R^2} $$ {#eq:emx-hopf-function}
with a number $k > 0$ (@fig:emx-hopf). Then $h > 0$ in $D$ and $h = 0$ for $|x| = R$. We have $\partial_i h = -2k x_i e^{-k|x|^2}$ and $\partial_{ij} h = (4k^2 x_i x_j - 2k \delta_{ij}) e^{-k|x|^2}$, where $\delta_{ij}$ is $1$ for $i = j$ and $0$ otherwise. Since $h \le e^{-k|x|^2}$ and $a_{ii} \le a_1$,
$$ L_+ h \le e^{-k|x|^2} \Big( -4k^2 a_0 \frac{R^2}4 + 2k \big( n a_1 + R \lVert b \rVert_\infty \big) + \sup_B c_+ \Big) . $$
For large $k$ the bracket is negative. We fix such a $k$. Then $L_+ h < 0$ in $D$.

*Comparison.* On the inner sphere $|x| = \frac R2$ the continuous function $w$ is at most $-\delta$ for some $\delta > 0$. Choose $\varepsilon > 0$ with $\varepsilon h \le \delta$ there. Then $w + \varepsilon h \le 0$ on both spheres, and $L_+ (w + \varepsilon h) \le 0$ in $D$. So $w \le -\varepsilon h$ in $D$ by @thm:emx-weak, part 2. With $w(x_0) = 0$ we get
$$ \frac{u(x_0) - u(x_0 - t\nu)}{t} \ge \varepsilon \, \frac{h(x_0 - t \nu)}{t} \longrightarrow 2 \varepsilon k R \, e^{-k R^2} > 0 \qquad (t \to 0^+) . $$
:::

::: figure fig:emx-hopf {fig=n11-emx-hopf width=0.95}
(a) A ball in $U$ that touches the boundary at $x_0$, and the ring $\frac R2 < |x| < R$, shaded. (b) The function $h$ on a radius for $R = 1$ and $k = 2, 4, 8$, divided by its value at $\frac R2$. It is $0$ for $|x| = R$ with a slope that is not $0$. For large $k$ it is convex along the radius in the whole ring, and this gives $L_+ h < 0$.
:::

The lemma needs an *interior ball* at $x_0$: a ball in $U$ with $x_0$ on its boundary. For a boundary of class $C^2$ it exists at every point. At a corner it does not, and there the lemma is false (@exr:emx-corner). The third case is the one to remember. If the value at the point of contact is $0$, the sign of $c$ plays no part.

## No maximum inside

::: theorem thm:emx-strong (Strong maximum principle)
Let $U$ be connected, bounded or not. Let $L$ be uniformly elliptic in nondivergence form in $U$ with bounded coefficients. Let $u$ be of class $C^2$ on $U$ with $Lu \le 0$, and let $u$ have the maximum $M$ in $U$, that is, $u \le M$ in $U$ and $u(x_1) = M$ for some $x_1 \in U$. Suppose that $c = 0$, or that $c \ge 0$ and $M \ge 0$, or that $M = 0$. Then $u = M$ in $U$.
:::

::: proof
Let $K = \{ x \in U : u(x) = M \}$ and $V = U \setminus K$. The set $V$ is open, and we suppose that it is not empty. Since $U$ is connected and $K$ is not empty, $V$ is not closed in $U$. So there is a point $p \in K$ in the closure of $V$. Choose $r > 0$ with $B_{2r}(p) \subset U$ and a point $y \in V$ with $|y - p| < r$.

Let $R$ be the largest radius with $B_R(y) \cap K = \emptyset$. Then $0 < R \le |y - p| < r$, so $\bar B_R(y) \subset U$, and there is a point $x_0 \in K$ on the sphere $\partial B_R(y)$. In the ball $u < M = u(x_0)$. By @lem:emx-hopf the derivative of $u$ at $x_0$ in the direction $x_0 - y$ is positive. But $u$ has a maximum at the interior point $x_0$, so $\nabla u(x_0) = 0$. This is a contradiction, and $V$ is empty.
:::

For a supersolution apply the theorem to $-u$. The case $M = 0$ is used so often that we state it.

::: corollary cor:emx-positive (Positive or zero)
Let $U$ be connected, and let $L$ be as in @thm:emx-strong with $c$ of any sign. Let $u$ be of class $C^2$ on $U$ with $u \ge 0$ and $Lu \ge 0$. Then $u > 0$ in $U$ or $u = 0$ in $U$. If $u > 0$ in $U$, if $x_0 \in \partial U$ has an interior ball, and if $u$ is of class $C^1$ on $U \cup \{ x_0 \}$ with $u(x_0) = 0$, then the derivative of $u$ at $x_0$ in the direction of the outward normal of the ball is negative.
:::

::: proof
The function $-u$ satisfies $L(-u) \le 0$ and $-u \le 0$. If $u$ is $0$ at a point of $U$, then $-u$ has the maximum $0$ there, and @thm:emx-strong gives $u = 0$. The last statement is @lem:emx-hopf for $-u$ in the ball, in case 3.
:::

::: example ex:emx-ordered (Two solutions cannot touch)
Let $U$ be connected, let $f$ be of class $C^1$ on $\mathbb{R}$, and let $u \le v$ be two bounded solutions of $-\Delta u = f(u)$ of class $C^2$ on $U$. Their difference $w = v - u \ge 0$ satisfies
$$ -\Delta w = f(v) - f(u) = -c \, w , \qquad c(x) = -\int_0^1 f' \big( u(x) + s w(x) \big) \, ds . $$ {#eq:emx-difference}
The function $c$ is bounded, and we know nothing about its sign. By @cor:emx-positive $w > 0$ everywhere or $w = 0$ everywhere. So ordered solutions never touch. This step from a nonlinear equation to a linear one for the difference will return in @sec:emx-moving-planes and @sec:emx-iteration.
:::

::: check chk:emx-strong
1. In the proof of @lem:emx-hopf, why do we work in a ring and not in the whole ball?
2. The function $u = x_1^2$ in $U = \mathbb{R}^2$ has the minimum $0$ on a line, and $-\Delta u = -2$. Why is this no contradiction to @cor:emx-positive? Can you find a bounded $c$ with $-\Delta u + cu \ge 0$?
3. Let $U$ be the union of two disjoint balls. Give a function that is not constant, with $\Delta u = 0$ and a maximum in $U$.
4. In a connected $U$ let $-\Delta u = u - u^3$ with $-1 \le u \le 1$. Show that $u = 1$, $u = -1$, or $-1 < u < 1$ in $U$.
:::
