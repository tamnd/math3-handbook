---
title: Smooth affine plane curves
---

The surface of $\sqrt{z}$ was the set $w^2 = z$ in $\mathbb{C}^2$. Many more surfaces arise in the same way, as the zero sets of polynomials in two variables. This section shows that each connected component of such a zero set is a Riemann surface when there is no singular point, and studies the curves $y^2 = h(x)$.

## Curves without singular points

::: definition def:rsurf-affine-curve (Smooth affine plane curve)
Let $F \in \mathbb{C}[x, y]$ be a polynomial that is not constant, and let $C = \{ (x, y) \in \mathbb{C}^2 : F(x, y) = 0 \}$. A point of $C$ is singular if $F_x$ and $F_y$ both vanish there. The set $C$ is a **smooth affine plane curve** if it has no singular point, that is, if $F$, $F_x$ and $F_y$ have no common zero in $\mathbb{C}^2$.
:::

::: lean def:rsurf-affine-curve
:::

The parabola $y = x^2$ and the circle $x^2 + y^2 = 1$ are smooth. The curve $y^2 = x^3$ has a singular point at $(0, 0)$, a cusp, and $y^2 = x^2 (x + 1)$ has one at $(0, 0)$, a node. A curve is not empty: if $F$ has degree $m \ge 1$ in $y$, then for most values of $x$ the polynomial $F(x, y)$ has a root $y$. If $m = 0$, exchange $x$ and $y$.

::: theorem thm:rsurf-affine-curve (Components of smooth affine curves are Riemann surfaces) {lean="none: Mathlib has no complex manifold structure on a smooth affine plane curve, and its charts by the implicit function theorem are a long construction"}
Let $C$ be a smooth affine plane curve, given by $F$, and let $(a, b) \in C$.

1. If $F_y(a, b) \neq 0$, there are a disc $D$ about $a$, a neighbourhood $W$ of $(a, b)$ in $\mathbb{C}^2$ and a holomorphic $g \colon D \to \mathbb{C}$ such that $C \cap W$ is the graph of $g$, and $g' = -F_x / F_y$ on the graph. The map $(x, y) \mapsto x$ is a complex chart on $C \cap W$.
2. If $F_x(a, b) \neq 0$, the same holds with $x$ and $y$ exchanged.
3. The charts of parts 1 and 2 form a holomorphic atlas on $C$. With it each connected component of $C$ is a Riemann surface, on which $x$ and $y$ are holomorphic functions.
:::

::: proof
Part 1. Write $x = x_1 + i x_2$, $y = y_1 + i y_2$ and $F = u + i v$, so that $F$ becomes a smooth map $\mathbb{R}^4 \to \mathbb{R}^2$. By the Cauchy-Riemann equations in each variable, the derivative of $F$ in the variables $(y_1, y_2)$ is the matrix of multiplication by the complex number $F_y = \alpha + i \beta$,
$$ B = \begin{pmatrix} \alpha & -\beta \\ \beta & \alpha \end{pmatrix} , \qquad \det B = \alpha^2 + \beta^2 = |F_y|^2 . $$
In the same way the derivative $A$ in $(x_1, x_2)$ is multiplication by $F_x$. At $(a, b)$ the matrix $B$ is invertible. By @thm:implicit-function, there are open sets $D \ni a$ and $W \ni (a, b)$ and a smooth $g$ on $D$ with $C \cap W$ the graph of $g$, and $Dg = -B^{-1} A$. This is multiplication by $-F_x/F_y$, a complex-linear map. A smooth map whose derivative is complex-linear at each point satisfies the Cauchy-Riemann equations, so $g$ is holomorphic with $g' = -F_x/F_y$. Shrink $D$ to a disc, and $W$ to its part over this disc. The projection to $x$ maps $C \cap W$ homeomorphically onto $D$, with the inverse $x \mapsto (x, g(x))$.

Part 2 is part 1 with the variables exchanged. Part 3. Since $C$ has no singular point, the charts cover $C$. Two charts by $x$ agree on their overlap, so their transition map is the identity. On the overlap of a chart by $x$ and a chart by $y$, the transition map is $x \mapsto g(x)$, which is holomorphic. The set $C$ is a subspace of $\mathbb{C}^2$, so it is Hausdorff with a countable base. It is locally homeomorphic to discs, so its connected components are open in $C$, and each of them is a Riemann surface. In a chart by $x$ the function $x$ is the identity and $y$ is $g$, so both are holomorphic.
:::

A smooth affine plane curve need not be connected. For example, $x (x - 1) = 0$ consists of two disjoint lines.

No smooth affine plane curve is compact. Indeed, a compact component $K$ would carry the holomorphic functions $x$ and $y$, both constant by @thm:rsurf-compact-constant. Then $K$ would be a point, but $K$ is open in $C$ and homeomorphic to discs near each point. Section 1.7 adds points at infinity to make the curve compact.

## The curves y² = h(x)

Let $h$ be a polynomial of degree $n \ge 1$ with distinct roots $a_1, \dots, a_n$, and let $C$ be the curve $y^2 = h(x)$. Over a point $x$ that is not a root, $C$ has the two points $(x, \pm y)$, the two values of $\sqrt{h(x)}$. Over a root $a_j$ it has the one point $(a_j, 0)$.

::: proposition prop:rsurf-hyperelliptic-chart (The charts of y² = h(x)) {lean="none: the charts are those of a smooth affine plane curve, and Mathlib has no complex manifold structure on such a curve"}
The curve $C$ is a smooth affine plane curve and a Riemann surface. Near a point with $y \neq 0$, the function $x$ is a chart. Near $(a_j, 0)$, the function $y$ is a chart, in which
$$ x = a_j + \frac{y^2}{h'(a_j)} + O(y^4) . $$ {#eq:rsurf-branch-chart}
So the map $(x, y) \mapsto x$ has multiplicity $2$ at $(a_j, 0)$ and multiplicity $1$ elsewhere.
:::

::: proof
For $F = y^2 - h(x)$ we have $F_y = 2y$ and $F_x = -h'(x)$. A common zero of $F$, $F_x$ and $F_y$ has $y = 0$, so $h(x) = 0$ and $h'(x) = 0$, which a root of a polynomial with distinct roots cannot satisfy. So $C$ is smooth. At a point with $y \neq 0$, $F_y \neq 0$, and @thm:rsurf-affine-curve makes $x$ a chart. At $(a_j, 0)$, $F_x = -h'(a_j) \neq 0$, so $y$ is a chart and $x = g(y)$ is holomorphic near $0$. The equation $h(g(y)) = y^2$ is even in $y$, and $h$ is injective near $a_j$, so $g$ is even. Comparing the terms of degree $2$ gives @eq:rsurf-branch-chart. The multiplicity of $x$ is the order of $g - a_j$ at $0$, which is $2$.

It remains to show that $C$ is connected. Let $B = \{ a_1, \dots, a_n \}$ and $C' = C \setminus \{ y = 0 \}$. By part 1 of @thm:rsurf-affine-curve, each $x_0 \notin B$ has a disc over which $C'$ consists of two graphs $\pm g$, so $x \colon C' \to \mathbb{C} \setminus B$ is a covering with two sheets. Each component of $C'$ is open and closed in $C'$, so it is a covering of $\mathbb{C} \setminus B$ with one or two sheets. In the chart $y$ at $(a_1, 0)$, the punctured disc $0 < |y| < r$ is connected and lies in $C'$. It contains the two points $y$ and $-y$, with the same $x$, so one component of $C'$ meets both points of a fibre. That component has two sheets, so it is all of $C'$. Each point $(a_j, 0)$ is a limit of points of $C'$, so $C$ is the closure of the connected set $C'$, and it is connected.
:::

The running example is $y^2 = x^5 - 1$, whose roots are the five fifth roots of unity. @fig:rsurf-real-hyperelliptic shows its real points and the loops in the $x$-plane that Section 1.1 taught us to follow. A loop about one root changes the sign of $y$, by @eq:rsurf-branch-chart, since $y$ is a chart there and $x - a_j$ is about $y^2/h'(a_j)$. A large circle $|x| = R$ goes around all five roots. On it $y$ is about $\pm x^{5/2}$, which changes sign after one turn. So the two sheets are also swapped at infinity, and Section 1.7 adds one point there.

::: figure fig:rsurf-real-hyperelliptic {fig=g6-rsurf-real-hyperelliptic width=0.95}
(a) The real points of $y^2 = x^5 - 1$, for $x \ge 1$, symmetric under $y \mapsto -y$. The curve meets the $x$-axis at $(1, 0)$, where its tangent is vertical and $y$ is a chart. (b) The $x$-plane with the five roots of $x^5 = 1$, a small loop about $x = 1$ and a large loop about all five roots. Along each loop the two values of $y$ are exchanged.
:::

## Following the roots by computer

The values of $y$ over a path in the $x$-plane can be followed numerically. The idea is to move $x$ in small steps and to correct $y$ at each step by Newton's method in $y$, starting from a prediction made with the derivative $g' = -F_x/F_y$. The step must be small compared with the distance from $y$ to the other roots of $F(x, \cdot)$. So the path must stay away from the points where two roots meet, the zeros of $F_y$ on $C$.

::: algorithm alg:rsurf-continue (Continuation of a root along a path) {lean="none: the proof that the method is correct needs error bounds for Newton steps along a path, which Mathlib does not have"}
1. input: a polynomial $F(x, y)$, a path $x(t)$ for $0 \le t \le 1$, a root $y_0$ of $F(x(0), y)$ with $F_y(x(0), y_0) \ne 0$, a first step $h$ and a tolerance $\tau$.
2. Put $t = 0$ and $y = y_0$.
3. While $t < 1$, put $s = \min(t + h, 1)$. A step from $(t, y)$ to $s$ predicts $Y = y - (F_x/F_y)(x(t), y) \, (x(s) - x(t))$, and then replaces $Y$ by $Y - F(x(s), Y)/F_y(x(s), Y)$ at most $20$ times, until $|F(x(s), Y)| < \tau$.
4. Compute $Y_1$ by one step from $t$ to $s$, and $Y_2$ by two steps through $(t + s)/2$.
5. If a step met $F_y = 0$ or failed to reach $|F| < \tau$, or if $|Y_1 - Y_2| > \sqrt{\tau}$, halve $h$. Then stop with an error if $h < 10^{-9}$, since the path is too close to a point where $F_y = 0$, and return to step 3 if not. Otherwise put $t = s$ and $y = Y_2$, and double $h$ if it is below the first step.
6. return $y$, the end of the continuation of $y_0$ along $x(t)$.
:::

The Go package `continuation` carries out @alg:rsurf-continue. For $F = y^2 - x$ and the unit circle from $x = 1$ it returns $-1$ from $y_0 = 1$, as in @ex:rsurf-sqrt-loop. For $y^3 = x$ it returns $e^{2 \pi i/3}$ after one turn and $1$ after three turns. For $y^2 = x^5 - 1$ it swaps the two roots along both loops of @fig:rsurf-real-hyperelliptic.

::: check chk:rsurf-affine-curves
1. Show that the curve $xy = 1$ is smooth, and that $x$ is a chart on all of it. Which Riemann surface is it?
2. Find the singular points of $y^2 = x^3 - 3x + 2$.
3. On $y^2 = x^5 - 1$, compute $dy/dx$ at $(2, \sqrt{31})$, and write the first terms of $x$ in the chart $y$ at $(1, 0)$.
:::
