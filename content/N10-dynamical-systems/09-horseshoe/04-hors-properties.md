---
title: Properties of hyperbolic sets
---

A hyperbolic fixed point has a local stable and a local unstable manifold (@thm:stm-unstable-manifold). A hyperbolic set has them at each of its points, and in the horseshoe they fit together like the lines of a grid. This section states the general result, works it out for the horseshoe, and proves that nearby orbits in a horseshoe separate.

## Local stable and unstable manifolds

For $\varepsilon > 0$ and a point $p$, the *local stable set* and *local unstable set* are
$$ \begin{gathered} W^s_\varepsilon(p) = \{ q : d(f^n(q), f^n(p)) \le \varepsilon \text{ for all } n \ge 0 \} , \\ W^u_\varepsilon(p) = \{ q : d(f^{-n}(q), f^{-n}(p)) \le \varepsilon \text{ for all } n \ge 0 \} . \end{gathered} $$ {#eq:hors-local-sets}

::: proposition prop:hors-local-manifolds (Local manifolds of a hyperbolic set)
Let $\Lambda$ be a hyperbolic set of a $C^1$ diffeomorphism $f$. There is an $\varepsilon > 0$ such that for each $p \in \Lambda$ the set $W^s_\varepsilon(p)$ is a $C^1$ embedded disc through $p$, tangent to $E^s_p$, and $d(f^n(q), f^n(p)) \to 0$ exponentially for each $q$ in it. The same holds for $W^u_\varepsilon(p)$, with $E^u_p$ and $f^{-1}$. The discs depend continuously on $p$.
:::

This is stated without proof; see [@katok1995, Chapter 6]. For a hyperbolic fixed point it is @thm:stm-unstable-manifold, and the proof for a set runs the graph transform of Chapter 3 along the orbit of $p$, with a different splitting at each point. The continuity in $p$ comes from the continuity of the splitting in @thm:hors-hyperbolic.

## Local product structure

::: definition def:hors-local-product (Local product structure)
A hyperbolic set $\Lambda$ has a **local product structure** if there are $\delta, \varepsilon > 0$ such that for all $p, q \in \Lambda$ with $d(p, q) < \delta$ the set $W^s_\varepsilon(p) \cap W^u_\varepsilon(q)$ is a single point, written $[p, q]$, and this point lies in $\Lambda$.
:::

The point $[p, q]$ has the future of $p$ and the past of $q$: its forward orbit follows that of $p$, and its backward orbit follows that of $q$. For the horseshoe all of this is explicit. Use the max norm, and since $f$ is defined only on $S$, take the sets @eq:hors-local-sets among the points whose orbits stay in $S$ as long as they are followed.

::: example ex:hors-local-product (The product structure of the horseshoe)
Let $0 < \varepsilon < \frac13$ and $p = (x_p, y_p) \in \Lambda$. A point $q = (x_q, y_q)$ whose forward orbit stays in $S$ has $x_q \in C$ by @prop:hors-product-cantor. If $x_q \ne x_p$, the first coordinates $T^n(x_q)$ and $T^n(x_p)$ move apart by the factor $3$ while they lie in the same third of $[0, 1]$. Then they lie in different thirds, at a distance at least $\frac13$. So $q \in W^s_\varepsilon(p)$ forces $x_q = x_p$. Conversely, if $x_q = x_p$, the two points lie in the same strips at all times, and the distance of the second coordinates shrinks by the factor $3$ at each step. Hence
$$ W^s_\varepsilon(p) = \{ x_p \} \times \big( [y_p - \varepsilon, y_p + \varepsilon] \cap [0, 1] \big) , \qquad W^u_\varepsilon(q) = \big( [x_q - \varepsilon, x_q + \varepsilon] \cap [0, 1] \big) \times \{ y_q \} , $$
the second by the same argument with $f^{-1}$. If $\lVert p - q \rVert \le \varepsilon$, the two segments meet in the single point
$$ [p, q] = (x_p, y_q) \in C \times C = \Lambda . $$
So $\Lambda$ has a local product structure, with $\delta = \varepsilon$. In codes, by @thm:hors-horseshoe-conjugacy, $[p, q]$ has the code $\ldots q_{-2} q_{-1} . p_0 p_1 \ldots$, the past of $q$ joined to the future of $p$.
:::

Joining the past of one sequence to the future of another is always possible in $\Sigma_2^{\mathbb{Z}}$, and this is why the horseshoe has the structure. Not every hyperbolic set has it. A hyperbolic fixed point together with the orbit of a transverse homoclinic point is a hyperbolic set. Near the fixed point, though, the bracket of two suitable points of the orbit is a new homoclinic point, which is not in the set. The hyperbolic sets with a local product structure are exactly the ones that are the largest invariant set in some neighbourhood of themselves [@katok1995].

## Expansiveness

Points of a horseshoe cannot shadow each other forever: two different orbits come apart, in the future or in the past, by a fixed amount. This is expansiveness (@def:sst-expansive), which Chapter 4 proved for the cat map with the constant $\frac14$ (@prop:sst-expansive).

::: proposition prop:hors-expansive (Horseshoes are expansive)
1. Let $g$ be a homeomorphism of a compact metric space $X$ that is conjugate to the two-sided shift on $\Sigma_N^{\mathbb{Z}}$. Then $g$ is expansive.
2. The horseshoe $f$ on $\Lambda$ is expansive, with every constant $c < \frac13$ in the max norm.
:::

::: proof
1. If $s \ne t$ in $\Sigma_N^{\mathbb{Z}}$ differ at the place $i$, then $\sigma^i(s)$ and $\sigma^i(t)$ differ at the place $0$, so $d(\sigma^i(s), \sigma^i(t)) \ge 1$. Let $h \colon X \to \Sigma_N^{\mathbb{Z}}$ be a conjugacy, with $h \circ g = \sigma \circ h$. Since $X$ is compact, $h$ is uniformly continuous, and there is a $c > 0$ with $d(h(x), h(y)) < 1$ whenever $d(x, y) \le c$. If $d(g^n(x), g^n(y)) \le c$ for all $n \in \mathbb{Z}$, then $d(\sigma^n(h(x)), \sigma^n(h(y))) < 1$ for all $n$, so $h(x) = h(y)$ and $x = y$.
2. Let $p \ne q$ in $\Lambda$. If $x_p \ne x_q$, the argument of @ex:hors-local-product finds an $n \ge 0$ with $\lVert f^n(p) - f^n(q) \rVert \ge \frac13$. If $y_p \ne y_q$, the same argument with $f^{-1}$ finds an $n \le 0$.
:::

Part 1 gives some constant, and part 2 finds a good one. Every hyperbolic set is expansive, by a similar argument with the local manifolds of @prop:hors-local-manifolds in place of the coordinates [@katok1995, Chapter 6]. The constant is close to the $\varepsilon$ of the local manifolds. Two orbits that stay within $\varepsilon$ in the future lie on one local stable manifold, and if they also do so in the past they lie on one local unstable manifold. The two discs meet only at a point.

The last property of hyperbolic sets is that they persist. If $g$ is $C^1$ close to $f$, then $g$ has a hyperbolic set near $\Lambda$ on which it is conjugate to $f$ on $\Lambda$ [@katok1995, Chapter 18]. Section 9.5 proves this for the horseshoe of the Hénon map, where it costs no more than the existence of the horseshoe.

::: check chk:hors-properties
1. Let $p = (0, 0)$ and $q = (\frac{1}{27}, \frac{2}{27})$ in $\Lambda$. Find $[p, q]$ and $[q, p]$, and check that both lie in $\Lambda$.
2. Two points $p$ and $q$ of $\Lambda$ have the same code at the places $-5, \ldots, 5$ and different symbols at the place $6$. Bound $\lVert p - q \rVert$, and show that $\lVert f^6(p) - f^6(q) \rVert \ge \frac13$.
3. Which constants does the proof of part 1 of @prop:hors-expansive give for the shift itself, with $h$ the identity?
:::
