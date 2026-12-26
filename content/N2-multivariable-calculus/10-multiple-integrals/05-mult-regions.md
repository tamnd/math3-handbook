---
title: Regions between graphs
---

Most regions in the plane that we meet in practice lie between two graphs. @fig:mult-region-type-1 shows a region $D$ bounded below by the graph of $g$ and above by the graph of $h$, over an interval $[a, b]$. Over a point $x$, the points of $D$ form the segment from $(x, g(x))$ to $(x, h(x))$.

::: figure fig:mult-region-type-1 {fig=n2-region-type-1 width=0.45}
A region of the first type, $D = \{(x, y) : a \le x \le b, \ g(x) \le y \le h(x)\}$. For a fixed $x$, the inner integral runs over the segment from $g(x)$ to $h(x)$.
:::

::: definition def:mult-region-types (Regions of the two types)
Let $g, h \colon [a, b] \to \mathbb{R}$ be continuous with $g \le h$. The set
$$ D = \{ (x, y) : a \le x \le b, \ g(x) \le y \le h(x) \} $$
is a region of the first type. Let $p, q \colon [c, d] \to \mathbb{R}$ be continuous with $p \le q$. The set
$$ D = \{ (x, y) : c \le y \le d, \ p(y) \le x \le q(y) \} $$
is a region of the second type.
:::

::: lean def:mult-region-types
:::

The boundary of a region of the first type consists of the two graphs and at most two vertical segments. These have content zero by @prop:content-zero-graph, so the region is Jordan measurable, and each continuous function on it is integrable by @prop:mult-continuous-region. The same holds for the second type, shown in @fig:mult-region-type-2.

::: figure fig:mult-region-type-2 {fig=n2-region-type-2 width=0.45}
A region of the second type, $D = \{(x, y) : c \le y \le d, \ p(y) \le x \le q(y)\}$. For a fixed $y$, the inner integral runs over the segment from $p(y)$ to $q(y)$.
:::

::: theorem thm:fubini-region (Fubini's theorem on regions between graphs) {lean="none: this library has it only for the first type of region and a function that is continuous on the whole plane"}
Let $f$ be continuous on a region $D$ of the first type. Then
$$ \iint_D f \, dA = \int_a^b \Big( \int_{g(x)}^{h(x)} f(x, y) \, dy \Big) dx . $$ {#eq:mult-fubini-type-1}
If $D$ is of the second type, then $\iint_D f \, dA = \int_c^d \int_{p(y)}^{q(y)} f(x, y) \, dx \, dy$.
:::

::: proof
Choose $c$ and $d$ with $c \le g$ and $h \le d$ on $[a, b]$; they exist because $g$ and $h$ are bounded. Then $D$ lies in the box $Q = [a, b] \times [c, d]$. The function $f_D$ of @def:integral-over-region is integrable on $Q$. Fix $x$ in $[a, b]$. The function $y \mapsto f_D(x, y)$ is $f(x, y)$ on $[g(x), h(x)]$ and 0 elsewhere on $[c, d]$. It is bounded, and it is continuous except perhaps at the two points $g(x)$ and $h(x)$, so it is integrable by @thm:mult-integrable-content-zero, with
$$ \int_c^d f_D(x, y) \, dy = \int_{g(x)}^{h(x)} f(x, y) \, dy . $$
So the hypotheses of @thm:fubini-box hold for $f_D$ with $A = [a, b]$ and $B = [c, d]$, and it gives @eq:mult-fubini-type-1. The second type is the same with the roles of $x$ and $y$ exchanged.
:::

For $f = 1$ the theorem gives the area $v(D) = \int_a^b \big( h(x) - g(x) \big) dx$, the formula of N1 for the area between two graphs.

::: example ex:mult-region (A region of both types)
Let $D$ be the region between the line $y = x$ and the parabola $y = x^2$ for $0 \le x \le 1$. It is of the first type with $g(x) = x^2$ and $h(x) = x$, and
$$ \iint_D xy \, dA = \int_0^1 x \Big( \int_{x^2}^{x} y \, dy \Big) dx = \int_0^1 x \, \frac{x^2 - x^4}{2} \, dx = \frac12 \Big( \frac14 - \frac16 \Big) = \frac{1}{24} . $$
It is also of the second type: for $0 \le y \le 1$ the points of $D$ have $y \le x \le \sqrt{y}$. In this order
$$ \iint_D xy \, dA = \int_0^1 y \Big( \int_y^{\sqrt y} x \, dx \Big) dy = \int_0^1 y \, \frac{y - y^2}{2} \, dy = \frac12 \Big( \frac13 - \frac14 \Big) = \frac{1}{24} . $$
:::

## The order of integration

A region of both types can be described in two orders, and @thm:fubini-region gives two iterated integrals with the same value. When one order leads to an integral that we cannot compute, the other order may help. To change the order, draw the region first, and then read the bounds in the other direction, as in @fig:mult-order-swap.

::: figure fig:mult-order-swap {fig=n2-order-swap width=0.8}
The triangle $T = \{(x, y) : 0 \le x \le y \le 1\}$ read in two orders. (a) For a fixed $x$ in $[0, 1]$, $y$ runs from $x$ to 1. (b) For a fixed $y$ in $[0, 1]$, $x$ runs from 0 to $y$.
:::

::: example ex:mult-order-swap (An integral that needs the other order)
Let us compute $I = \int_0^1 \int_x^1 e^{y^2} \, dy \, dx$. The inner integral has no antiderivative in terms of elementary functions, so this order is stuck. The bounds say $0 \le x \le 1$ and $x \le y \le 1$, so the region is the triangle $T$ of @fig:mult-order-swap. Read in the other order, $T$ is $0 \le y \le 1$ and $0 \le x \le y$. So
$$ I = \int_0^1 \Big( \int_0^y e^{y^2} \, dx \Big) dy = \int_0^1 y e^{y^2} \, dy = \Big[ \tfrac12 e^{y^2} \Big]_0^1 = \frac{e - 1}{2} \approx 0.859 . $$
:::

::: pitfall pit:mult-order-bounds
When you change the order, the new bounds do not come from the old ones by a formula. The outer bounds must be constants, and the inner bounds may depend only on the outer variable. In @ex:mult-order-swap, the wrong guess $\int_x^1 \int_0^1 e^{y^2} \, dx \, dy$ has the outer variable $x$ in a bound of the outer integral, which makes no sense.
:::

## Triple integrals

In $\mathbb{R}^3$ the same proof gives a theorem for solids between two graphs over a plane region. Let $D$ be a region of the plane of the first or the second type, and let $\varphi \le \psi$ be continuous on $D$. Let
$$ E = \{ (x, y, z) : (x, y) \in D, \ \varphi(x, y) \le z \le \psi(x, y) \} . $$
Then for each continuous $f$ on $E$,
$$ \iiint_E f \, dV = \iint_D \Big( \int_{\varphi(x, y)}^{\psi(x, y)} f(x, y, z) \, dz \Big) dA . $$ {#eq:mult-fubini-solid}
The proof is that of @thm:fubini-region, with $\mathbf{x} = (x, y)$. One new point is needed: the graphs of $\varphi$ and $\psi$ over $D$ have content zero. To see this, cut a box around $D$ into small squares $S$. The function $\varphi$ is uniformly continuous on the compact set $D$. So when the squares are small, $\varphi$ varies by less than $\varepsilon$ on each $S \cap D$, and the part of its graph over $S$ lies in a box of volume $\varepsilon \, v(S)$. For $f = 1$ this gives $v(E) = \iint_D (\psi - \varphi) \, dA$. So the volume of the solid under the graph of $f \ge 0$ over $D$ is $\iint_D f \, dA$, as the picture of the first section said.

We can also cut a solid into horizontal slices. Let $E$ lie between the heights $c$ and $d$, and let $E_z$ be its slice at the height $z$, a region of the plane. Apply @thm:fubini-box to $1_E$ with the outer variable $z$ and the inner variables $(x, y)$: if each slice $E_z$ is Jordan measurable with area $a(z)$, and $E$ is Jordan measurable, then
$$ v(E) = \int_c^d a(z) \, dz . $$ {#eq:mult-slices}
This is the principle of Cavalieri: two solids whose slices at each height have the same area have the same volume.

::: example ex:mult-tetrahedron (The volume of a tetrahedron)
Let $a, b, c > 0$, and let $E$ be the tetrahedron of the points with $x, y, z \ge 0$ and $x/a + y/b + z/c \le 1$, shown in @fig:mult-tetrahedron-volume. Its slice at height $z$, for $0 \le z \le c$, is the triangle $x, y \ge 0$, $x/a + y/b \le 1 - z/c$, with legs $a(1 - z/c)$ and $b(1 - z/c)$. Its area is $a(z) = \frac{ab}{2} (1 - z/c)^2$, and by @eq:mult-slices
$$ v(E) = \frac{ab}{2} \int_0^c \Big( 1 - \frac{z}{c} \Big)^2 dz = \frac{ab}{2} \cdot \frac{c}{3} = \frac{abc}{6} . $$
We get the same from @eq:mult-fubini-solid with $D$ the triangle $x, y \ge 0$, $x/a + y/b \le 1$, $\varphi = 0$ and $\psi = c(1 - x/a - y/b)$. The volume is one sixth of the volume of the box with sides $a$, $b$ and $c$.
:::

::: figure fig:mult-tetrahedron-volume {fig=n2-tetrahedron-volume width=0.5}
The tetrahedron $x/a + y/b + z/c \le 1$ in the first octant, with $a = 2$, $b = 1.5$, $c = 1.2$, and its slice at the height $z = 0.5$. The slice is a copy of the bottom face scaled by $1 - z/c$, so its area is $\frac{ab}{2}(1 - z/c)^2$. The volume is $abc/6 = 0.6$.
:::

::: check chk:mult-regions
1. Find the area of the region between $y = x$ and $y = x^2$ by @thm:fubini-region, in both orders.
2. Change the order of integration in $\int_0^1 \int_y^1 \sin(x^2) \, dx \, dy$ and compute it.
:::
