---
title: The monodromy theorem
---

@ex:gz-log-chain shows that a continuation along a closed path can end with new values. This section shows that the values change only when the path cannot be deformed, inside the region of continuation, without moving its ends.

## Paths with fixed end points

Two paths $\gamma_0, \gamma_1 \colon [0, 1] \to U$ from $a$ to $b$ are *homotopic with fixed end points* in $U$ if there is a continuous map $H \colon [0, 1] \times [0, 1] \to U$ with $H(s, 0) = \gamma_0(s)$, $H(s, 1) = \gamma_1(s)$, $H(0, t) = a$ and $H(1, t) = b$. Each $\gamma_t = H(\cdot, t)$ is then a path from $a$ to $b$ in $U$. The closed curves of @def:cint-homotopy move their initial point, and these paths do not. In a simply connected region (@def:cint-simply-connected) any two paths with the same ends are homotopic with fixed end points. The path $\gamma_0$ followed by $\gamma_1$ backwards is a closed curve, and a null-homotopy of it can be changed into such a map $H$.

::: theorem thm:gz-monodromy (Monodromy theorem) {lean="none: rests on thm:gz-uniqueness"}
Let $U$ be a region, and let $(f, D)$ be a function element with its centre $a$ in $U$. Suppose that $(f, D)$ can be continued along every path in $U$ that starts at $a$.

1. Let $\gamma_0$ and $\gamma_1$ be paths in $U$ from $a$ to $b$ that are homotopic with fixed end points in $U$. Then the continuations of $(f, D)$ along $\gamma_0$ and along $\gamma_1$ end with elements that agree near $b$.
2. If $U$ is simply connected, there is a holomorphic function $F$ on $U$ with $F = f$ near $a$.
:::

::: proof
Part 1. By @thm:gz-uniqueness, the continuation along each $\gamma_t$ ends with an element $(g_t, E_t)$ that is unique near $b$. Fix $t$ and a chain for $\gamma_t$. Let $\varepsilon > 0$ be smaller than the distance from each piece $\gamma_t([s_j, s_{j+1}])$ to the complement of its disc $D_j$. If a path $\sigma$ from $a$ to $b$ has $|\sigma(s) - \gamma_t(s)| < \varepsilon$ for all $s$, then the same discs, with the same points $s_j$, form a chain for $\sigma$. So the continuation along $\sigma$ ends with $g_t$ near $b$. The map $H$ is uniformly continuous on the square, so $\gamma_u$ is within $\varepsilon$ of $\gamma_t$ for all $u$ near $t$. Thus the set of $t$ with $g_t = g_0$ near $b$ is open and closed in $[0, 1]$. It contains $0$, so it is $[0, 1]$. @exr:gz-monodromy-proof asks for the details.

Part 2. For $b \in U$ choose a path $\gamma$ from $a$ to $b$, and let $F(b)$ be the value at $b$ of the terminal element of the continuation along $\gamma$. By part 1 and the remark above, $F(b)$ does not depend on the path. Near $b$, the paths that first go to $b$ and then go on along a short segment show that $F$ agrees with the terminal element on a disc about $b$. So $F$ is holomorphic.
:::

Part 2 is the **monodromy theorem** in the form used most often. It gives the same conclusion as @cor:cint-log-simply-connected by another route. On a simply connected region $U$ without $0$, every element of $\log z$ continues along every path, since each disc in $U$ carries a branch. So $\log z$ has a single valued branch on $U$.

## The logarithm and the square root along paths

Let $\gamma$ be a path in $\mathbb{C} \setminus \{0\}$ from $a$ to $b$, and let $L$ be a value of $\log a$. Each element of the continuation of $\log$ along $\gamma$ satisfies $e^{g} = z$, so $g' = \frac{1}{z}$. Hence the terminal value is
$$ \log b = L + \int_\gamma \frac{dz}{z} . $$ {#eq:gz-log-path}
For a closed path the integral is $2\pi i \, n(\gamma, 0)$, by the index of @def:cint-index. @fig:gz-log-paths shows two paths from $1$ to $-1$. The two ends differ by $2\pi i$, since the first path followed by the second backwards goes once around $0$.

::: figure fig:gz-log-paths {fig=n5-gz-log-paths width=0.38}
Two paths from $1$ to $-1$ in $\mathbb{C} \setminus \{0\}$: the upper half of the unit circle and the lower half (dashed). The continuation of the principal logarithm along the upper path ends with the value $i\pi$, and along the lower path with $-i\pi$. The two paths are not homotopic with fixed end points in $\mathbb{C} \setminus \{0\}$.
:::

The two paths are homotopic in $\mathbb{C}$, but the element of $\log$ cannot be continued along paths through $0$. So the hypothesis of @thm:gz-monodromy fails in $\mathbb{C}$, and the theorem applies only in $\mathbb{C} \setminus \{0\}$, which is not simply connected.

For a power $z^\alpha = e^{\alpha \log z}$ (@def:cps-power), the continuation around a closed path multiplies the initial value by $e^{2\pi i \alpha \, n(\gamma, 0)}$. For $\alpha = \frac12$ one turn changes the sign of $\sqrt z$, and two turns bring it back. For $\alpha = \frac13$ three turns are needed. For an irrational $\alpha$ the values never return.

::: example ex:gz-sqrt-two-points (A root with two branch points)
Let $f(z) = \sqrt{1 - z^2}$ with $f(0) = 1$. A turn around $1$ only, and not around $-1$, changes the sign of $\sqrt{1 - z}$ and not of $\sqrt{1 + z}$, so it changes the sign of $f$. A large circle goes around both $1$ and $-1$, and the two signs cancel. So the continuation of $f$ along $C(0, 2)$ returns to $f$. Hence $f$ has a single valued branch on $\mathbb{C} \setminus [-1, 1]$, although this region is not simply connected.
:::

## Riemann surfaces as a picture

Collect all the elements that come from $(f, D)$ by continuation along paths. Two elements with the same centre can differ, as with $\log$. Place each element above its disc, and glue two elements where they are direct continuations of each other. The result is a surface that lies over the plane. Above each point there are as many layers as there are distinct values of the continuations. For $\sqrt z$ there are two layers over $\mathbb{C} \setminus \{0\}$, which cross over each other along a cut. For $\log z$ there are infinitely many layers, which form a spiral staircase over $\mathbb{C} \setminus \{0\}$. On this surface the continued function is single valued. Surfaces of this type are Riemann surfaces, which the volume on geometry treats. This chapter uses them only as a picture.

::: check chk:gz-monodromy
1. Continue $\log z$ from $\log 1 = 0$ along the circle $C(0, 1)$ run twice counterclockwise. Which value does it reach at $1$?
2. Continue $\sqrt z$ from $\sqrt 4 = 2$ along the circle $C(0, 4)$, once counterclockwise. Which value does it reach?
3. Can $\sqrt{z(z - 1)}$ be continued along a circle that contains $0$ and $1$ and return with its first values?
:::
