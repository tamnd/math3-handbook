---
title: Partitions, lower and upper sums
---

This section makes the staircases of @sec:ri-area precise. Throughout, $a < b$ and $f$ is a bounded function on $[a, b]$: there is a number $B$ with $|f(x)| \le B$ for all $x \in [a, b]$.

::: definition def:ri-partition (Partition of an interval)
A **partition of an interval** $[a, b]$ is a finite set $P = \{x_0, x_1, \dots, x_n\}$ of points with
$$ a = x_0 < x_1 < x_2 < \dots < x_n = b . $$
The intervals $[x_{k-1}, x_k]$ for $k = 1, \dots, n$ are the pieces of $P$, and $\Delta x_k = x_k - x_{k-1}$ is the width of the $k$-th piece.
:::

::: lean def:ri-partition
:::

The widths are positive and add up to the length of the interval: $\Delta x_1 + \dots + \Delta x_n = b - a$, since the sum telescopes. The pieces cover $[a, b]$, and two neighbouring pieces share one end point.

On each piece the set of values $\{f(x) : x_{k-1} \le x \le x_k\}$ is bounded, since $f$ is bounded. By completeness (@def:reals-supremum) it has an infimum and a supremum. We write
$$ m_k = \inf \{ f(x) : x \in [x_{k-1}, x_k] \} , \qquad M_k = \sup \{ f(x) : x \in [x_{k-1}, x_k] \} . $$
Then $-B \le m_k \le M_k \le B$.

::: definition def:lower-sum (Lower sum)
The **lower sum** of $f$ for the partition $P$ is
$$ L(f, P) = \sum_{k=1}^{n} m_k \, \Delta x_k . $$
:::

::: lean def:lower-sum
:::

::: definition def:upper-sum (Upper sum)
The **upper sum** of $f$ for the partition $P$ is
$$ U(f, P) = \sum_{k=1}^{n} M_k \, \Delta x_k . $$
:::

::: lean def:upper-sum
:::

For a positive function, $m_k \Delta x_k$ is the area of a rectangle under the graph over the $k$-th piece, and $M_k \Delta x_k$ is the area of a rectangle that contains the region over the piece. @fig:ri-lower-upper-sums shows both staircases for one partition.

::: figure fig:ri-lower-upper-sums {fig=n1-lower-upper-sums width=1}
The function $f(x) = 1 + 1.6x - 1.05x^2 + 0.18x^3$ on $[0, 4]$ with the partition $\{0, 0.7, 1.6, 2.3, 3.3, 4\}$. (a) Each rectangle has the height $m_k$, the infimum of $f$ on its piece, and the rectangles make the lower sum $L(f, P) \approx 5.19$. (b) Each rectangle has the height $M_k$, the supremum, and they make the upper sum $U(f, P) \approx 6.65$. On $[x_1, x_2]$ the supremum is taken inside the piece, and on $[x_3, x_4]$ the infimum is.
:::

::: example ex:ri-sums-parabola (Sums where the extremes are inside)
Let $f(x) = x^2$ on $[-1, 2]$ and $P = \{-1, 0, 1, 2\}$. On $[-1, 0]$ the values of $x^2$ fill $[0, 1]$, so $m_1 = 0$ and $M_1 = 1$. On $[0, 1]$ again $m_2 = 0$ and $M_2 = 1$, and on $[1, 2]$, $m_3 = 1$ and $M_3 = 4$. All widths are 1, so
$$ L(f, P) = 0 + 0 + 1 = 1 , \qquad U(f, P) = 1 + 1 + 4 = 6 . $$
The value that we expect, $\tfrac83 - (-\tfrac13) = 3$, lies between. The pieces are coarse, so the two sums are far apart.
:::

For each $k$ we have $m \le m_k \le M_k \le M$, where $m$ and $M$ are the infimum and the supremum of $f$ on all of $[a, b]$. Multiply by $\Delta x_k > 0$ and add:
$$ m(b - a) \le L(f, P) \le U(f, P) \le M(b - a) . $$ {#eq:ri-sum-bounds}
So the lower sums and the upper sums of a bounded function are bounded, for all partitions at once.

## Refinements

The sums of @ex:ri-sums-parabola are far apart. More points should bring them closer, and the next definition and lemma make this precise.

::: definition def:refinement (Refinement)
A partition $P'$ of $[a, b]$ is a **refinement** of the partition $P$ when $P \subseteq P'$: each point of $P$ is a point of $P'$. For any two partitions $P$ and $Q$, the union $P \cup Q$ is a refinement of both. We call it the common refinement.
:::

::: lean def:refinement
:::

::: lemma lem:ri-refinement (Refinement moves the sums together)
If $P'$ is a refinement of $P$, then
$$ L(f, P) \le L(f, P') \le U(f, P') \le U(f, P) . $$
:::

::: proof
The middle inequality is part of @eq:ri-sum-bounds for $P'$. For the outer two, suppose first that $P'$ has one point more than $P$: a point $y$ with $x_{k-1} < y < x_k$. All pieces of $P$ except the $k$-th are pieces of $P'$, and they give the same terms in both sums. The $k$-th piece of $P$ becomes the two pieces $[x_{k-1}, y]$ and $[y, x_k]$ of $P'$. Let $M'$ and $M''$ be the suprema of $f$ on these two pieces. Each of the two pieces is a subset of $[x_{k-1}, x_k]$, and the supremum of a subset is at most the supremum of the set, so $M' \le M_k$ and $M'' \le M_k$. Hence
$$ M'(y - x_{k-1}) + M''(x_k - y) \le M_k (y - x_{k-1}) + M_k (x_k - y) = M_k \Delta x_k , $$
and $U(f, P') \le U(f, P)$. For the infima, $m' \ge m_k$ and $m'' \ge m_k$ in the same way, and $L(f, P') \ge L(f, P)$.

A general refinement adds finitely many points, one at a time. Each step keeps both inequalities, so by induction on the number of added points they hold for $P'$.
:::

::: lean lem:ri-refinement
:::

@fig:ri-refinement shows one step of the proof. On the piece $[1, 3]$ the supremum is taken at $1.5$, and the infimum at the end 3. The new point $2.2$ cuts off the part of the piece where the values are low, and it lifts the lower rectangle on the left part. On the right part it lowers the upper rectangle.

::: figure fig:ri-refinement {fig=n1-refinement width=1}
The function $f(x) = 0.8 + 0.9x - 0.3x^2$ on $[0, 3]$. The dark rectangles make the lower sum and the light rectangles reach up to the upper sum. (a) The partition $\{0, 1, 3\}$. (b) The refinement $\{0, 1, 2.2, 3\}$; the dashed lines show the old rectangles over $[1, 3]$. The upper sum falls by $0.1176$ and the lower sum rises by $0.6336$.
:::

The lemma compares a partition with its refinements. The next lemma compares any two partitions, and it is the reason why the definition of the integral in the next section works.

::: lemma lem:ri-lower-upper (Each lower sum is below each upper sum)
For any two partitions $P$ and $Q$ of $[a, b]$,
$$ L(f, P) \le U(f, Q) . $$
:::

::: proof
Let $R = P \cup Q$ be the common refinement. By @lem:ri-refinement, applied to $P$ and $R$ and then to $Q$ and $R$,
$$ L(f, P) \le L(f, R) \le U(f, R) \le U(f, Q) . $$
:::

::: lean lem:ri-lower-upper
:::

The lemma is not obvious from the definitions. For a positive function it says that each inner staircase has a smaller area than each outer staircase, even when the two staircases come from unrelated cuts of $[a, b]$. The proof goes through a third staircase that is finer than both.

::: pitfall pit:ri-infimum-not-value
The infimum $m_k$ need not be a value of $f$ on the piece. For $f(x) = x$ for $0 < x \le 1$ and $f(0) = 1$, the infimum on $[0, \tfrac12]$ is 0, and $f$ never takes the value 0. The definition of the lower sum uses the infimum, not the minimum, and so it works for each bounded function. For a continuous function the extreme value theorem (@thm:extreme-value) makes $m_k$ and $M_k$ values of $f$.
:::

::: check chk:ri-darboux
1. Compute $L(f, P)$ and $U(f, P)$ for $f(x) = 3 - x$ on $[0, 2]$ and $P = \{0, \tfrac12, 2\}$.
2. Add the point 1 to the partition of the first question, and check the inequalities of @lem:ri-refinement.
3. For $P = \{0, \tfrac12, 1\}$ and $Q = \{0, \tfrac13, 1\}$, write the common refinement.
:::
