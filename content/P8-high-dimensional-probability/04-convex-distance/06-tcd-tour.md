---
title: The shortest tour
---

A drone must visit $N$ random places in a square town and return to its start. How much does the length of the shortest tour vary from one day to the next? The length grows with $N$, but its fluctuations do not.

A tour of the points $x_1, \ldots, x_N$ of $[0, 1]^2$ visits the points in some cyclic order $i_1, i_2, \ldots, i_N, i_1$. Its steps are the distances $\lvert x_{i_{k+1}} - x_{i_k} \rvert$, and its length is their sum. Let $T(x)$ be the least length of a tour. For $N = 1$ it is $0$, and for $N = 2$ it is twice the distance of the points.

Which weights certify that $T(x)$ is large? The convex distance asks for a bound for the sum of the squares of the weights. So we want a tour in which the sum of the squares of the steps is bounded, whatever $N$ is. This is plausible, because $N$ steps of the order $1/\sqrt N$ have a bounded sum of squares.

::: lemma lem:tcd-squares (A tour with small steps) {lean="none: a recursion on triangles in the plane, not in Mathlib"}
All points $x_1, \ldots, x_N \in [0, 1]^2$, with $N \ge 1$, have a tour in which the sum of the squares of the steps is at most $4$.
:::

The proof cuts the square into right triangles again and again. In a right triangle one can go from one end of the hypotenuse to the other through all points, such that the sum of the squares is at most the square of the hypotenuse. This is the theorem of Pythagoras, used once for each cut. @exr:tcd-squares has the steps. The constant $4$ is the best possible: two opposite corners of the square have the only tour with two steps $\sqrt2$.

::: theorem thm:tcd-tour (The length of the shortest tour) {lean="none: rests on thm:tcd-weights"}
Let $X_1, \ldots, X_N$ be independent random points of $[0, 1]^2$, with any laws, and let $M$ be a median of $T(X)$. Then for each $t \ge 0$
$$ \mathbb{P}\big( \lvert T(X) - M \rvert \ge t \big) \le 4e^{-t^2/64} . $$ {#eq:tcd-tour}
:::

If some points of $x$ and $y$ agree, we walk along the best tour of $y$ and make detours to the points of $x$ that are missing. The lengths of the detours are the weights.

::: proof
The function $T$ is continuous, as a minimum of finitely many continuous functions. For each $x \in ([0, 1]^2)^N$ choose a tour of @lem:tcd-squares, and let $s_i(x)$ be the length of the step that arrives at $x_i$ in this tour. Then $\sum_i s_i(x)^2 \le 4$. We show that
$$ T(x) \le T(y) + 2 \sum_{i=1}^N s_i(x) \, \mathbf{1}_{x_i \ne y_i} \qquad \text{for all } y . $$ {#eq:tcd-tour-weights}
So @thm:tcd-weights applies with $\alpha_i = 2s_i$ and $\sigma^2 = 16$, and the two tails give @eq:tcd-tour.

Let $J$ be the set of the indices $i$ with $x_i = y_i$. If $J$ is empty, the right side is at least $\sum_i s_i(x)$. This is the length of one tour of $x$, so it is at least $T(x)$.

Let $J$ be nonempty. Start with a tour of $y$ that has the length $T(y)$. It visits all points $x_i$ with $i \in J$. The chosen tour of $x$ splits into arcs. Each arc starts at a point $x_j$ with $j \in J$, goes through points $x_{i_1}, \ldots, x_{i_m}$ with indices outside of $J$, and ends at the next point with an index in $J$. When the tour of $y$ is at $x_j$, go along the arc as far as $x_{i_m}$ and return the same way. This detour has the length $2(s_{i_1} + \cdots + s_{i_m})$. After all detours we have a closed walk through all points of $x$. Its length is the right side of @eq:tcd-tour-weights.

Now visit the points of $x$ in the order in which the walk reaches them for the first time, and leave out all other stops. By the triangle inequality this tour of $x$ is not longer than the walk.
:::

In this proof the weights change with $x$, and no fixed weights would do. If one point moves, the tour can change by a constant. So bounded differences give only a window of the order $\sqrt N$, and this is the order of the length itself.

::: proposition prop:tcd-tour-mean (The order of the length) {lean="none: a computation with a nearest neighbor"}
Every $x \in ([0, 1]^2)^N$ has $T(x) \le 2\sqrt N$. If the $X_i$ are independent and uniform and $N \ge 2$, then $\mathbb{E} \, T(X) \ge \frac12 \sqrt N$.
:::

The upper bound is @lem:tcd-squares with the Cauchy-Schwarz inequality. For the lower bound compare each step with the distance to the nearest other point (@exr:tcd-tour-mean). @fig:tcd-tour shows both bounds.

::: figure fig:tcd-tour {fig=p8-tcd-tour width=1.0 panels=2}
Left: a tour of $200$ random points, found by local search, with the length TOURLEN. Right: the lengths of the tours that the same search finds for $40$ random sets with $N = 25$, $50$, $100$, $200$ and $400$ points (dots), and the bounds $\frac12 \sqrt N$ and $2 \sqrt N$ of @prop:tcd-tour-mean (dashed).
:::

The search changes a tour as long as a small change makes it shorter. So the lengths in @fig:tcd-tour are upper bounds for $T(X)$. In the samples their standard deviation is TOURSD for the five values of $N$, while their median grows from TOURMED1 to TOURMED2.

Jillian Beardwood, John Halton and John Hammersley proved more about the size. For independent uniform points $T(X)/\sqrt N$ converges to a constant with probability $1$ [@beardwood1959]. No formula for the constant is known.

::: check chk:tcd-tour
1. Let $N = 4$ and let the points be the corners of the square. Find $T(x)$ and the sum of the squares of the steps.
2. Where does the proof of @thm:tcd-tour use that a walk can pass through a point more than once?
3. For a cube $[0, 1]^3$ and $N$ points, which order does a typical step have? Would the sum of the squares stay bounded?
:::
