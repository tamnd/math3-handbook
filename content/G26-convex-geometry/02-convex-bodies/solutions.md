---
title: Solutions
---

::: solution exr:cbod-four-bodies
A point of the hull of finitely many points $y_1, \dots, y_k$ is $\sum_i \lambda_i y_i$ with weights $\lambda_i \ge 0$ of sum $1$. So $\langle \sum_i \lambda_i y_i, x \rangle \le \max_i \langle y_i, x \rangle$, and the maximum of a linear function on the hull is its maximum at the points $y_i$.

1. The triangle has the corners $0$, $e_1$ and $e_2$, so $h(x) = \max(0, x_1, x_2)$.
2. A point of $B(c, r)$ is $c + rz$ with $|z| \le 1$. Then $\langle c + rz, x \rangle \le \langle c, x \rangle + r|x|$, with equality at $z = x/|x|$ for $x \ne 0$. So $h(x) = \langle c, x \rangle + r|x|$.
3. The rectangle has the corners $(0, 0)$, $(a, 0)$, $(0, b)$ and $(a, b)$. So $h(x) = \max(0, a x_1, b x_2, a x_1 + b x_2) = a \max(x_1, 0) + b \max(x_2, 0)$.
4. The segment is the hull of $p$ and $q$, so $h(x) = \max(\langle p, x \rangle, \langle q, x \rangle)$.
:::

::: solution exr:cbod-dilates
If $\lambda + \mu = 0$, both sides are $\{0\}$. Let $\lambda + \mu > 0$. Each point $(\lambda + \mu) x$ with $x \in K$ is $\lambda x + \mu x \in \lambda K + \mu K$. Conversely, for $x, y \in K$,
$$ \lambda x + \mu y = (\lambda + \mu) \Big( \frac{\lambda}{\lambda + \mu} x + \frac{\mu}{\lambda + \mu} y \Big) \in (\lambda + \mu) K , $$
since $K$ is convex. For $A = \{0, 1\}$ we get $A + A = \{0, 1, 2\}$ and $2A = \{0, 2\}$.
:::

::: solution exr:cbod-faces-direct
Let $x \in F(K, u)$ and $y \in F(L, u)$. Then $\langle x + y, u \rangle = h_K(u) + h_L(u) = h_{K + L}(u)$ by @prop:cbod-support-rules, so $x + y \in F(K + L, u)$. Conversely, let $z \in F(K + L, u)$, and write $z = x + y$ with $x \in K$ and $y \in L$. Then $\langle x, u \rangle + \langle y, u \rangle = h_K(u) + h_L(u)$, and $\langle x, u \rangle \le h_K(u)$, $\langle y, u \rangle \le h_L(u)$. So both inequalities are equalities, and $x \in F(K, u)$, $y \in F(L, u)$.

Let $Q = [0, 1]^2$ and $T = \operatorname{conv}\{0, e_1, e_2\}$.

1. $F(Q, e_1) = \{1\} \times [0, 1]$ and $F(T, e_1) = \{e_1\}$, so the face is the segment from $(2, 0)$ to $(2, 1)$.
2. $F(Q, e_2) = [0, 1] \times \{1\}$ and $F(T, e_2) = \{e_2\}$, so the face is the segment from $(0, 2)$ to $(1, 2)$.
3. $F(Q, (1, 1)) = \{(1, 1)\}$ and $F(T, (1, 1))$ is the segment from $e_1$ to $e_2$. So the face is the segment from $(2, 1)$ to $(1, 2)$.

The sum is the pentagon with the corners $(0, 0)$, $(2, 0)$, $(2, 1)$, $(1, 2)$ and $(0, 2)$.
:::

::: solution exr:cbod-square-disc-distance
The square $C$ has the corners $(\pm 1, \pm 1)$, so $h_C(u) = |u_1| + |u_2|$, and $h_B(u) = 1$ for $|u| = 1$. Since $|u_i| \le 1$, we have $|u_1| + |u_2| \ge u_1^2 + u_2^2 = 1$. Also $(|u_1| + |u_2|)^2 = 1 + 2|u_1 u_2| \le 2$. So
$$ 0 \le h_C(u) - h_B(u) \le \sqrt{2} - 1 , $$
with equality on the right at $u = (1, 1)/\sqrt{2}$. By @eq:cbod-metric the distance is $\sqrt{2} - 1$. It is the distance of the corner $(1, 1)$ from $B$.
:::

::: solution exr:cbod-ellipse-width
By @ex:cbod-support-examples, $h(u) = (a^2 u_1^2 + b^2 u_2^2)^{1/2}$. Since $h(-u) = h(u)$, the width is $2h(u)$. For a unit vector $u$ the number $a^2 u_1^2 + b^2 u_2^2$ lies between $\min(a^2, b^2)$ and $\max(a^2, b^2)$, and it takes these values at $e_1$ and $e_2$. So the least width is $2\min(a, b)$ and the largest width is $2\max(a, b)$.
:::

::: solution exr:cbod-ellipse-polygons
The corners of $P_m$ lie in $E$, so $P_m \subseteq E$ and $h_{P_m} \le h_E$. By @eq:cbod-metric,
$$ d_H(P_m, E) = \max_{\theta} \Big( h_E(u(\theta)) - \max_k \langle v_k, u(\theta) \rangle \Big) , \qquad h_E(u) = (4u_1^2 + u_2^2)^{1/2} . $$
A numerical check on $200000$ equally spaced angles, with a finer search near the best angle, gives the following values.

| $m$ | $d_H(P_m, E)$ | $m^2 d_H(P_m, E)$ |
| --- | --- | --- |
| $8$ | $0.126897$ | $8.1214$ |
| $16$ | $0.036407$ | $9.3202$ |
| $32$ | $0.009495$ | $9.7226$ |
| $64$ | $0.002400$ | $9.8322$ |
| $128$ | $0.000602$ | $9.8602$ |

The guess is $\pi^2 \approx 9.8696$. We prove it. Let $A$ be the diagonal matrix with the entries $2$ and $1$, so $E = A B$ and $v_k = A c_k$ with $c_k = u(2\pi k/m)$. Put $\delta = \pi/m$.

Upper bound. Let $|u| = 1$, and let $y \in E$ have $\langle y, u \rangle = h_E(u)$. We may take $y = A c$ with $|c| = 1$. Then $c$ lies on an arc of the circle between $c_k$ and $c_{k+1}$. Let $c_*$ be the middle of this arc. Then $c = \alpha c_* + \beta c_*^\perp$ with $\cos\delta \le \alpha \le 1$ and $|\beta| \le \sin\delta$. The point $z = A(\cos\delta \, c_* + \beta c_*^\perp)$ lies on the edge $[v_k, v_{k+1}]$, so $\langle z, u \rangle \le h_{P_m}(u)$. Also $y - z = (\alpha - \cos\delta) A c_*$ and $\langle A c_*, u \rangle \le h_E(u) \le 2$. So $h_E(u) - h_{P_m}(u) \le \langle y - z, u \rangle \le 2(1 - \cos\delta)$.

Lower bound. Take $c_* = u(\delta)$, the middle between $c_0 = e_1$ and $c_1$, and let $u$ be the unit vector in the direction of $A^{-1} c_*$. Then $\langle A c, u \rangle = \langle c, A u \rangle = \lambda \langle c, c_* \rangle$ with $\lambda = h_E(u) > 0$, since $A$ is symmetric. The largest value of $\langle c_k, c_* \rangle$ over the corners is $\cos\delta$. So $h_{P_m}(u) = \lambda \cos\delta$ and $h_E(u) = \lambda$, and $d_H(P_m, E) \ge (1 - \cos\delta) h_E(u)$.

As $m \to \infty$, $m^2 (1 - \cos(\pi/m)) \to \pi^2/2$, and $u \to e_1$ gives $h_E(u) \to 2$. Both bounds give $m^2 d_H(P_m, E) \to \pi^2$. The caps at the ends of the long axis are the largest ones, since $A$ stretches them by the factor $2$. So the limit is twice the limit $\pi^2/2$ for the disc in @eq:cbod-regular-polygons.
:::

::: solution exr:cbod-hull-union
The set $K \cup L$ is compact, so $M = \operatorname{conv}(K \cup L)$ is a convex body by @cor:cvxh-hull-compact. Each point of $M$ is a combination $\sum_i \lambda_i y_i$ of points $y_i \in K \cup L$ with weights of sum $1$. So $\langle \sum_i \lambda_i y_i, x \rangle \le \max_i \langle y_i, x \rangle \le \max(h_K(x), h_L(x))$. Since $K \cup L \subseteq M$, also $h_M \ge \max(h_K, h_L)$.

The minimum need not be a support function. Let $K = \{e_1\}$ and $L = \{-e_1\}$. Then $p = \min(h_K, h_L)$ is $p(x) = -|x_1|$, and $p(e_1) + p(-e_1) = -2 < 0 = p(0)$. So $p$ is not sublinear. If $K \subseteq L$, then $\min(h_K, h_L) = h_K$ is a support function.
:::

::: solution exr:cbod-abc
If $a, b, c \ge 0$, then $a|x_1|$, $b|x_2|$ and $c|x|$ are the support functions of the segments $[-a, a] \times \{0\}$ and $\{0\} \times [-b, b]$ and of the disc $cB$ (@exr:cbod-four-bodies). By @prop:cbod-support-rules, $h$ is the support function of $[-a, a] \times [-b, b] + cB$. For $c > 0$ this is a rectangle with rounded corners.

Conversely, let $h$ be a support function. Then $h$ is sublinear and so convex, and $g(s) + g(-s) \ge 2g(0)$ for its restriction $g$ to each line.

1. On the line $x = (s, 1)$ we get $2a|s| + 2c\big((1 + s^2)^{1/2} - 1\big) \ge 0$. Since $0 \le (1 + s^2)^{1/2} - 1 \le s^2/2$, this gives $2a|s| + |c| s^2 \ge 0$. Divide by $|s|$ and let $s \to 0$: $a \ge 0$.
2. On the line $x = (1, s)$ the same argument gives $b \ge 0$.
3. On the line $x = (1 + s, 1 - s)$ with $|s| < 1$, the terms with $a$ and $b$ are linear in $s$. So $2c\big((2 + 2s^2)^{1/2} - \sqrt{2}\big) \ge 0$, and $c \ge 0$.

So $h$ is a support function if and only if $a, b, c \ge 0$.
:::

::: solution exr:cbod-lean-sum
On paper: there are $x \in A$ with $\langle x, u \rangle = a$ and $y \in C$ with $\langle y, u \rangle = b$. Then $x + y \in A + C$ has the value $a + b$. Each point of $A + C$ is $x' + y'$ with $x' \in A$ and $y' \in C$, and its value is $\langle x', u \rangle + \langle y', u \rangle \le a + b$. The Lean proof follows these lines.

```lean
import Mathlib
open Pointwise

theorem g26_supp_add {n : ℕ} (u : EuclideanSpace ℝ (Fin n)) {A C : Set (EuclideanSpace ℝ (Fin n))} {a b : ℝ}
    (ha : IsGreatest ((fun x => inner ℝ x u) '' A) a)
    (hb : IsGreatest ((fun x => inner ℝ x u) '' C) b) :
    IsGreatest ((fun x => inner ℝ x u) '' (A + C)) (a + b) := by
  obtain ⟨⟨x, hx, rfl⟩, ha2⟩ := ha
  obtain ⟨⟨y, hy, rfl⟩, hb2⟩ := hb
  refine ⟨⟨x + y, Set.add_mem_add hx hy, inner_add_left x y u⟩, ?_⟩
  rintro _ ⟨_, ⟨x', hx', y', hy', rfl⟩, rfl⟩
  simp only [inner_add_left]
  exact add_le_add (ha2 ⟨x', hx', rfl⟩) (hb2 ⟨y', hy', rfl⟩)
```

The line `open Pointwise` makes $A + C$ the set of the sums $x + y$. The first two lines of the proof take the points $x$ and $y$ out of the hypotheses. The `refine` line gives the point $x + y$, and the last three lines prove the bound for a point $x' + y'$.
:::

::: solution exr:cbod-area-h
Extend $h$ to $H(r u(\theta)) = r h(\theta)$ for $r > 0$. This is $h_K$, and it is of class $C^2$ on $\mathbb{R}^2 \setminus \{0\}$. In polar coordinates with $r = 1$ the gradient of $H$ at $u(\theta)$ is $(\partial_r H) u + (\partial_\theta H) u^\perp = h(\theta) u(\theta) + h'(\theta) u^\perp(\theta)$. By @cor:cbod-gradient this gradient is the single point of $F(K, u(\theta))$, so $F(K, u(\theta)) = \{x(\theta)\}$.

Since $u' = u^\perp$ and $(u^\perp)' = -u$,
$$ x' = h' u + h u^\perp + h'' u^\perp - h' u = (h + h'') u^\perp . $$
So $x$ has the period $2\pi$, it is of class $C^1$, and $x' \ne 0$. By @thm:cvxh-support each boundary point of $K$ lies in a face $F(K, u)$, so $x$ takes each point of $\partial K$ as a value.

1. $K$ does not lie in a line. If $\langle y, v \rangle$ had the same value for all $y \in K$, with a unit vector $v$, then $K = F(K, v)$ would be one point $z$. Then $h = \langle z, u \rangle$ and $h + h'' = 0$, against the hypothesis. So $K$ has interior points by @prop:cvxh-relative-interior.
2. The map $x$ is one-to-one on $[0, 2\pi)$. Let $x(s) = x(t) = z$ with $u(s) \ne u(t)$. Both vectors lie in the convex cone $N(K, z)$ of @def:cbod-normal-cone. If $u(s) = -u(t)$, then $\langle y, u(s) \rangle = \langle z, u(s) \rangle$ for all $y \in K$, against part 1. Otherwise $N(K, z)$ holds $u(\theta)$ for all $\theta$ on the shorter arc between $s$ and $t$. So $x(\theta) = z$ on this arc, against $x' \ne 0$.
3. We may take $0$ to be an interior point. A translation of $K$ by $a$ adds $l(\theta) = \langle a, u(\theta) \rangle$ to $h$, and $l + l'' = 0$. Two integrations by parts give $\int_0^{2\pi} l (h + h'') \, d\theta = \int_0^{2\pi} (l + l'') h \, d\theta = 0$. So the translation does not change $\int_0^{2\pi} h (h + h'') \, d\theta$.
4. Now $h > 0$, and each ray from $0$ meets $\partial K$ in exactly one point. By part 2 the map $\psi(s, \theta) = s x(\theta)$ is one-to-one on $(0, 1) \times (0, 2\pi)$. Its image is the interior of $K$ without the segment $\{s x(0) : 0 \le s < 1\}$. The segment is a null set. So is $\partial K$, since $\lambda K$ lies in the interior of $K$ for $0 < \lambda < 1$ and $\operatorname{vol}(\lambda K) = \lambda^2 \operatorname{vol}(K)$.

The columns of $D\psi$ are $x$ and $s x'$, and $\det(h u + h' u^\perp, u^\perp) = h$. So $\det D\psi = s \, h (h + h'') > 0$. By @thm:cvar-change-of-variables and @thm:fub-tonelli,
$$ \operatorname{vol}(K) = \int_0^1 \int_0^{2\pi} s \, h (h + h'') \, d\theta \, ds = \frac12 \int_0^{2\pi} h (h + h'') \, d\theta = \frac12 \int_0^{2\pi} (h^2 - h'^2) \, d\theta . $$
The last step integrates $h h''$ by parts, and the boundary terms cancel, since $h$ has the period $2\pi$.

The ellipse. Put $D(\theta) = a^2 \cos^2\theta + b^2 \sin^2\theta$, so $h = D^{1/2}$ and $h' = (b^2 - a^2) \sin\theta \cos\theta / h$. Let $a \ne b$. From $(a^2 - b^2)\cos^2\theta = D - b^2$ and $(a^2 - b^2)\sin^2\theta = a^2 - D$,
$$ h'^2 = \frac{(D - b^2)(a^2 - D)}{D} = -D + (a^2 + b^2) - \frac{a^2 b^2}{D} . $$
From $D = h^2$ we get $h h'' + h'^2 = \frac12 D'' = a^2 + b^2 - 2D$. So $h + h'' = a^2 b^2 / h^3 > 0$, and the hypothesis holds. We have $\int_0^{2\pi} D \, d\theta = \pi(a^2 + b^2)$. The substitution $t = \tan\theta$ on each quarter gives $\int_0^{2\pi} D^{-1} \, d\theta = 4 \int_0^\infty (a^2 + b^2 t^2)^{-1} \, dt = 2\pi/(ab)$. So $\int_0^{2\pi} h'^2 \, d\theta = \pi(a^2 + b^2) - 2\pi ab = \pi(a - b)^2$, and
$$ \frac12 \Big( \pi(a^2 + b^2) - \pi(a - b)^2 \Big) = \pi a b , $$
the area of the ellipse. For $a = b$ the formula gives $\pi a^2$ at once.
:::

::: solution exr:cbod-bounded-above
Let $f \le M$ on $\mathbb{R}^n$, and let $x, y \in \mathbb{R}^n$. Put $g(t) = f(x + t(y - x))$, a convex function on $\mathbb{R}$. For $t > 1$ we have $1 = (1 - 1/t) \cdot 0 + (1/t) \cdot t$, so $g(1) \le (1 - 1/t) g(0) + (1/t) g(t)$. This gives
$$ g(t) \ge g(0) + t \big( g(1) - g(0) \big) . $$
If $g(1) > g(0)$, the right side tends to $\infty$, against $g \le M$. So $f(y) = g(1) \le g(0) = f(x)$. We exchange $x$ and $y$ and get $f(x) = f(y)$.
:::

::: solution exr:cbod-c1
First, at a point $x \in V$ the only subgradient is $\nabla f(x)$. By @thm:cbod-subgradient a subgradient $a$ exists, and $\langle a, v \rangle \le f'(x; v) = \langle \nabla f(x), v \rangle$ for all $v$. With $-v$ in place of $v$ we get equality, so $a = \nabla f(x)$.

Let $x_j \to x$ in $V$. By @thm:cbod-lipschitz, $f$ is Lipschitz with a constant $L$ on a ball $B(x, 2r) \subseteq V$. For $x_j \in B(x, r)$ and small $t > 0$ we have $|f(x_j + tv) - f(x_j)| \le L t |v|$, so $|\nabla f(x_j)| \le L$. Let $g$ be the limit of a subsequence of $\nabla f(x_j)$. For each $y \in U$,
$$ f(y) \ge f(x_j) + \langle \nabla f(x_j), y - x_j \rangle , $$
and $f$ is continuous, so $f(y) \ge f(x) + \langle g, y - x \rangle$ in the limit. So $g$ is a subgradient at $x$, and $g = \nabla f(x)$. Each subsequence of the bounded sequence $\nabla f(x_j)$ has a further subsequence with the limit $\nabla f(x)$. So $\nabla f(x_j) \to \nabla f(x)$.
:::

::: solution exr:cbod-square-summand
If $M = Q + K$, then $F(M, e_1) = F(Q, e_1) + F(K, e_1)$ by @cor:cbod-face-sum. The first set is the segment $\{1\} \times [0, 1]$, so $F(M, e_1)$ is a segment of length at least $1$. The same holds for $-e_1$ and $\pm e_2$.

Conversely, let the four faces be segments of length at least $1$. We remove the segment $[0, e_1]$ first. Let $x_2$ run over the interval $[\alpha, \beta]$ of the second coordinates of $M$, and let $\ell(x_2)$ be the length of the chord $M \cap \{y : y_2 = x_2\}$. The function $\ell$ is concave, since $M$ is convex, and $\ell(\alpha)$ and $\ell(\beta)$ are the lengths of $F(M, -e_2)$ and $F(M, e_2)$. So $\ell \ge 1$ on $[\alpha, \beta]$.

Let $K_1 = M \cap (M - e_1)$, the set of points $x$ with $x \in M$ and $x + e_1 \in M$. It is a convex body. Since $M$ is convex, $K_1 + [0, e_1] \subseteq M$. Conversely, let $y \in M$ lie on the chord from $(p, y_2)$ to $(q, y_2)$, with $q - p \ge 1$. Put $s = (y_1 - p)/(q - p)$, $x = (p + s(q - p - 1), y_2)$ and $t = s$. Then $x$ and $x + e_1$ lie on the chord, and $y = x + t e_1$. So $M = K_1 + [0, e_1]$.

By @cor:cbod-face-sum, $F(M, \pm e_1) = F(K_1, \pm e_1) + F([0, e_1], \pm e_1)$, and the last set is one point. So the faces $F(K_1, \pm e_1)$ are translates of $F(M, \pm e_1)$, and they are segments of length at least $1$. The same argument with the coordinates exchanged gives $K_1 = K + [0, e_2]$ for a convex body $K$. Then $M = K + [0, e_2] + [0, e_1] = K + Q$.
:::

::: solution exr:cbod-farthest
The point $x$ has the distance $t$ from $c_t$, so a farthest point $y_t$ has $|y_t - c_t|^2 \ge t^2$. It exists, since $K$ is compact. Also
$$ |y - c_t|^2 = |y - x + tu|^2 = |y - x|^2 + 2t \langle y - x, u \rangle + t^2 . $$
So $2t \langle y_t - x, u \rangle \ge -|y_t - x|^2 \ge -D^2$, and $\langle y_t, u \rangle \ge \langle x, u \rangle - D^2/(2t) = h_K(u) - D^2/(2t)$.

Let $y$ be the limit of a subsequence of $y_t$ as $t \to \infty$. Then $y \in K$ and $\langle y, u \rangle \ge h_K(u)$, so $y \in F(K, u) = \{x\}$. Each subsequence has a further subsequence with the limit $x$, so $y_t \to x$.

Let $A \subseteq K$ be the set of points of $K$ that are farthest from some point of $\mathbb{R}^n$. Each exposed point is a limit of points of $A$, so $\operatorname{exp} K \subseteq \overline{A}$. By @thm:cbod-straszewicz, $K = \operatorname{conv}(\overline{\operatorname{exp} K}) \subseteq \operatorname{conv} \overline{A} \subseteq K$. So $K = \operatorname{conv} \overline{A}$.
:::

::: solution exr:cbod-reuleaux-polygons
Let $v_j = R \, u(2\pi j/N)$ with indices modulo $N$. Then $|v_i - v_j| = 2R \sin(\pi d/N)$, where $d \in \{0, \dots, N\}$ is $|i - j|$ modulo $N$. The largest value of $\sin(\pi d/N)$ is at $d = m$ and $d = m + 1$. So $|v_0 - v_m| = 1$ gives $R = 1/(2\sin(m\pi/N))$, and the polygon has the diameter $1$. The corner opposite the side $[v_k, v_{k+1}]$ is $o_k = v_{k+m+1}$, and $|o_k - v_k| = |o_k - v_{k+1}| = 1$. Let $a_k$ be the short arc of radius $1$ about $o_k$ from $v_k$ to $v_{k+1}$. Let
$$ K = \bigcap_{j} B(v_j, 1) . $$

1. The arcs lie in $K$. Each corner has the distance at most $1$ from each $v_j$. By @lem:cbod-short-arc with $x = v_j$ and $w = 1$, each arc lies in $B(v_j, 1)$.
2. The widths. Let $y \in a_k$ and $u = y - o_k$. Since $K \subseteq B(o_k, 1)$ and $y \in K$, we get $h_K(u) = \langle o_k, u \rangle + 1$. For $x \in K$, the inequality $|x - v_k|^2 \le 1 = |o_k - v_k|^2$ gives $\langle x - o_k, o_k - v_k \rangle \le -|x - o_k|^2/2$, and the same holds for $v_{k+1}$. The vector $-u = o_k - y$ is a combination $\lambda(o_k - v_k) + \mu(o_k - v_{k+1})$ with $\lambda, \mu \ge 0$ and $\lambda + \mu > 0$, since $y$ lies on the short arc. So $\langle x - o_k, -u \rangle \le 0$, and $o_k \in K$ gives $h_K(-u) = -\langle o_k, u \rangle$. Hence $w_K(u) = 1$.
3. All directions. The chord from the point $R u(\alpha)$ to $R u(\beta)$ has the direction of $u((\alpha + \beta)/2 - \pi/2)$ if $\sin((\beta - \alpha)/2) < 0$. So the vectors $v_k - o_k$ and $v_{k+1} - o_k$ have the directions $\pi(2k + m + 1)/N - \pi/2$ and $\pi(2k + m + 2)/N - \pi/2$. The directions $u$ of step 2 fill the arc $I_k$ of the circle between them. The numbers $2k + m + 1$, $k = 0, \dots, N - 1$, are the $N$ numbers of one parity modulo $2N$. The arcs $-I_k$ add $N$ to these numbers, and $N$ is odd. So the arcs $\pm I_k$ cover the circle, and $K$ has constant width $1$.
4. The arcs bound $K$. Each point of $a_k$ is $o_k + u$ with $h_K(u)$ attained there, so it lies on $\partial K$. Conversely, each boundary point lies in a face $F(K, u)$ by @thm:cvxh-support. If $u \in I_k$, then $F(K, u) = \{o_k + u\} \subseteq a_k$, since $K \subseteq B(o_k, 1)$. If $-u \in I_k$ and $x \in F(K, u)$, then step 2 gives $0 = \langle x - o_k, u \rangle \le -(\lambda + \mu)|x - o_k|^2/2$, so $F(K, u) = \{o_k\}$, a corner.
5. The area. $K$ is the union of the polygon and of $N$ caps, each between a side $[v_k, v_{k+1}]$ and the arc $a_k$. The polygon is $N$ triangles with the angle $2\pi/N$ at $0$, with the area $\frac{N}{2} R^2 \sin(2\pi/N)$. The side $[v_k, v_{k+1}]$ has the central angle $2\pi/N$, so it has the angle $\pi/N$ at $o_k$. A cap is a sector of radius $1$ and angle $\pi/N$ minus a triangle, with the area $\frac12(\pi/N - \sin(\pi/N))$. This gives $A_N$.

The values are $A_3 = 0.704771$, $A_5 = 0.758497$, $A_7 = 0.771944$ and $A_9 = 0.777325$. The value $A_3$ is @eq:cbod-reuleaux-area. As $N \to \infty$, $m\pi/N = \pi/2 - \pi/(2N)$ gives $R = 1/(2\cos(\pi/(2N))) \to 1/2$. The polygon area tends to $\pi R^2 \to \pi/4$, and $\frac{N}{2}(\pi/N - \sin(\pi/N)) \le \frac{N}{2} \cdot \frac{(\pi/N)^3}{6} \to 0$. So $A_N \to \pi/4 \approx 0.785398$, the area of the disc of diameter $1$.
:::

::: solution exr:cbod-shapley-folkman
Let $x = y_1 + \dots + y_m$ with $y_i \in \operatorname{conv} A_i$. By @prop:cvxh-combinations, $y_i = \sum_j \lambda_{ij} a_{ij}$ with finitely many points $a_{ij} \in A_i$ and weights $\lambda_{ij} > 0$ of sum $1$ for each $i$. In $\mathbb{R}^{n + m}$ put $z_{ij} = (a_{ij}, e_i)$, where $e_i$ is the $i$-th unit vector of $\mathbb{R}^m$. Then
$$ (x, 1, \dots, 1) = \sum_{i, j} \lambda_{ij} z_{ij} $$
lies in the cone that the vectors $z_{ij}$ generate. By @cor:cvxh-caratheodory-cone it is $\sum_{i, j} \mu_{ij} z_{ij}$ with $\mu_{ij} \ge 0$, and at most $n + m$ of the numbers $\mu_{ij}$ are not $0$.

The last $m$ coordinates give $\sum_j \mu_{ij} = 1$ for each $i$. Put $x_i = \sum_j \mu_{ij} a_{ij} \in \operatorname{conv} A_i$. The first $n$ coordinates give $x_1 + \dots + x_m = x$. Each $i$ has at least one $j$ with $\mu_{ij} > 0$. So at most $n$ indices $i$ have two or more numbers $\mu_{ij} \ne 0$. For each other index, one $\mu_{ij}$ is $1$ and $x_i = a_{ij} \in A_i$. The proof uses no result of @sec:cbod-width.

Let $m = n$, $A_i = \{0, e_i\} \subseteq \mathbb{R}^n$ and $x = \frac12 (e_1 + \dots + e_n)$. Then $x$ lies in $\operatorname{conv} A_1 + \dots + \operatorname{conv} A_n$. Each sum $x = x_1 + \dots + x_n$ with $x_i \in [0, e_i]$ has $x_i = t_i e_i$, so $t_i = 1/2$ and $x_i \notin A_i$ for all $n$ indices. So $n - 1$ exceptional indices are not enough.
:::

::: solution exr:cbod-perimeter-width
Since $h_K(\theta + \pi) = h_K(-u(\theta))$, @eq:cbod-perimeter gives
$$ \operatorname{per}(K) = \int_0^{\pi} \big( h_K(\theta) + h_K(\theta + \pi) \big) \, d\theta = \int_0^\pi w_K(u(\theta)) \, d\theta \ge \pi \min_u w_K(u) . $$
The function $w_K - \min w_K$ is continuous and nonnegative, so equality holds only if it is $0$ on $[0, \pi]$, and then on the whole circle, since $w_K(-u) = w_K(u)$. So equality holds exactly for bodies of constant width.

Let a disc of radius $r$ and the ellipse $x_1^2/a^2 + x_2^2/b^2 \le 1$ have the same perimeter $2\pi r$ and the same least width $2r$. Then the ellipse has equality, so it has constant width. By @exr:cbod-ellipse-width this gives $a = b$, and the least width gives $a = r$. So the ellipse is the disc $B(0, r)$, a translate of the given disc.
:::

::: solution exr:cbod-blaschke-lebesgue
The exercise is the Blaschke-Lebesgue theorem. This is an outline and not a full proof. The facts of steps 4 and 5 are taken from the paper [@harrell2002], which proves them.

1. The radius of curvature. Let $K$ have constant width $1$, with $h = h_K(\theta)$. Where $h$ has two derivatives, put $\rho = h + h''$. From $h(\theta) + h(\theta + \pi) = 1$ we get $\rho(\theta) + \rho(\theta + \pi) = 1$, and convexity gives $\rho \ge 0$. So $0 \le \rho \le 1$. The paper works with $\rho$ as a function in $L^2$ of the circle, so it does not need a smooth body.
2. The area formula. The formula $\operatorname{vol}(K) = \frac12 \int_0^{2\pi} (h^2 - h'^2) \, d\theta$ of @exr:cbod-area-h holds for each plane body $K$, with $h'$ defined almost everywhere. By @thm:cbod-smooth-approximation there are bodies $K_j \to K$ of class $C^\infty_+$, and their support functions $h_j$ satisfy the formula. Then $h_j \to h$ uniformly, and $\operatorname{vol}(K_j) \to \operatorname{vol}(K)$ by @prop:cbod-volume. By @cor:cbod-gradient, for almost all $\theta$ the set $F(K, u(\theta))$ is one point $x(\theta)$, and $h'(\theta) = \langle x(\theta), u^\perp(\theta) \rangle$. Let $x_j(\theta)$ be the point of $F(K_j, u(\theta))$. These points lie in one ball. The limit $y$ of a subsequence lies in $K$, and $\langle y, u(\theta) \rangle = \lim_j h_j(\theta) = h(\theta)$, so $y = x(\theta)$. So $x_j(\theta) \to x(\theta)$ and $h_j'(\theta) \to h'(\theta)$. All these functions have one bound, so @thm:mct-dominated gives the formula for $K$.
3. The area is concave. Translate $K$ so that $\int_0^{2\pi} h \cos\theta \, d\theta = \int_0^{2\pi} h \sin\theta \, d\theta = 0$. Write $h = \frac12 + q$. Then $q(\theta + \pi) = -q(\theta)$, so the Fourier series of $q$ has only odd frequencies $k$, and the translation removes $k = 1$. By step 2, $\operatorname{vol}(K) = \frac{\pi}{4} + \frac12 \int_0^{2\pi} (q^2 - q'^2) \, d\theta$. Each frequency $k \ge 3$ adds a negative multiple of $k^2 - 1$ times the square of its coefficient. So the area is a concave quadratic function of $q$, and the disc, with $q = 0$, has the largest area $\pi/4$.
4. A minimizer is extreme. A body of least area exists by @ex:cbod-least-constant-width. A continuous concave function on a compact convex set takes its least value at some extreme point, and this suggests the form of $\rho$. A first variation of $\rho$ shows more: at a minimizer, $\rho = 0$ almost everywhere where $q > 0$, and $\rho = 1$ almost everywhere where $q < 0$.
5. The shape. On an interval with $\rho = 0$ the equation $q'' + q = -\frac12$ holds. With the largest value $M > 0$ of $q$ at $\theta = 0$, this gives $q = (M + \frac12) \cos\theta - \frac12$ until $q = 0$. There $q$ changes sign, and on the next interval $q'' + q = \frac12$ holds. The pieces repeat, and the period and the rule $q(\theta + \pi) = -q(\theta)$ leave only the regular Reuleaux polygons with an odd number of sides.
6. The comparison. Let $N$ be odd and $\alpha = \pi/(2N)$. In @exr:cbod-reuleaux-polygons we have $R = 1/(2\cos\alpha)$, so $R^2 \sin 4\alpha = \sin 4\alpha / (4\cos^2\alpha) = \tan\alpha \cos 2\alpha$. With $\sin 2\alpha - \tan\alpha \cos 2\alpha = \tan\alpha$ the area is $A_N = \frac{N}{2}(2\alpha - \tan\alpha) = \frac{\pi}{2} - \frac{\pi}{4} \cdot \frac{\tan\alpha}{\alpha}$. The function $(\tan\alpha)/\alpha$ increases on $(0, \pi/2)$, so $A_N$ increases with $N$, and the triangle has the least area.

The paper also gets uniqueness: up to a rotation and a translation, the Reuleaux triangle is the only body of constant width $1$ with the area $(\pi - \sqrt{3})/2$.
:::

## Check yourself

::: answer chk:cbod-opening

1. The three arcs have the radius $1$ and the angle $\pi/3$, so the perimeter is $3 \cdot \pi/3 = \pi$. The disc of diameter $1$ has the perimeter $\pi$ as well.
2. For a unit vector $u$, $h_{B(0, 1/2)}(u) = 1/2$ and $h_{B(c, 1/2)}(u) = \langle c, u \rangle + 1/2$.
3. The width is $1$ in the direction of a side and $\sqrt{2}$ in the direction of a diagonal.
:::

::: answer chk:cbod-functions

1. On $[-2, 2]$ we have $|f'(x)| = 4|x|^3 \le 32$, so $32$ is a Lipschitz constant. On $\mathbb{R}$ the quotient $(f(x) - f(0))/x = x^3$ is not bounded, so $f$ is not Lipschitz there.
2. Near $x = (0, 1)$ we have $f(x + tv) = |t v_1| + 1 + t v_2$ for small $t > 0$, so $f'(x; v) = |v_1| + v_2$. The subgradients are the vectors $a$ with $\langle a, v \rangle \le |v_1| + v_2$ for all $v$. This holds exactly for $a = (a_1, 1)$ with $|a_1| \le 1$.
3. The function has no derivative on the two axes $\{x_1 = 0\}$ and $\{x_2 = 0\}$. A line in $\mathbb{R}^2$ has the measure $0$, so the union is a null set.
4. The function is positively homogeneous, but $p(e_2) + p(-e_2) = -2 < 0 = p(0)$. So $p(v + w) \le p(v) + p(w)$ fails for $v = e_2$ and $w = -e_2$.
:::

::: answer chk:cbod-support

1. $h_C(u) = |u_1| + |u_2| = 3/5 + 4/5 = 7/5$.
2. It is the rectangle $[-1, 1] \times [-2, 2]$, the sum of the segments $[-1, 1] \times \{0\}$ and $\{0\} \times [-2, 2]$.
3. In the direction $e_1$ the width is $h(e_1) + h(-e_1) = 1 + 1 = 2$. In the direction $e_2$ it is $h(e_2) + h(-e_2) = 1 + 0 = 1$.
:::

::: answer chk:cbod-metric

1. On $S^0 = \{1, -1\}$ the support functions are $h_{[0, 1]}(1) = 1$, $h_{[0, 1]}(-1) = 0$, $h_{[0, 2]}(1) = 2$ and $h_{[0, 2]}(-1) = 0$. So the distance is $1$.
2. $h_{K + M} - h_{L + M} = h_K - h_L$ by @prop:cbod-support-rules, and @eq:cbod-metric gives the claim.
3. Yes. $h_K(u) = |u_1|$ and $h_{L_t}(u) = |u_1 + t u_2|$, so the difference is at most $|t| |u_2| \le |t|$ in absolute value, and it is $|t|$ at $u = e_2$.
:::

::: answer chk:cbod-selection

1. No. The intervals have $d_H([0, j], [0, k]) = |j - k| \ge 1$ for $j \ne k$, so no subsequence is a Cauchy sequence. The intervals do not lie in one ball, so @thm:cbod-blaschke does not apply.
2. Each $h_j$ is sublinear, and the two conditions of @def:cbod-sublinear pass to pointwise limits. So $h$ is sublinear, and @thm:cbod-support makes it a support function.
3. The limit triangle $T$ holds $K$, and $K$ holds the disc $B(z, \rho)$. So the area of $T$ is at least $\pi\rho^2 > 0$.
:::

::: answer chk:cbod-approximation

1. We need $1 - \cos(\pi/m) < 0.01$, that is $\pi/m < \arccos(0.99) \approx 0.141539$, or $m > 22.196$. So $m \ge 23$. The value for $m = 22$ is $0.010179$, and for $m = 23$ it is $0.009314$.
2. For $K = B$ we get $Th(x) = \int |x + |x| z| \, \varphi(|z|) \, dz = c|x|$, with $c = \int |e + z| \, \varphi(|z|) \, dz > 0$. The number $c$ is the same for each unit vector $e$, since $\varphi(|z|)$ does not change under rotations. The function $c|x|$ has no derivative at $0$. In general a positively homogeneous function with a derivative at $0$ is linear, so only the support function of a point is smooth at $0$.
3. The support function of the segment is $h(x) = |x_1|$. It has no derivative at the points $(0, x_2)$, so it is not of class $C^\infty$ on $\mathbb{R}^2 \setminus \{0\}$.
:::

::: answer chk:cbod-faces

1. $F(C, (1, 0))$ is the side $\{1\} \times [-1, 1]$, and $F(C, (1, 1))$ is the corner $(1, 1)$.
2. Yes. For $u = (1, -1)$ each $y \in D^+$ has $y_1 - y_2 \le 1$, since $y_1 \le 1$ and $y_2 \ge 0$. Equality needs $y_1 = 1$ and $y_2 = 0$. So $F(D^+, u) = \{(1, 0)\}$.
3. $\nabla h_B(u) = u/|u|$, and $F(B, u) = \{u/|u|\}$, as @cor:cbod-gradient says.
:::

::: answer chk:cbod-width

1. By @cor:cbod-barbier the perimeter is $2\pi$. The body $K - K$ is $2B$, the disc of radius $2$ about $0$.
2. No. The point $(1/2, -1/10)$ has the distances $\sqrt{0.26}$ from $(0, 0)$ and $(1, 0)$ and $\sqrt{1.46}$ from $(0, 1)$ and $(1, 1)$. These are less than $\sqrt{2}$, so the square with this point has the diameter $\sqrt{2}$.
3. $h_K(\theta) = \max(\cos\theta, 0) + \max(\sin\theta, 0)$, and each term has the integral $2$ over $[0, 2\pi]$. So the integral is $4$, the perimeter of the square, as @eq:cbod-perimeter says.
:::
