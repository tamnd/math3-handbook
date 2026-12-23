---
title: Open and closed sets
---

On the line, an open interval has room on both sides of each of its points, and a closed interval contains its end points. In $\mathbb{R}^n$ the intervals become balls, and the end points become the edge of a set.

::: definition def:open-ball (Open ball and closed ball)
Let $\mathbf{a} \in \mathbb{R}^n$ and $r > 0$. The **open ball** with centre $\mathbf{a}$ and radius $r$ is the set
$$ B(\mathbf{a}, r) = \{ \mathbf{x} \in \mathbb{R}^n : \lVert \mathbf{x} - \mathbf{a} \rVert < r \} , $$
and the **closed ball** is $\overline{B}(\mathbf{a}, r) = \{ \mathbf{x} \in \mathbb{R}^n : \lVert \mathbf{x} - \mathbf{a} \rVert \le r \}$.
:::

::: lean def:open-ball
:::

In $\mathbb{R}$ the open ball $B(a, r)$ is the interval $(a - r, a + r)$. In $\mathbb{R}^2$ it is a disc without its circle, and in $\mathbb{R}^3$ a solid ball without its sphere. The definition uses the Euclidean norm. A ball of the max norm is a square or a cube, and by @thm:norms-equivalent each ball of one norm contains a ball of the other norm with the same centre. So all the notions of this chapter, which only ask for some ball inside a set, are the same for each norm on $\mathbb{R}^n$.

::: definition def:open-set (Open set)
A set $U \subseteq \mathbb{R}^n$ is **open** if for each $\mathbf{a} \in U$ there is an $r > 0$ with $B(\mathbf{a}, r) \subseteq U$.
:::

::: lean def:open-set
:::

::: definition def:closed-set (Closed set)
A set $F \subseteq \mathbb{R}^n$ is **closed** if its complement $\mathbb{R}^n \setminus F$ is open.
:::

::: lean def:closed-set
:::

The radius $r$ may depend on the point. Near the edge of an open disc the radius must be small, but it is never 0.

::: proposition prop:top-balls-open (Open balls are open, and closed balls are closed)
For each $\mathbf{a} \in \mathbb{R}^n$ and $r > 0$, the ball $B(\mathbf{a}, r)$ is open and the ball $\overline{B}(\mathbf{a}, r)$ is closed.
:::

::: proof
Let $\mathbf{x} \in B(\mathbf{a}, r)$ and $s = r - \lVert \mathbf{x} - \mathbf{a} \rVert > 0$. For $\mathbf{y} \in B(\mathbf{x}, s)$ the triangle inequality gives
$$ \lVert \mathbf{y} - \mathbf{a} \rVert \le \lVert \mathbf{y} - \mathbf{x} \rVert + \lVert \mathbf{x} - \mathbf{a} \rVert < s + \lVert \mathbf{x} - \mathbf{a} \rVert = r , $$
so $B(\mathbf{x}, s) \subseteq B(\mathbf{a}, r)$. For the closed ball, let $\mathbf{x}$ be a point of the complement, so $\lVert \mathbf{x} - \mathbf{a} \rVert > r$, and let $s = \lVert \mathbf{x} - \mathbf{a} \rVert - r > 0$. For $\mathbf{y} \in B(\mathbf{x}, s)$,
$$ \lVert \mathbf{y} - \mathbf{a} \rVert \ge \lVert \mathbf{x} - \mathbf{a} \rVert - \lVert \mathbf{x} - \mathbf{y} \rVert > \lVert \mathbf{x} - \mathbf{a} \rVert - s = r . $$
So $B(\mathbf{x}, s)$ lies in the complement, and the complement is open.
:::

::: lean prop:top-balls-open
:::

::: example ex:top-open-closed-sets (Open, closed, or neither)
1. The half-plane $\{(x, y) : y > 0\}$ is open: for a point $(a, b)$ with $b > 0$, the ball $B((a, b), b)$ lies in it, since each of its points has $|y - b| < b$.
2. The half-plane $\{(x, y) : y \ge 0\}$ is closed, since its complement $\{y < 0\}$ is open by the same argument.
3. The set $\{(x, y) : 0 < x \le 1\}$ is neither. Each ball around $(1, 0)$ contains points with $x > 1$, so the set is not open. Each ball around $(0, 0)$, a point of the complement, contains points of the set, so the complement is not open.
4. A single point $\{\mathbf{a}\}$ is closed, since its complement is open: for $\mathbf{x} \ne \mathbf{a}$ the ball $B(\mathbf{x}, \lVert \mathbf{x} - \mathbf{a} \rVert)$ misses $\mathbf{a}$.
5. The whole space $\mathbb{R}^n$ and the empty set $\varnothing$ are both open and closed. The empty set is open because it has no point to test.
:::

::: pitfall
"Closed" is not the opposite of "open". A set can be open, closed, both, or neither, as @ex:top-open-closed-sets shows. To prove that a set is closed, show that its complement is open, or use the test with sequences of @sec:top-sequences.
:::

::: proposition prop:top-unions-intersections (Unions and intersections)
1. The union of any family of open sets is open, and the intersection of finitely many open sets is open.
2. The intersection of any family of closed sets is closed, and the union of finitely many closed sets is closed.
:::

::: proof
1. If $\mathbf{a}$ lies in the union, it lies in one of the sets $U$, and a ball $B(\mathbf{a}, r) \subseteq U$ lies in the union. If $\mathbf{a}$ lies in $U_1 \cap \dots \cap U_m$, there are balls $B(\mathbf{a}, r_i) \subseteq U_i$. The ball with the smallest radius $r = \min(r_1, \dots, r_m) > 0$ lies in each $U_i$.
2. The complement of an intersection is the union of the complements, and the complement of a union is the intersection of the complements, by De Morgan's laws (@prop:sets-de-morgan-families). Apply part 1 to the complements.
:::

::: lean prop:top-unions-intersections
:::

The word "finitely" matters. The open balls $B(\mathbf{0}, 1/k)$ for $k = 1, 2, 3, \dots$ have the intersection $\{\mathbf{0}\}$, which is not open. The closed balls $\overline{B}(\mathbf{0}, 1 - 1/k)$ have the union $B(\mathbf{0}, 1)$, which is not closed.

## Interior, closure and boundary

Each set $A$ has a largest open part and a smallest closed set around it. The points of $\mathbb{R}^n$ then fall into three kinds, as in @fig:top-interior-boundary.

::: definition def:interior (Interior)
A point $\mathbf{a}$ is an [interior point]{.idx} of a set $A \subseteq \mathbb{R}^n$ if some ball $B(\mathbf{a}, r)$ lies in $A$. The **interior** $\operatorname{int} A$ is the set of the interior points of $A$.
:::

::: lean def:interior
:::

::: definition def:closure (Closure)
The **closure** $\overline{A}$ of a set $A \subseteq \mathbb{R}^n$ is the set of the points $\mathbf{a}$ such that each ball $B(\mathbf{a}, r)$ contains a point of $A$.
:::

::: lean def:closure
:::

::: definition def:boundary (Boundary)
The **boundary** of a set $A \subseteq \mathbb{R}^n$ is the set $\partial A = \overline{A} \setminus \operatorname{int} A$. A point $\mathbf{a}$ lies in $\partial A$ when each ball $B(\mathbf{a}, r)$ contains a point of $A$ and a point of the complement of $A$.
:::

::: lean def:boundary
:::

::: figure fig:top-interior-boundary {fig=n2-interior-boundary width=0.6}
A set $A$ of the plane and three points. A small disc around the interior point $\mathbf{a}$ lies in $A$. Each disc around the boundary point $\mathbf{b}$ meets $A$ and its complement. A small disc around the point $\mathbf{c}$ misses $A$, so $\mathbf{c}$ is not in the closure.
:::

For the open unit disc $D = B(\mathbf{0}, 1)$ of the plane, $\operatorname{int} D = D$, the closure is the closed disc $\overline{B}(\mathbf{0}, 1)$, and the boundary is the unit circle. The closed disc has the same interior, closure and boundary. A set can also have a large boundary. Let $A$ be the set of the points of the plane with two rational coordinates. Each ball contains points of $A$ and points not in $A$, by the density of the rationals (@thm:reals-rationals-dense). So $\operatorname{int} A = \varnothing$, $\overline{A} = \mathbb{R}^2$ and $\partial A = \mathbb{R}^2$.

::: proposition prop:top-interior-closure (Interior and closure)
Let $A \subseteq \mathbb{R}^n$. Then:

1. $\operatorname{int} A$ is open, and each open set inside $A$ lies in $\operatorname{int} A$;
2. $\overline{A}$ is closed, and each closed set that contains $A$ contains $\overline{A}$;
3. $A$ is open exactly when $A = \operatorname{int} A$, and closed exactly when $A = \overline{A}$.
:::

::: proof
1. Let $\mathbf{a} \in \operatorname{int} A$, with $B(\mathbf{a}, r) \subseteq A$. Each point $\mathbf{x}$ of $B(\mathbf{a}, r)$ has a ball $B(\mathbf{x}, s) \subseteq B(\mathbf{a}, r) \subseteq A$ by @prop:top-balls-open, so $\mathbf{x} \in \operatorname{int} A$. Thus $B(\mathbf{a}, r) \subseteq \operatorname{int} A$, and $\operatorname{int} A$ is open. If $U \subseteq A$ is open, each point of $U$ has a ball in $U$, hence in $A$, so $U \subseteq \operatorname{int} A$.
2. A point is not in $\overline{A}$ exactly when some ball around it misses $A$, that is, lies in the complement $A^c$. So the complement of $\overline{A}$ is $\operatorname{int}(A^c)$, which is open by part 1, and $\overline{A}$ is closed. If $F \supseteq A$ is closed, then $F^c$ is an open set inside $A^c$, so $F^c \subseteq \operatorname{int}(A^c)$ by part 1, and $\overline{A} \subseteq F$.
3. If $A$ is open, part 1 with $U = A$ gives $A \subseteq \operatorname{int} A$, and $\operatorname{int} A \subseteq A$ always holds. Conversely $A = \operatorname{int} A$ is open by part 1. The statement on closed sets follows in the same way from part 2.
:::

::: lean prop:top-interior-closure
:::

::: check chk:top-open-sets
1. Is the set $\{(x, y) : x^2 + y^2 < 1, \ x \ne 0\}$ open? Is it closed?
2. Find the interior, the closure and the boundary of the interval $[0, 1) \times \{0\}$ in $\mathbb{R}^2$.
:::
