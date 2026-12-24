---
title: Orientable hypersurfaces
---

The sphere and the torus in $\mathbb{R}^3$ have an outward unit normal, and each closed surface that we can build in space seems to have one. The Möbius band of N2 has no continuous normal, but it has an edge. This section proves that each compact hypersurface of $\mathbb{R}^n$ without boundary is orientable, and that it cuts $\mathbb{R}^n$ into an inside and an outside. The tool is the count modulo $2$ of Chapter 4.

## Normal fields

A hypersurface of $\mathbb{R}^n$ is an embedded submanifold $M$ of dimension $n - 1$ (@def:sie-embedded-submanifold). At each $p \in M$ the normal line $(T_pM)^\perp$ has two unit vectors. A unit vector $\nu$ normal to $T_pM$ orients $T_pM$: a basis $(v_1, \dots, v_{n-1})$ is positive if $(\nu, v_1, \dots, v_{n-1})$ is a positive basis of $\mathbb{R}^n$. The two unit normals give the two orientations of $T_pM$.

::: proposition prop:stk-level-set-orientable (Normal fields and level sets) {lean="none: this library has orientations and volume forms, but not this result"}
1. A hypersurface $M \subseteq \mathbb{R}^n$ with a continuous unit normal field $N$ is orientable, and $\mu = (i_N \, dx^1 \wedge \dots \wedge dx^n)|_M$ is a positive volume form if $N$ is smooth.
2. If $c$ is a regular value of a smooth function $f \colon U \to \mathbb{R}$ on an open set $U \subseteq \mathbb{R}^n$, then the level set $f^{-1}(c)$ is orientable, with the normal $N = \nabla f / |\nabla f|$.
:::

::: proof
1. Near each point, a slice chart (@thm:sie-slice-chart) gives a chart of $M$ with a connected domain. On it $\det(N, \partial_1, \dots, \partial_{n-1})$ is continuous and never $0$, so it has one sign, and the chart is positive or negative. So the pointwise orientation of $N$ is continuous. The form $\mu$ takes the value $\det(N, v_1, \dots, v_{n-1})$ on a basis of $T_pM$, which is positive on positive bases.
2. The level set is a hypersurface (@thm:sie-regular-level-set) with the tangent spaces $\ker df_p = (\nabla f(p))^\perp$. So $N$ is a smooth unit normal field, and part 1 applies.
:::

The sphere $S^{n-1} = f^{-1}(1)$ for $f(x) = |x|^2$ gets $N(p) = p$, the outward orientation. The torus of revolution is the level set $(\sqrt{x^2 + y^2} - R)^2 + z^2 = r^2$, a regular level set for $0 < r < R$ on the open set off the $z$ axis, so it is orientable.

## The count modulo 2

For a compact hypersurface $M \subseteq \mathbb{R}^n$, $n \ge 2$, and a point $x \notin M$, let
$$ u_x \colon M \to S^{n-1}, \qquad u_x(q) = \frac{q - x}{|q - x|} , \qquad W(x) = \deg_2 u_x \in \{0, 1\} . $$ {#eq:stk-winding}
The value $W(x)$ is the degree modulo $2$ of @def:pou-mod2-degree, defined since $M$ is compact and $S^{n-1}$ is connected, of the same dimension. A point $q$ lies in $u_x^{-1}(y)$ when it lies on the ray from $x$ in the direction $y$. The map $du_x$ is onto at $q$ exactly when $y \notin T_qM$, that is, when the ray crosses $M$ transversally at $q$. So for a regular value $y$, $W(x)$ is the parity of the number of points where the ray from $x$ in the direction $y$ meets $M$. @fig:stk-hypersurface shows a ray that crosses a surface three times.

::: figure fig:stk-hypersurface {fig=g4-stk-hypersurface width=1.0}
The count modulo $2$. (a) A compact surface in $\mathbb{R}^3$, shaped like a bean, with a point $x$ inside it and a ray from $x$ that crosses it three times, so $W(x) = 1$. (b) A plane section: a ray from an outside point crosses the curve twice, and a ray from an inside point crosses it once or three times.
:::

::: lemma lem:stk-crossing (The count changes across $M$) {lean="none: the proof is long and is left to a later pass"}
Let $M \subseteq \mathbb{R}^n$ be a compact hypersurface, $n \ge 2$.

1. $W$ is constant on each component of $\mathbb{R}^n \setminus M$, and $W(x) = 0$ when $|x|$ is large.
2. There is $s_0 > 0$ such that, for each $p \in M$, each unit normal $\nu$ at $p$ and $0 < |t| \le s_0$, the point $p + t\nu$ is not on $M$.
3. For each $p \in M$ and each unit normal $\nu$ at $p$, $W(p + s\nu) \ne W(p - s\nu)$ for $0 < s \le s_0$.
:::

::: proof
1. If $x$ and $x'$ lie in a ball that does not meet $M$, then $H(q, t) = u_{(1 - t)x + tx'}(q)$ is a smooth homotopy from $u_x$ to $u_{x'}$, so $W(x) = W(x')$ by @thm:pou-mod2-degree. So $W$ is locally constant, and constant on components. If $M$ lies in the ball of radius $R$ and $|x| > R$, then $u_x$ misses $x/|x|$, since the ray from $x$ in this direction stays outside the ball. This value is regular with no preimage, so $W(x) = 0$.

Near a point $p \in M$, rotate and translate so that $p = 0$ and $T_pM = \mathbb{R}^{n-1} \times \{0\}$. By @thm:sie-slice-chart and the [[implicit-function|implicit function theorem]] (@thm:implicit-function), there is $\delta > 0$ such that, in the cylinder $C = \{|x'| < \delta, |x_n| < \delta\}$, $M$ is the graph of a smooth $h$ with $h(0) = 0$, $|h| < \delta/4$ and $|\nabla h| < 1/4$.

2. Suppose not. Then there are points $q_k \ne q_k'$ of $M$ with $q_k' - q_k = t_k \nu_k$, $\nu_k$ a unit normal at $q_k$ and $t_k \to 0$. By compactness we may assume $q_k \to p$ and $\nu_k \to \nu$, a unit normal at $p$. In the cylinder at $p$, a chord between two points of the graph has $|\Delta x_n| \le |\Delta x'|/4$, so its direction stays away from $\pm\nu = \pm e_n$. This contradicts $(q_k' - q_k)/|t_k| = \pm\nu_k \to \pm\nu$.

3. Take the cylinder at $p$ with $\nu = e_n$, and $x_\pm = \pm(\delta/2) e_n$. By @thm:pou-sard there is a regular value $y$ of $u_{x_+}$ with $|y - e_n| < 1/8$. Let $x_-' = x_+ - \delta y$ and $\sigma(t) = x_-' + ty$ for $0 \le t \le \delta$. Write $\sigma_{x'}(t)$ and $y'$ for the first $n - 1$ coordinates of $\sigma(t)$ and $y$. The function $g(t) = \sigma_n(t) - h(\sigma_{x'}(t))$ has $g(0) < 0 < g(\delta)$ and $g' = y_n - \nabla h \cdot y' > 0$. So $\sigma$ meets $M$ at exactly one point $q$, transversally. The ray from $x_-'$ in the direction $y$ is this segment followed by the ray from $x_+$. So $u_{x_-'}^{-1}(y) = u_{x_+}^{-1}(y) \cup \{q\}$, $y$ is a regular value of $u_{x_-'}$, and $W(x_-') \ne W(x_+)$. The segments from $x_+$ to $s e_n$ and from $x_-'$ through $x_-$ to $-s e_n$ stay above and below the graph in $C$, for $s \le \min(s_0, \delta/2)$. So $W(se_n) \ne W(-se_n)$ by part 1, and the points $p \pm s\nu$ for larger $s \le s_0$ are joined to these by segments that miss $M$, by part 2.
:::

## Compact hypersurfaces are orientable

::: theorem thm:stk-compact-hypersurface (Compact hypersurfaces are orientable) {lean="none: the proof is long and is left to a later pass"}
Each compact hypersurface $M$ of $\mathbb{R}^n$ without boundary is orientable.
:::

::: proof
It is enough to orient each component, so let $M$ be connected and suppose that it is not orientable. Fix $p \in M$ and a unit normal $\nu_0$ at $p$. Along a path $c \colon [0, 1] \to M$ from $p$, a unit normal can be continued in one way. Cut $[0, 1]$ into short pieces whose images lie in connected sets with a continuous unit normal field. On each piece choose the field that agrees with the previous piece at the common end. If the continued normal at $c(1)$ did not depend on the path, it would be a continuous unit normal field on $M$, which is orientable by @prop:stk-level-set-orientable. So some loop $c$ at $p$ carries $\nu_0$ to $\nu(1) = -\nu_0$.

Let $\sigma(t) = c(t) + s_0 \nu(t)$, with $s_0$ from @lem:stk-crossing. This is a path from $p + s_0 \nu_0$ to $p - s_0 \nu_0$, and it misses $M$ by part 2 of the lemma. So $W(p + s_0 \nu_0) = W(p - s_0 \nu_0)$ by part 1, which contradicts part 3.
:::

The idea of the proof, a path that leaves the hypersurface on one side and comes back on the other, is due to Samelson [@samelson1969]. Samelson proved it for each hypersurface that is a closed subset of $\mathbb{R}^n$; the chapter proves the compact case by his idea. It uses no integration and no topology beyond the degree modulo $2$. Since $\mathbb{R}P^2$ is compact and not orientable (@prop:stk-projective), it is not a hypersurface of $\mathbb{R}^3$, as Chapter 4 announced after the Whitney embedding theorem. The Klein bottle, the quotient of the plane by the maps $(t, v) \mapsto (t + 2\pi, -v)$ and $(t, v) \mapsto (t, v + 2\pi)$, contains the image of the strip $|v| < \pi/2$, an open Möbius band. So it is not orientable, and it is not a hypersurface of $\mathbb{R}^3$ either. The open Möbius band of N2 is a hypersurface of $\mathbb{R}^3$, but it is not compact.

## The Jordan-Brouwer separation theorem

The count $W$ also tells the inside of $M$ from the outside. This is the **Jordan-Brouwer separation theorem**.

::: theorem thm:stk-jordan-brouwer (The Jordan-Brouwer separation theorem) {lean="none: Mathlib has no Jordan-Brouwer separation theorem"}
Let $M$ be a compact connected hypersurface of $\mathbb{R}^n$ without boundary, $n \ge 2$. Then $\mathbb{R}^n \setminus M$ has exactly two components: a bounded one, the inside, where $W = 1$, and an unbounded one, the outside, where $W = 0$. The set $M$ is the boundary of each of them.
:::

::: proof
By @thm:stk-compact-hypersurface, $M$ has a continuous unit normal field $N$. The two sets $M_\pm = \{p \pm tN(p) : p \in M, \ 0 < t \le s_0\}$ are connected, as images of $M \times (0, s_0]$, and they miss $M$. So each lies in one component, and the two components are distinct, since $W$ differs on them by @lem:stk-crossing.

Let $U$ be any component. Its boundary lies in $M$, and it is not empty, since $U \ne \mathbb{R}^n$. Let $p$ be a boundary point of $U$. In the cylinder $C$ at $p$ of the proof of @lem:stk-crossing, the points above the graph and the points below it form two connected sets, which contain points of $M_+$ and of $M_-$. One of them meets $U$, so $U$ contains $M_+$ or $M_-$. So there are exactly two components. Each point of $M$ is a limit of points of $M_+$ and of $M_-$, so $M$ is the boundary of each. Outside a large ball, $\mathbb{R}^n$ minus the ball is connected and $W = 0$, so it lies in the component with $W = 0$, which is unbounded. The other component lies in the ball.
:::

Jordan stated and proved the case $n = 2$ in 1887 [@jordan1887], and Brouwer proved it for topological spheres in $\mathbb{R}^n$ in 1911 [@brouwer1911c]. For smooth hypersurfaces the proof above is enough. The value $W(x)$ is the parity of a crossing count, as in the test of a computer program that decides whether a point lies inside a closed polygon.

::: check chk:stk-hypersurfaces
1. Find a unit normal field of the hyperboloid $x^2 + y^2 - z^2 = 1$.
2. Let $M$ be the unit circle in $\mathbb{R}^2$ and $x = (0.5, 0)$. Count the points where the ray from $x$ in the direction $(0, 1)$ meets $M$, and find $W(x)$.
3. Why does the proof of @thm:stk-compact-hypersurface fail for the closed Möbius band in $\mathbb{R}^3$?
:::
