---
title: The Minkowski functional
---

The geometric form of the Hahn-Banach theorem separates convex sets by hyperplanes. To reach it from the analytic form, we need a sublinear functional made from a convex set. Minkowski found it: measure each vector by the factor that blows up the set until it contains the vector.

## Absorbing and balanced sets

::: definition def:hahn-absorbing (Absorbing and balanced sets)
Let $C$ be a subset of a real vector space $X$. The set $C$ is **absorbing** if for each $x \in X$ there is a $t > 0$ with $x \in t C$. The set $C$ is **balanced** if $\lambda C \subseteq C$ for each real $\lambda$ with $|\lambda| \le 1$.
:::

::: lean def:hahn-absorbing
:::

An absorbing set contains $0$, by the case $x = 0$. Let $C$ be convex and absorbing. If $x \in t C$ and $s \ge t$, then $x/s = (t/s)(x/t) + (1 - t/s) \, 0$ is a convex combination of two points of $C$, so $x \in s C$. Hence the set of the $t > 0$ with $x \in t C$ is an interval that runs to $\infty$. A convex set with $0 \in C$ is balanced exactly when $C = -C$.

In a normed space, each set $C$ that contains a ball $B(0, r)$ is absorbing, since $x \in t C$ for $t > \lVert x \rVert/r$. The unit ball of a norm is convex, absorbing and balanced. A triangle in $\mathbb{R}^2$ with $0$ inside is convex and absorbing, but not balanced. A segment with the midpoint $0$ in $\mathbb{R}^2$ is convex and balanced, but not absorbing.

## The Minkowski functional

::: definition def:hahn-gauge (Minkowski functional)
Let $C$ be a convex absorbing subset of a real vector space $X$. The **Minkowski functional** of $C$ is
$$ p_C(x) = \inf \{ t > 0 : x \in t C \} . $$
It is also called the gauge of $C$.
:::

::: lean def:hahn-gauge
:::

::: proposition prop:hahn-gauge (Properties of the Minkowski functional)
Let $C$ be a convex absorbing subset of a real vector space $X$.

1. The functional $p_C$ is sublinear, and $p_C \ge 0$.
2. $\{ x : p_C(x) < 1 \} \subseteq C \subseteq \{ x : p_C(x) \le 1 \}$.
3. Let $X$ be a normed space, and let $C$ be open with $B(0, r) \subseteq C$. Then $p_C(x) \le \lVert x \rVert/r$, the bound $|p_C(x) - p_C(y)| \le \lVert x - y \rVert/r$ holds, and $C = \{ x : p_C(x) < 1 \}$.
4. If $C$ is balanced, then $p_C$ is a seminorm.
5. If $C$ is the open or the closed unit ball of a norm, then $p_C$ is this norm.
:::

::: proof
1. Each $x$ lies in $t C$ for all large $t$, so $p_C(x)$ is a real number $\ge 0$. For $s > 0$, $x \in t C$ exactly when $s x \in s t C$, so $p_C(s x) = s \, p_C(x)$. Also $p_C(0) = 0$, since $0 \in t C$ for each $t > 0$. Let $x, y \in X$ and $\varepsilon > 0$. By the remark after @def:hahn-absorbing, $x \in s C$ with $s = p_C(x) + \varepsilon$ and $y \in t C$ with $t = p_C(y) + \varepsilon$. Then
$$ x + y = (s + t) \Big( \frac{s}{s + t} \cdot \frac{x}{s} + \frac{t}{s + t} \cdot \frac{y}{t} \Big) \in (s + t) C , $$
since $C$ is convex. So $p_C(x + y) \le p_C(x) + p_C(y) + 2 \varepsilon$ for each $\varepsilon > 0$.
2. If $p_C(x) < 1$, then $x \in t C$ for some $t < 1$, and so $x \in 1 \cdot C$. If $x \in C$, then $t = 1$ is in the set of the definition, so $p_C(x) \le 1$.
3. For $s > \lVert x \rVert/r$ the vector $x/s$ lies in $B(0, r) \subseteq C$, so $p_C(x) \le s$. Hence $p_C(x) \le \lVert x \rVert/r$. By part 1, $p_C(x) \le p_C(y) + p_C(x - y) \le p_C(y) + \lVert x - y \rVert/r$, and the same with $x$ and $y$ exchanged. Let $x \in C$. Since $C$ is open, $(1 + \varepsilon) x \in C$ for some $\varepsilon > 0$. Then $p_C(x) \le 1/(1 + \varepsilon) < 1$. With part 2, $C = \{ p_C < 1 \}$.
4. If $C$ is balanced, then $-C = C$, so $p_C(-x) = p_C(x)$. With part 1, $p_C(t x) = |t| \, p_C(x)$ for all real $t$, and $p_C$ is a seminorm.
5. For the open ball, $x \in t C$ exactly when $\lVert x \rVert < t$. For the closed ball, $x \in t C$ exactly when $\lVert x \rVert \le t$. In both cases the infimum of these $t > 0$ is $\lVert x \rVert$.
:::

::: lean prop:hahn-gauge
:::

Part 3 says that the boundary of an open convex $C$ is the level set $p_C = 1$. For a vector $x$ with $p_C(x) > 0$, the ray from $0$ through $x$ leaves $C$ at the point $x/p_C(x)$. So $p_C(x)$ is the length of $x$ in the unit of the ray from $0$ to the boundary.

::: example ex:hahn-gauge-triangle (The gauge of a triangle)
Let $C$ be the triangle in $\mathbb{R}^2$ with the corners $(-1, -1)$, $(2, -1)$ and $(-1, 2)$. It is the set of the $(x, y)$ with $x \ge -1$, $y \ge -1$ and $x + y \le 1$. Then $t C$ is given by $x \ge -t$, $y \ge -t$ and $x + y \le t$, so
$$ p_C(x, y) = \max(-x, -y, x + y) . $$
This maximum is never negative. For $v = (1, \frac12)$ we get $p_C(v) = \frac32$, and the ray from $0$ through $v$ leaves $C$ at $v/p_C(v) = (\frac23, \frac13)$, on the side $x + y = 1$. For $-v$ we get $p_C(-v) = 1$, so $p_C$ is not even, and it is not a seminorm. @fig:hahn-gauge shows three level sets.
:::

::: figure fig:hahn-gauge {fig=n7-hahn-gauge width=0.5}
The triangle $C$ with the corners $(-1, -1)$, $(2, -1)$ and $(-1, 2)$ is the sublevel set $p_C \le 1$. The level sets $p_C = \frac12$ and $p_C = \frac32$ are the boundaries of the triangles $\frac12 C$ and $\frac32 C$. The point $v = (1, \frac12)$ lies on $p_C = \frac32$, and the ray from $0$ through $v$ meets the boundary of $C$ at $(\frac23, \frac13)$.
:::

## Computing the gauge of a polygon

The method of @ex:hahn-gauge-triangle works for each convex polygon with $0$ inside. Each edge from a corner $v$ to the next corner $w$, in counterclockwise order, lies on a line $\langle a, x \rangle = b$. Here $a = (w_2 - v_2, v_1 - w_1)$ is a normal that points out of $C$, and $b = \langle a, v \rangle > 0$, since $0$ lies inside. The polygon is the set where $\langle a_i, x \rangle \le b_i$ for each edge $i$, and $t C$ is the set where $\langle a_i, x \rangle \le t b_i$. So $p_C(x) = \max_i \langle a_i, x \rangle / b_i$, and this number is $\ge 0$.

::: algorithm alg:hahn-gauge (The gauge of a convex polygon)
1. given the corners $v_1, \dots, v_N$ of a convex polygon $C$, in counterclockwise order around a point $0$ inside $C$, and a point $x$
2. for each $i$, let $w$ be the corner after $v = v_i$, let $a_i = (w_2 - v_2, v_1 - w_1)$ and $b_i = \langle a_i, v \rangle$
3. return the largest of $0$ and the numbers $\langle a_i, x \rangle / b_i$
:::

```go file=examples/N7/hahnbanach/hahnbanach.go region=gauge
g := 0.0
n := len(corners)
for i := range corners {
    v, w := corners[i], corners[(i+1)%n]
    a := Vec{w[1] - v[1], v[0] - w[0]} // the outer normal of the edge
    b := dot(a, v)                     // b > 0 since 0 is inside
    g = math.Max(g, dot(a, x)/b)
}
return g
```

For the triangle of @ex:hahn-gauge-triangle the three edges give $(a_i, b_i) = ((0, -3), 3)$, $((3, 3), 3)$ and $((-3, 0), 3)$. So the program computes $\max(-y, x + y, -x)$, as in the example. The number $0$ in step 3 changes nothing when $0$ lies inside $C$. It only protects the program from a list of corners that does not surround $0$.

::: check chk:hahn-minkowski
1. Find the Minkowski functional of the disc of radius $2$ about $0$ in $\mathbb{R}^2$, and of the half-plane $\{ (x, y) : x < 1 \}$.
2. For the triangle of @ex:hahn-gauge-triangle, find $p_C(-2, 3)$, and the point where the ray from $0$ through $(-2, 3)$ leaves $C$.
3. Is the open disc of radius $1$ about $(\frac12, 0)$ absorbing in $\mathbb{R}^2$? Is it balanced?
:::
