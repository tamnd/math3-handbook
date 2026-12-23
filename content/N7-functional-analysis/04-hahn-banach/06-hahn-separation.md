---
title: Separation of convex sets
---

Let $X$ be a normed space. For $f \in X^*$ with $f \ne 0$ and a real number $c$, the set $H = \{ x : f(x) = c \}$ is a closed hyperplane. It cuts $X$ into the two half-spaces $f \le c$ and $f \ge c$. The hyperplane separates two sets $A$ and $B$ if $f \le c$ on $A$ and $f \ge c$ on $B$. It separates them strictly if $\sup_A f < c < \inf_B f$. This section shows that disjoint convex sets can be separated, under a condition of openness or of compactness. The tool is the Minkowski functional.

## A point and an open convex set

::: lemma lem:hahn-point-open (A point outside an open convex set)
Let $C$ be a nonempty open convex subset of a normed space $X$, and let $x_0 \in X$ with $x_0 \notin C$. Then there is an $f \in X^*$ with $f(x) < f(x_0)$ for all $x \in C$.
:::

::: proof
Choose $c_0 \in C$. The claim for $C - c_0$ and $x_0 - c_0$ gives the claim for $C$ and $x_0$, since $f(x - c_0) < f(x_0 - c_0)$ means $f(x) < f(x_0)$. So we may assume $0 \in C$. Since $C$ is open, $B(0, r) \subseteq C$ for some $r > 0$. Let $p = p_C$ be the Minkowski functional of $C$. By @prop:hahn-gauge, $p$ is sublinear, $p(x) \le \lVert x \rVert / r$, and $C = \{ p < 1 \}$.

Now $x_0 \ne 0$, since $0 \in C$. Let $M = \mathbb{R} x_0$ and $g(t x_0) = t$. Since $x_0 \notin C$, $p(x_0) \ge 1$. For $t > 0$ this gives $g(t x_0) = t \le t \, p(x_0) = p(t x_0)$. For $t \le 0$ we have $g(t x_0) = t \le 0 \le p(t x_0)$. So $g \le p$ on $M$. By @thm:hahn-dominated there is a linear $f$ on $X$ with $f = g$ on $M$ and $f \le p$. Then $f(x) \le \lVert x \rVert/r$ and $-f(x) = f(-x) \le \lVert x \rVert/r$, so $f \in X^*$. For $x \in C$ we get $f(x) \le p(x) < 1 = f(x_0)$.
:::

::: lean lem:hahn-point-open
:::

## Two convex sets

::: theorem thm:hahn-separation-open (Separation, one set open)
Let $A$ and $B$ be nonempty disjoint convex subsets of a normed space $X$, and let $A$ be open. Then there are an $f \in X^*$ and a real number $c$ with
$$ f(a) < c \le f(b) \qquad \text{for all } a \in A , \ b \in B . $$
:::

::: proof
Let $C = A - B = \{ a - b : a \in A, \ b \in B \}$. It is convex, since $A$ and $B$ are convex. It is open, since it is the union of the open sets $A - b$ over $b \in B$. It is nonempty, and $0 \notin C$, since $A \cap B = \emptyset$. By @lem:hahn-point-open with $x_0 = 0$ there is an $f \in X^*$ with $f(a - b) < 0$, that is, $f(a) < f(b)$, for all $a \in A$ and $b \in B$.

Let $c = \sup_A f$. Then $c$ is finite, and $f(a) \le c \le f(b)$. Also $f \ne 0$, so $f(z) = 1$ for some $z$. For $a \in A$ the point $a + s z$ lies in $A$ for some $s > 0$, since $A$ is open. So $f(a) < f(a) + s = f(a + s z) \le c$.
:::

::: lean thm:hahn-separation-open
:::

@thm:hahn-separation-open is the **Hahn-Banach separation theorem**. @fig:hahn-separation shows it in the plane.

::: figure fig:hahn-separation {fig=n7-hahn-separation width=0.55}
An open disc $A$, drawn with a dashed edge, and a closed triangle $B$. The line $f = c$ for $f(x, y) = x + 0.3 y$ and $c = 0.25$ separates them: $f < c$ on $A$ and $f > c$ on $B$.
:::

The theorem needs no compactness, and the sets may have distance $0$. For example, the open half-plane $y < 0$ and the closed half-plane $y \ge 0$ are separated by $f(x, y) = y$ and $c = 0$, but not strictly.

## Strict separation

::: theorem thm:hahn-separation-strict (Strict separation)
Let $A$ and $B$ be nonempty disjoint convex subsets of a normed space $X$, let $A$ be closed, and let $B$ be compact. Then there is an $f \in X^*$ with $\sup_A f < \inf_B f$.
:::

::: proof
The function $d(x) = \operatorname{dist}(x, A)$ has $|d(x) - d(y)| \le \lVert x - y \rVert$, so it is continuous. It is positive on $B$, since $A$ is closed and $A \cap B = \emptyset$. By the extreme value theorem (@thm:mcont-extreme-value), $d$ has a minimum $2 \delta > 0$ on the compact set $B$.

Let $U = A + B(0, \delta)$ be the set of the points $a + u$ with $a \in A$ and $\lVert u \rVert < \delta$. It is open, as a union of open balls. It is convex, as a sum of two convex sets. It is disjoint from $B$, since each point of $U$ has the distance $< \delta$ from $A$. By @thm:hahn-separation-open there are $f \in X^*$ and $c$ with $f(a) + f(u) < c \le f(b)$ for all $a \in A$, $\lVert u \rVert < \delta$ and $b \in B$. As in that proof, $f \ne 0$. The supremum of $f(u)$ over $\lVert u \rVert < \delta$ is $\delta \lVert f \rVert$. So $\sup_A f \le c - \delta \lVert f \rVert < c \le \inf_B f$.
:::

::: lean thm:hahn-separation-strict
:::

Both conditions of the theorem matter. @fig:hahn-strict shows a case where they hold, and a case of two closed sets where no line separates strictly.

::: figure fig:hahn-strict {fig=n7-hahn-strict width=0.95}
Left: the closed convex set $y \ge \frac12 (x + 0.4)^2 + 0.8$ and a compact disc. A strip of positive width lies between them, through the two nearest points. Right: the closed convex sets $x y \ge 1$ with $x > 0$, and $y \le 0$. They are disjoint, but their distance is $0$, and only the line $y = 0$ separates them.
:::

In the right panel of @fig:hahn-strict, let $f(x, y) = \alpha x + \beta y$ be bounded above on the half-plane $y \le 0$. Then $\alpha = 0$ and $\beta \ge 0$. So $\sup f = 0$ on the half-plane, and $\inf f = 0$ on the other set, along the points $(x, 1/x)$ as $x \to \infty$. Hence no functional separates the two sets strictly.

::: corollary cor:hahn-closed-convex (Closed convex sets)
Let $A$ be a nonempty closed convex subset of a normed space $X$, and let $x_0 \in X$ with $x_0 \notin A$. Then there is an $f \in X^*$ with $\sup_A f < f(x_0)$. So $A$ is the intersection of the closed half-spaces $\{ f \le c \}$ that contain it.
:::

::: proof
Apply @thm:hahn-separation-strict to $A$ and the compact set $B = \{ x_0 \}$. Each closed half-space that contains $A$ contains the intersection. Conversely, a point $x_0 \notin A$ lies outside the half-space $\{ f \le \sup_A f \}$, which contains $A$.
:::

::: lean cor:hahn-closed-convex
:::

## When separation fails

Openness or closedness cannot be dropped, even for a subspace.

::: example ex:hahn-dense-subspace (A dense subspace)
In $\ell^2$, the subspace $c_{00}$ is convex and dense, and $x_0 = (1, \frac12, \frac13, \ldots)$ is not in $c_{00}$. Suppose $f \in (\ell^2)^*$ and $f \le c$ on $c_{00}$. Then $f = 0$ on $c_{00}$, since otherwise $f(t y)$ is unbounded in $t$ for some $y \in c_{00}$. By density $f = 0$ on $\ell^2$. So no closed hyperplane separates $c_{00}$ from $x_0$. The set $c_{00}$ is neither open nor closed.
:::

Convexity cannot be dropped either. @fig:hahn-not-convex shows two pairs of disjoint sets in the plane where no line separates. In the left pair, a disc lies in the hole of a ring. In the right pair, two combs have teeth that interlock.

::: figure fig:hahn-not-convex {fig=n7-hahn-not-convex width=0.95}
Left: a ring and a disc in its hole. Right: two combs with interlocking teeth. In each pair the two sets are disjoint and closed, but no line has one set on each side. In each pair at least one of the two sets is not convex.
:::

## Computing a separating line

In the plane, let $P$ and $Q$ be finite sets. Their convex hulls are compact polygons. The hulls are disjoint exactly when $0$ is not in the set $K$ of the differences $x - y$, with $x$ in the hull of $P$ and $y$ in the hull of $Q$. The set $K$ is the convex hull of the finite set $D = P - Q$. Let $z$ be the point of $K$ nearest to $0$.

If $0 \notin K$, then $z$ lies on the boundary of $K$, so on a segment between two points of $D$. For each $k \in K$ the segment from $z$ to $k$ lies in $K$, so $\lvert z + \lambda (k - z) \rvert^2 \ge \lvert z \rvert^2$ for $0 \le \lambda \le 1$. The derivative at $\lambda = 0$ gives $\langle z, k \rangle \ge \lvert z \rvert^2$. Conversely, if $\langle z, s \rangle \ge \lvert z \rvert^2 > 0$ for each $s \in D$, then the same holds on $K$, and $0 \notin K$. In this case $f(x) = \langle z, x \rangle$ has $f(p) - f(q) \ge \lvert z \rvert^2$ for $p \in P$ and $q \in Q$. This is the proof of @thm:hahn-separation-strict made concrete: $\lvert z \rvert$ is the distance between the two hulls.

::: algorithm alg:hahn-separate (A line between two finite sets of the plane)
1. given finite sets $P$ and $Q$ in $\mathbb{R}^2$
2. let $D$ be the set of the differences $p - q$ with $p \in P$ and $q \in Q$
3. let $z$ be the point nearest to $0$ on all the segments $[s, t]$ with $s, t \in D$
4. if $z = 0$, or $\langle z, s \rangle < \lvert z \rvert^2$ for some $s \in D$, return that the convex hulls meet
5. let $c$ be the midpoint of $\min_P \langle z, p \rangle$ and $\max_Q \langle z, q \rangle$, and return $f(x) = \langle z, x \rangle$ and $c$
:::

```go file=examples/N7/hahnbanach/hahnbanach.go region=separate
var diff []Vec
for _, pi := range p {
    for _, qj := range q {
        diff = append(diff, sub(pi, qj))
    }
}
z = diff[0]
for _, s := range diff {
    for _, t := range diff {
        if w := nearestOnSegment(s, t); dot(w, w) < dot(z, z) {
            z = w
        }
    }
}
zz := dot(z, z)
for _, s := range diff {
    if dot(z, s) < zz*(1-1e-12) {
        return z, 0, false // z is not the nearest point: 0 is in the hull
    }
}
if zz == 0 {
    return z, 0, false
}
minP, maxQ := math.Inf(1), math.Inf(-1)
for _, pi := range p {
    minP = math.Min(minP, dot(z, pi))
}
for _, qj := range q {
    maxQ = math.Max(maxQ, dot(z, qj))
}
return z, (minP + maxQ) / 2, true
```

The test in step 4 uses a relative tolerance of $10^{-12}$, since $z$ is computed in floating point. For $P = \{ (0, 0), (1, 0) \}$ and $Q = \{ (0, 2), (1, 2) \}$ the program returns $z = (0, -2)$ and $c = -2$. So $f(x, y) = -2 y$, and the line $f = c$ is $y = 1$, halfway between the two segments. For the crossing segments $P = \{ (0, 0), (2, 2) \}$ and $Q = \{ (0, 2), (2, 0) \}$ it reports that the hulls meet. With $m$ points in $D$ the program looks at about $m^2$ segments.

::: check chk:hahn-separation
1. Find all the $c$ for which the line $2 x + y = c$ separates the open unit disc from the point $(2, 1)$.
2. Show that two disjoint nonempty closed convex subsets of $\mathbb{R}$ can always be separated strictly. Why does this fail in $\mathbb{R}^2$?
3. In the proof of @thm:hahn-separation-strict, where do we use that $B$ is compact?
:::
