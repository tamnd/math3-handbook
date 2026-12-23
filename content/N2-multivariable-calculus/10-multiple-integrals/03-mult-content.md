---
title: Sets of content zero
---

We want to integrate over a disc, a triangle or the region under a curve, and none of these is a box. The plan is to put the region $D$ in a box $Q$ and to extend $f$ by 0 outside $D$. The new function jumps on the edge of $D$, so it is not continuous, and @thm:continuous-integrable-box does not apply. We show that jumps do no harm when the set where they happen is small in the following sense.

::: definition def:content-zero (Content zero)
A set $Z \subseteq \mathbb{R}^n$ has **content zero** if for each $\varepsilon > 0$ there are finitely many boxes $B_1, \dots, B_k$ with
$$ Z \subseteq B_1 \cup \dots \cup B_k \qquad \text{and} \qquad v(B_1) + \dots + v(B_k) < \varepsilon . $$
:::

::: lean def:content-zero
:::

A point of $\mathbb{R}^n$ has content zero: it lies in a cube of side $s$, and $s^n < \varepsilon$ when $s$ is small. So each finite set has content zero. A subset of a set of content zero has content zero. A finite union of sets of content zero has content zero: cover the $j$-th set by boxes of total volume less than $\varepsilon/m$, where $m$ is the number of sets. A segment of a line in $\mathbb{R}^2$ that is parallel to an axis has content zero, since it lies in one thin rectangle. In the same way each face of a box has content zero, so the boundary of a box has content zero.

In the definition we may ask that $Z$ lies in the union of the interiors of the boxes. Indeed, replace each $B_j$ by a box with the same centre whose sides are a little longer, with a volume less than $2 v(B_j)$. The new boxes have total volume less than $2\varepsilon$, and their interiors cover $Z$.

## Graphs have content zero

Curves in the plane are the main examples. @fig:mult-content-zero shows how to cover a graph by thin rectangles.

::: figure fig:mult-content-zero {fig=n2-content-zero width=0.45}
The graph of $f(x) = x^2$ on $[0, 1]$, covered by 8 rectangles. Over the piece $[\frac{k-1}{8}, \frac{k}{8}]$ the rectangle runs from the smallest to the largest value of $f$ on the piece. The heights add up to $f(1) - f(0) = 1$, so the total area is $\frac18$. With $n$ pieces the total area is $\frac1n$.
:::

::: proposition prop:content-zero-graph (Graphs have content zero) {lean="none: the proof needs a partition of the box into small boxes, and it is long"}
Let $K$ be a box in $\mathbb{R}^{n-1}$ and let $\varphi \colon K \to \mathbb{R}$ be continuous. Then the graph
$$ \Gamma = \{ (\mathbf{x}, \varphi(\mathbf{x})) : \mathbf{x} \in K \} \subseteq \mathbb{R}^n $$
has content zero.
:::

::: proof
Let $\varepsilon > 0$. The function $\varphi$ is continuous on the compact set $K$, so by @thm:continuous-integrable-box there is a partition $P$ of $K$ with $U(\varphi, P) - L(\varphi, P) < \varepsilon$. For each sub-box $S$ of $P$, the part of the graph over $S$ lies in the box
$$ S \times [m_S(\varphi), M_S(\varphi)] \subseteq \mathbb{R}^n , $$
whose volume is $\big( M_S(\varphi) - m_S(\varphi) \big) v(S)$. If $m_S(\varphi) = M_S(\varphi)$, use the side $[m_S, m_S + \eta]$ with a small $\eta > 0$ instead. These boxes cover $\Gamma$, and their total volume is $U(\varphi, P) - L(\varphi, P) < \varepsilon$, plus at most $\eta \, v(K)$.
:::

The same holds for graphs over the other coordinates, such as $x = \psi(y)$ in the plane. So the circle $x^2 + y^2 = 1$ has content zero: it is the union of the graphs of $\pm\sqrt{1 - x^2}$ on $[-1, 1]$. More generally, each curve that is a finite union of graphs of continuous functions has content zero, and so does each surface in $\mathbb{R}^3$ made of finitely many graphs.

## Integrable functions with jumps

::: theorem thm:mult-integrable-content-zero (Discontinuities on a set of content zero) {lean="none: the statement uses integrability by lower and upper sums, which this library has not defined yet"}
Let $Q$ be a box and let $f \colon Q \to \mathbb{R}$ be bounded. Suppose that the points of $Q$ where $f$ is not continuous form a set $Z$ of content zero. Then $f$ is integrable on $Q$.
:::

::: proof
Let $|f| \le M$ on $Q$ and let $\varepsilon > 0$. Cover $Z$ by boxes $B_1, \dots, B_k$ with total volume less than $\varepsilon$, such that $Z$ lies in the union $V$ of their interiors. The set $K = Q \setminus V$ is closed and bounded, so it is compact. The function $f$ is continuous at each point of $K$, so its restriction to $K$ is continuous, and by @thm:uniform-continuity-rn it is uniformly continuous. Choose $\delta > 0$ with $|f(\mathbf{x}) - f(\mathbf{y})| < \varepsilon$ for $\mathbf{x}, \mathbf{y}$ in $K$ and $\lVert \mathbf{x} - \mathbf{y} \rVert < \delta$.

Let $P$ be a partition of $Q$ whose sub-boxes have diameter less than $\delta$. Also let its points on each side of $Q$ include each end point of a side of a box $B_j$ that lies in that side of $Q$. Take a sub-box $R$ of $P$. Because of the chosen points, $R$ either lies in some $B_j$, or its interior does not meet any $B_j$, and then $R$ lies in $K$. The sub-boxes of the first kind have total volume at most $v(B_1) + \dots + v(B_k) < \varepsilon$, and on each of them $M_R(f) - m_R(f) \le 2M$. On each sub-box of the second kind, $M_R(f) - m_R(f) \le \varepsilon$, as in the proof of @thm:continuous-integrable-box. Hence
$$ U(f, P) - L(f, P) \le 2M\varepsilon + \varepsilon \, v(Q) . $$
This is as small as we like, so $f$ is integrable by @prop:mult-riemann-criterion.
:::

The same partition proves one more fact that we need. If $f$ is bounded and $f = 0$ outside a set $Z$ of content zero, then $f$ is integrable and $\int_Q f = 0$. Indeed, a sub-box of the second kind lies in $Q \setminus V$, so it does not meet $Z$, and $f$ is 0 on it. So $|L(f, P)|$ and $|U(f, P)|$ are at most $M\varepsilon$.

## Integrals over regions

::: definition def:jordan-measurable (Jordan measurable set)
A bounded set $D \subseteq \mathbb{R}^n$ is **Jordan measurable** if its boundary $\partial D$ (@def:boundary) has content zero.
:::

::: lean def:jordan-measurable
:::

A disc, a triangle, a polygon, and a region between two graphs of continuous functions are Jordan measurable, by @prop:content-zero-graph.

::: definition def:integral-over-region (Integral over a region)
Let $D \subseteq \mathbb{R}^n$ be Jordan measurable and let $f \colon D \to \mathbb{R}$ be bounded. Choose a box $Q$ that contains $D$, and let $f_D \colon Q \to \mathbb{R}$ be $f$ on $D$ and 0 on $Q \setminus D$. If $f_D$ is integrable on $Q$, then $f$ is integrable on $D$ and
$$ \int_D f = \int_Q f_D . $$
The volume of $D$ is $v(D) = \int_D 1$. In $\mathbb{R}^2$ we also call it the area of $D$.
:::

::: lean def:integral-over-region
:::

The integral does not depend on the box. If $Q \subseteq Q'$ are two boxes that contain $D$, take a partition of $Q'$ that has $Q$ as one sub-box. The function $f_D$ is 0 on all other sub-boxes, so part 5 of @thm:mult-integral-properties gives the same integral over $Q$ and over $Q'$. For two boxes in general, compare both with a box that contains them both.

::: proposition prop:mult-continuous-region (Continuous functions on regions)
Let $D$ be Jordan measurable and let $f$ be bounded on $D$ and continuous at each interior point of $D$. Then $f$ is integrable on $D$. In particular, $v(D)$ is defined.
:::

::: proof
Let $\mathbf{a}$ be a point of $Q$. If $\mathbf{a}$ is an interior point of $D$, then $f_D = f$ on a ball around $\mathbf{a}$, so $f_D$ is continuous at $\mathbf{a}$. If $\mathbf{a}$ is not in the closure of $D$, then $f_D = 0$ on a ball around $\mathbf{a}$, so again $f_D$ is continuous there. The other points of $Q$ lie in $\partial D$, which has content zero. Now apply @thm:mult-integrable-content-zero.
:::

::: lean prop:mult-continuous-region
:::

::: proposition prop:volume-additive (Additivity over regions)
Let $D_1$ and $D_2$ be Jordan measurable, and suppose that $D_1 \cap D_2$ has content zero. Then $D_1 \cup D_2$ is Jordan measurable. If $f$ is bounded on $D_1 \cup D_2$ and integrable on $D_1$ and on $D_2$, then
$$ \int_{D_1 \cup D_2} f = \int_{D_1} f + \int_{D_2} f . $$
In particular, $v(D_1 \cup D_2) = v(D_1) + v(D_2)$.
:::

::: proof
Each boundary point of $D_1 \cup D_2$ is a boundary point of $D_1$ or of $D_2$, so $\partial(D_1 \cup D_2)$ lies in $\partial D_1 \cup \partial D_2$, which has content zero. Let $D = D_1 \cup D_2$. On a box $Q$ that contains $D$,
$$ f_D = f_{D_1} + f_{D_2} - f_{D_1 \cap D_2} . $$
The last function is bounded and zero outside $D_1 \cap D_2$, a set of content zero. By the remark after @thm:mult-integrable-content-zero it is integrable with integral 0. The rule follows from part 1 of @thm:mult-integral-properties.
:::

::: lean prop:volume-additive
:::

So two regions that meet only along a curve have areas that add, as one expects. A square cut by its diagonal is two triangles, and each has half the area of the square.

::: pitfall pit:mult-not-jordan
Not every bounded set is Jordan measurable. Let $D$ be the set of the points of $[0, 1]^2$ with both coordinates rational. Each point of $[0, 1]^2$ is a boundary point of $D$, so $\partial D = [0, 1]^2$, which has area 1, not content zero. The function $1_D$ is the function of @pit:mult-bounded-needed, and it is not integrable, so $D$ has no area in the sense of this chapter.
:::

::: remark rem:mult-measure-zero (Measure zero)
A set $Z$ has measure zero if for each $\varepsilon > 0$ there are countably many boxes $B_1, B_2, \dots$ that cover $Z$ with $\sum_j v(B_j) < \varepsilon$. The set of rational numbers in $[0, 1]$ has measure zero: list them as $q_1, q_2, \dots$ and cover $q_j$ by an interval of length $\varepsilon / 2^{j+1}$. It does not have content zero. The union of finitely many closed intervals is closed, so if it contains the rational numbers of $[0, 1]$, it contains all of $[0, 1]$, and the lengths add up to at least 1. A compact set of measure zero has content zero, by @thm:heine-borel and @rem:top-open-covers. Lebesgue proved that a bounded function on a box is integrable if and only if its points of discontinuity form a set of measure zero. @thm:mult-integrable-content-zero is the half of this criterion that we need.
:::

::: check chk:mult-content
1. Show that the boundary of the triangle with corners $(0, 0)$, $(1, 0)$ and $(0, 1)$ has content zero.
2. Let $D = \{(x, y) : x^2 + y^2 \le 1\}$, and let $f(x, y) = 1$ if $x^2 + y^2 < 1$ and $f(x, y) = 5$ on the circle. Is $f$ integrable on $D$? Does the value 5 change $\int_D f$?
:::
