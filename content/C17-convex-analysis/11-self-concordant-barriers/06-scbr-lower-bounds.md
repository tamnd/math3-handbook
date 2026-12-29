---
title: How small can the parameter be?
---

The cube $(0, 1)^n$ has the barrier $-\sum_i (\log x_i + \log(1 - x_i))$. By the sum rule it is a $2n$-barrier, and its parameter is $n$ (@exr:scbr-box). Is there a barrier for the cube with a parameter that does not grow with $n$, as for the Lorentz cone? The answer is no, and the reason is local: near a vertex the cube looks like the orthant $\mathbb{R}^n_+$.

::: proposition prop:scbr-lower-bound (Lower bounds for the parameter) {lean="none: Mathlib has no self-concordant barriers"}
Let $\phi$ be a $\nu$-barrier on $Q \ne \mathbb{R}^n$.

1. $\nu \ge 1$.
2. Let $\bar x \in \partial Q$, let $p_1, \dots, p_k \in \mathbb{R}^n$ and $\delta > 0$. Suppose that for all $t \in (0, \delta]^k$: (a) $\bar x + \sum_j t_j p_j \in Q$, and (b) $\bar x + \sum_{j \ne i} t_j p_j \notin Q$ for each $i$. Then $\nu \ge k$.
:::

::: proof
Part 1. Take $x \in Q$ and a direction $h$ with $x + Th \in \partial Q$ for some $T > 0$ and $x + th \in Q$ for $0 \le t < T$. Let $g(t) = \langle \phi'(x + th), h \rangle$. Semiboundedness (@prop:scbr-semiboundedness) at $x + th$ toward $x + Th$ gives $(T - t) g(t) \le \nu$. Since $x + Th \notin Q$, @thm:scbr-dikin gives $\lVert (T - t) h \rVert_{x + th} \ge 1$, so $g'(t) = \lVert h \rVert_{x + th}^2 \ge (T - t)^{-2}$. Hence $g(t) \ge g(0) + \frac{1}{T - t} - \frac1T$, and
$$ \nu \ge (T - t) g(t) \ge (T - t) \Big( g(0) - \frac1T \Big) + 1 \to 1 \qquad (t \to T) . $$

Part 2. Fix $i$, let $0 < \varepsilon < \delta/2$, $z = \bar x + \varepsilon \sum_j p_j$ and $S = \delta - \varepsilon$. By (a), $z + t p_i \in Q$ for $0 \le t \le S$. By (b), the point $(z + tp_i) - (\varepsilon + t) p_i = \bar x + \varepsilon \sum_{j \ne i} p_j$ is not in $Q$ (@fig:scbr-corner). So @thm:scbr-dikin gives $\lVert p_i \rVert_{z + tp_i}^2 \ge (\varepsilon + t)^{-2}$. Let $f(t) = \langle \phi'(z + tp_i), p_i \rangle$. Then $f' \ge (\varepsilon + t)^{-2}$, and $(S - t) f(t) \le \nu$ by semiboundedness toward $z + S p_i$. So
$$ \frac{\nu}{S - t} \ge f(t) \ge f(0) + \frac1\varepsilon - \frac{1}{\varepsilon + t} , \qquad\text{hence}\qquad -\varepsilon f(0) \ge 1 - \frac{\varepsilon}{\varepsilon + t} - \frac{\varepsilon \nu}{S - t} . $$
Take $t = \sqrt\varepsilon$. The right side tends to $1$ as $\varepsilon \to 0$. So $\langle \phi'(z), -\varepsilon p_i \rangle \ge 1 - \eta(\varepsilon)$ with $\eta(\varepsilon) \to 0$, for each $i$. Now $\bar x - z = -\varepsilon \sum_i p_i$, and semiboundedness at $z$ toward $\bar x$ gives
$$ \nu \ge \langle \phi'(z), \bar x - z \rangle = \sum_{i=1}^k \langle \phi'(z), -\varepsilon p_i \rangle \ge k \big( 1 - \eta(\varepsilon) \big) . $$
Let $\varepsilon \to 0$.
:::

::: figure fig:scbr-corner {fig=c17-scbr-corner width=0.6}
The proof of part 2 for $k = 2$ at the corner of a square. From $z = \bar x + \varepsilon (p_1 + p_2)$ the segment in the direction $p_1$ starts at the local distance $\ge 1$ from the outside point $\bar x + \varepsilon p_2$. The slope $-\varepsilon \langle \phi'(z), p_1 \rangle$ is nearly $1$, and the same holds for $p_2$.
:::

The case $Q = \mathbb{R}^n$ is excluded for a good reason. A barrier on $\mathbb{R}^n$ has $\langle \phi'(x), y - x \rangle \le \nu$ for all $y \in \mathbb{R}^n$, so $\phi'(x) = 0$ and $\phi$ is constant. Its parameter is $0$.

::: example ex:scbr-optimal (Barriers with the best parameter)
1. The orthant: at $\bar x = 0$ take $p_i = e_i$ and any $\delta$. A point $\sum_j t_j e_j$ with all $t_j > 0$ is in the open orthant, and one with $t_i = 0$ is not. So $\nu \ge n$, and $-\sum_i \log x_i$ is best.
2. The cube $(0, 1)^n$: the same vectors at the vertex $0$ with $\delta = \frac12$. So $\nu \ge n$. The barrier $-\sum_i (\log x_i + \log(1 - x_i))$ has the parameter $n$ (@exr:scbr-box), so it is best.
3. $\mathbb{S}^n_+$: at $0$ take $p_i = E_{ii}$. A diagonal matrix is positive definite exactly when all diagonal entries are positive. So $\nu \ge n$, and $-\log \det$ is best.
4. $\mathbb{L}^{n+1}$: at $0$ take $p_1 = (e_1, 1)$ and $p_2 = (-e_1, 1)$. Then $t_1 p_1 + t_2 p_2 = ((t_1 - t_2) e_1, t_1 + t_2)$, and $\lvert t_1 - t_2 \rvert < t_1 + t_2$ when both are positive. With $t_2 = 0$ the point $(t_1 e_1, t_1)$ is on the boundary. So $\nu \ge 2$, and $-\log(t^2 - \lVert x \rVert^2)$ is best in each dimension. There is no corner of order $3$. For three vectors (a) and (b) put $\bar x + t_1 p_1 + t_2 p_2$ in $\partial \mathbb{L}^{n+1}$ for all small $t_1, t_2 > 0$, and likewise for the other pairs. But each segment in $\partial \mathbb{L}^{n+1}$ lies on a ray from $0$. So $\bar x$, $p_1$, $p_2$ and $p_3$ lie on the line through one such ray. This line misses the interior of the cone, and (a) fails.
:::

::: example ex:scbr-smooth-boundary (Where the bound is weak)
The open disk $D = \{ \lVert x \rVert < 1 \}$ in $\mathbb{R}^2$ has no corner of order $2$. Let $\lVert \bar x \rVert = 1$. Since $\lVert \bar x + v \rVert^2 = 1 + 2 \langle \bar x, v \rangle + \lVert v \rVert^2$, condition (b) for small $t_1$ forces $\langle \bar x, p_1 \rangle \ge 0$, and likewise $\langle \bar x, p_2 \rangle \ge 0$. But (a) at $t_1 = t_2$ forces $\langle \bar x, p_1 + p_2 \rangle < 0$. So part 2 gives nothing, part 1 gives $\nu \ge 1$, and $-\log(1 - \lVert x \rVert^2)$ reaches it (@exr:scbr-ball).

Without the condition (b) part 2 fails. At $\bar x = (1, 0)$ the vectors $p_1 = (-1, 1)$ and $p_2 = (-1, -1)$ satisfy (a) for small $\delta$, but $\nu = 1 < 2$. Here (b) fails, since $\bar x + t_1 p_1$ lies in $D$ for $0 < t_1 < 1$.
:::

How do we find barriers for more complicated sets? @prop:scbr-barrier-rules handles intersections and preimages under affine maps. Many sets in practice are shadows, that is, images $\{ x : (x, u) \in P \text{ for some } u \}$ of a set $P$ with a known barrier. The rules of @sec:scbr-parameter give no barrier for an image. @sec:scbr-entropic gives a barrier for every closed convex set with interior points and without lines, with $\nu \le n + 1$. It is an integral and not a formula.

::: check chk:scbr-lower-bounds
1. Which corner of order $k$ does the triangle $x_1, x_2 > 0$, $x_1 + x_2 < 1$ have, and what lower bound for $\nu$ follows?
2. Give a $1$-barrier for the half-plane $x_1 > 0$ in $\mathbb{R}^2$. Why does part 2 not give $\nu \ge 2$ there?
3. In the proof of part 2, why do we need $t = \sqrt\varepsilon$ and not $t = \varepsilon$?
:::
