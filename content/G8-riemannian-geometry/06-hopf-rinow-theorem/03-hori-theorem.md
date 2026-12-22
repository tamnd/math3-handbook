---
title: The theorem
---

In this section $M$ is a connected Riemannian manifold, so the distance $d$ of @def:tlie-riemannian-distance is defined. We look for a shortest curve from $p$ to $q$. The first task is to find the direction in which it starts.

::: lemma lem:hori-small-sphere (The first step towards q)
Let $p \ne q$ be points of the connected manifold $M$. Let $0 < \delta < d(p, q)$ be so small that $\exp_p$ is a diffeomorphism from an open ball of radius larger than $\delta$ onto a normal ball. Then there is a point $p'$ with
$$ d(p, p') = \delta \qquad \text{and} \qquad d(p', q) = d(p, q) - \delta . $$ {#eq:hori-first-step}
:::

::: proof
Let $S = \{\exp_p v : |v| = \delta\}$. By @thm:rgeo-locally-shortest $S$ is the set of all points with the distance $\delta$ from $p$. It is compact, and $x \mapsto d(x, q)$ is continuous. Let $p'$ be a point of $S$ where this function is least.

Let $c$ be a curve from $p$ to $q$. The function $d(p, c(t))$ is continuous, and it goes from $0$ to $d(p, q) > \delta$. So $c$ meets $S$ at a point $x$. The part of $c$ before $x$ has a length of at least $\delta$, and the part after $x$ has a length of at least $d(x, q) \ge d(p', q)$. The infimum over all $c$ gives $d(p, q) \ge \delta + d(p', q)$. The triangle inequality is the opposite inequality.
:::

@fig:hori-proof (a) shows the point $p'$. The proof of the theorem follows the geodesic from $p$ through $p'$, and shows that it never loses its way.

::: figure fig:hori-proof {fig=g8-hori-proof width=1.0}
The proof of @thm:hori-hopf-rinow. (a) The point $p'$ of the small sphere around $p$ that is nearest to $q$, and the geodesic $\gamma$ through it. (b) The step at $x = \gamma(s)$. If the point $x'$ of the small sphere around $x$ that is nearest to $q$ was not on $\gamma$, the path from $p$ over $x$ to $x'$ would have a corner. But it is a shortest path, and shortest paths have no corners.
:::

::: theorem thm:hori-hopf-rinow (Hopf and Rinow)
Let $M$ be a connected Riemannian manifold with the distance $d$.

1. Let $p \in M$ be a point such that $\exp_p$ is defined on all of $T_pM$. Then for each $q \in M$ there is a geodesic from $p$ to $q$ of the length $d(p, q)$.
2. The following are equivalent.
   - (a) There is a point $p \in M$ such that $\exp_p$ is defined on all of $T_pM$.
   - (b) Each closed and bounded subset of $M$ is compact.
   - (c) $M$ with $d$ is a complete metric space.
   - (d) $M$ is geodesically complete.
:::

This is the **Hopf-Rinow theorem**. If (a) to (d) hold, then part 1 holds for each point $p$. So on a complete connected manifold each two points are joined by a shortest geodesic.

::: proof
*Plan for 1: start in the direction of $p'$, and show that at each time $t$ the distance to $q$ has decreased by $t$.*

Let $q \ne p$ and $r = d(p, q)$. Take $\delta < r$ and $p'$ from @lem:hori-small-sphere. Then $p' = \exp_p(\delta v)$ with $|v| = 1$. The geodesic $\gamma(t) = \exp_p(tv)$ is defined for all $t \ge 0$ by hypothesis. Let
$$ A = \{ t \in [\delta, r] : d(\gamma(t), q) = r - t \} . $$ {#eq:hori-good-times}
We show that $r \in A$. Then $d(\gamma(r), q) = 0$, and $\gamma$ on $[0, r]$ is a geodesic of the length $r$ from $p$ to $q$.

The set $A$ contains $\delta$ by @eq:hori-first-step, so it is not empty. It is closed, since both sides of the equation are continuous in $t$. Let $s$ be its largest element, and suppose that $s < r$. Put $x = \gamma(s)$. Then $d(x, q) = r - s > 0$.

*The step at $x$.* We apply @lem:hori-small-sphere to $x$ and $q$. It gives a $\delta' > 0$ with $\delta' < r - s$ and a point $x'$ with $d(x, x') = \delta'$ and $d(x', q) = r - s - \delta'$. The triangle inequality gives
$$ d(p, x') \ge d(p, q) - d(x', q) = s + \delta' . $$ {#eq:hori-no-corner}
Let $c$ be the curve that follows $\gamma$ from $p$ to $x$ and then the radial geodesic of unit speed from $x$ to $x'$. It is piecewise smooth, it has unit speed, and its length is $s + \delta'$. By @eq:hori-no-corner it is a shortest curve from $p$ to $x'$. By @cor:rgeo-shortest-is-geodesic $c$ is a geodesic. In particular it has no corner at $x$. It starts like $\gamma$, so $c = \gamma$ on $[0, s + \delta']$, and $x' = \gamma(s + \delta')$. Thus $d(\gamma(s + \delta'), q) = r - (s + \delta')$, and $s + \delta' \in A$. This contradicts the choice of $s$. So $s = r$, and 1 is proved.

*(a) implies (b).* Let $K$ be closed and bounded, with $d(p, x) \le R$ for all $x \in K$. By 1 each $x \in K$ is $\exp_p v$ with $|v| = d(p, x) \le R$. So $K$ is a closed subset of $\exp_p(\{|v| \le R\})$. This set is compact as the continuous image of a compact set. Hence $K$ is compact.

*(b) implies (c).* A Cauchy sequence is bounded. Its closure is closed and bounded, so it is compact by (b). So the sequence has a subsequence with a limit, and a Cauchy sequence with such a subsequence converges.

*(c) implies (d).* Let $\gamma$ be a geodesic of unit speed on its largest interval, and let $b$ be the right end. Suppose that $b < \infty$, and let $t_k \to b$ with $t_k < b$. Then $d(\gamma(t_k), \gamma(t_l)) \le |t_k - t_l|$, so $(\gamma(t_k))$ is a Cauchy sequence. By (c) it has a limit $x$. Take $W \ni x$ and $\varepsilon$ from @lem:rgeo-uniformly-normal. For large $k$ we have $y = \gamma(t_k) \in W$ and $b - t_k < \varepsilon$. Since $\exp_y$ is defined on the ball of radius $\varepsilon$ in $T_yM$, the geodesic $\gamma$ runs at least up to the time $t_k + \varepsilon > b$. This contradicts the choice of $b$. For the left end use $\gamma(-t)$. A geodesic of another speed is a change of the parameter, and constant geodesics run for all times.

*(d) implies (a).* This is clear, since $M$ is not empty.
:::

In the proof of 1 we used only geodesics from $p$. The order of the steps is important: a proof of (a) $\Rightarrow$ (d) that takes limits of Cauchy sequences at the start would assume what it has to show.

For surfaces this is @thm:ccs-hopf-rinow, which G3 stated without a proof. The proof above closes this gap.

## Balls

For $r > 0$ the open ball is $B_r(p) = \{x : d(p, x) < r\}$, and the closed ball is $\bar{B}_r(p) = \{x : d(p, x) \le r\}$. In a general metric space $\bar{B}_r(p)$ can be larger than the closure of $B_r(p)$. On the connected manifold $M$ they are equal. Let $d(p, x) = r$ and $0 < \varepsilon < r$. A curve from $p$ to $x$ of a length less than $r + \varepsilon$ has a point $y$ with $d(p, y) = r - \varepsilon$. The rest of the curve is shorter than $2\varepsilon$, so $d(x, y) < 2\varepsilon$ and $y \in B_r(p)$.

Condition (b) holds exactly if all closed balls are compact. In a manifold that is not complete, small closed balls are still compact, but large ones can fail to be. @fig:hori-balls shows this.

::: figure fig:hori-balls {fig=g8-hori-balls width=1.0}
Closed balls around $p$ of the radii $0.5$, $1$ and $1.5$. (a) In the plane each closed ball is compact. (b) In the plane without a point $o$ at the distance $1$ from $p$, the ball of radius $0.5$ is compact. The two larger ones are not: a sequence that converges to $o$ in the plane has no limit in them. The points on the dashed line lie behind $o$, and no shortest curve from $p$ reaches them.
:::

::: pitfall pit:hori-converse (What the theorem does not say)
A shortest geodesic does not have to be the only one: two antipodal points of $S^2$ have infinitely many. A geodesic that runs for all times does not have to be shortest for long. And if each two points have a shortest geodesic, $M$ does not have to be complete, as the open disc shows.
:::

::: check chk:hori-theorem
1. Where does the proof of part 1 use that $\gamma$ runs up to the time $r$?
2. In the punctured plane take $p = (-1, 0)$ and $q = (1, 0)$. Which times $t$ satisfy $d(\gamma(t), q) = 2 - t$ for $\gamma(t) = (-1 + t, 0)$?
3. Is a complete manifold with two components a counterexample to part 1?
:::
