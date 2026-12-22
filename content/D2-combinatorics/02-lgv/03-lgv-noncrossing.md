---
title: When only the identity survives
---

The lemma becomes a counting formula when every nonintersecting family belongs to the identity permutation. In the plane this happens when the sources and the sinks lie in the right order, because two paths that must cross must meet. This section proves this for lattice paths and applies it to two paths, where the determinant gives a strict inequality for binomial coefficients.

## Compatible sources and sinks

::: theorem thm:lgv-noncrossing-count (Counting by a determinant) {lean="none: rests on thm:lgv-lemma"}
Suppose that in the setting of @thm:lgv-lemma every nonintersecting path family has $\sigma = \mathrm{id}$. Then
$$ \det M = \sum_{\mathbf{P}} w(P_1) w(P_2) \cdots w(P_k) , $$
the sum over the lists of paths $P_i$ from $a_i$ to $b_i$ that do not meet. If all weights are 1, $\det M$ is the number of such lists.
:::

::: proof
In @eq:lgv-lemma each term has $\operatorname{sgn} \mathrm{id} = 1$.
:::

The condition holds for lattice paths whose ends lie in the order of @fig:lgv-opening. We list the points from the upper left to the lower right. Points $p_1, \dots, p_k$ in $\mathbb{Z}^2$ are in [southeast order]{.idx} if each $p_{i+1}$ lies weakly to the right of $p_i$ and weakly below it: $x(p_i) \le x(p_{i+1})$ and $y(p_i) \ge y(p_{i+1})$.

::: lemma lem:lgv-crossing (Crossing paths meet) {lean="none: needs planar lattice-path geometry"}
Let $A_1, \dots, A_k$ and $B_1, \dots, B_k$ be two lists of points in southeast order. If $i < j$ and $l < m$, then every lattice path from $A_i$ to $B_m$ meets every lattice path from $A_j$ to $B_l$. So in the lattice with these sources and sinks, every nonintersecting family has $\sigma = \mathrm{id}$.
:::

::: proof
Let $P$ go from $A_i$ to $B_m$ and $Q$ from $A_j$ to $B_l$. Each step raises $s = x + y$ by 1, so a path has one point on each line $x + y = s$ between its ends. For each $s$ in the range of both paths, let $d(s)$ be the value of $x - y$ at the point of $P$ minus its value at the point of $Q$. Both points lie on the line $x + y = s$, so $x - y$ has the parity of $s$ at both, and $d(s)$ is even. A step changes $x - y$ by $\pm 1$, so $d$ changes by $-2$, $0$ or $2$ from $s$ to $s + 1$. And $d(s) = 0$ means that the two paths share the point on the line $x + y = s$.

The common range of $s$ is not empty. From the existence of $Q$ and the order of the sinks, $x(B_m) \ge x(B_l) \ge x(A_j)$. From $P$ and the order of the sources, $y(B_m) \ge y(A_i) \ge y(A_j)$. So $P$ ends on a line $x + y = s$ at or after the start of $Q$, and in the same way $Q$ ends at or after the start of $P$.

At the first common $s$, one path is at its start. Say it is $P$, at $A_i$. The point $q$ of $Q$ there lies weakly above and to the right of $A_j$, so $x(q) \ge x(A_j) \ge x(A_i)$. Two points on one line $x + y = s$ with $x(q) \ge x(A_i)$ have $x - y$ larger or equal at $q$, so $d \le 0$. If the first common $s$ is the start of $Q$ instead, the same argument with $y$ gives $d \le 0$. In the same way, with the sinks in place of the sources, $d \ge 0$ at the last common $s$. So $d$ moves in steps of size at most 2 through even values from $d \le 0$ to $d \ge 0$, and it takes the value 0 on the way.

For the second claim, let $\sigma \ne \mathrm{id}$. Then there are $i < j$ with $\sigma(i) > \sigma(j)$. Put $m = \sigma(i)$ and $l = \sigma(j)$: the paths $P_i$ and $P_j$ meet.
:::

In @fig:lgv-opening the sources and the sinks are in southeast order, so by @thm:lgv-noncrossing-count the number of such families is the determinant of the $3 \times 3$ matrix of binomial coefficients from @eq:lgv-lattice-count. Section 4 shows what these families count.

## Two paths

For $k = 2$ the theorem is a statement about a $2 \times 2$ determinant.

::: proposition prop:lgv-two-paths (Two paths) {lean="none: rests on thm:lgv-lemma"}
Let $A_1, A_2$ and $B_1, B_2$ be in southeast order. The number of pairs of lattice paths, from $A_1$ to $B_1$ and from $A_2$ to $B_2$, that do not meet is
$$ m(A_1, B_1)\, m(A_2, B_2) - m(A_1, B_2)\, m(A_2, B_1) . $$
:::

::: proof
This is @thm:lgv-noncrossing-count with $k = 2$ and @lem:lgv-crossing. As a check by hand, count the pairs that do meet. The tail swap at the first meeting point is a bijection from the meeting pairs $A_1 \to B_1$, $A_2 \to B_2$ to all pairs $A_1 \to B_2$, $A_2 \to B_1$, since the latter always meet by @lem:lgv-crossing. So the meeting pairs number $m(A_1, B_2)\, m(A_2, B_1)$, and the rest is the formula.
:::

A sequence $c_0, c_1, \dots, c_n$ of positive numbers is [log-concave]{.idx} if $c_k^2 \ge c_{k-1} c_{k+1}$ for $0 < k < n$. Then the ratios $c_k / c_{k-1}$ decrease, so the sequence rises and then falls. This gives another proof of @prop:bin-unimodal from D1.

::: proposition prop:lgv-log-concave-binomial (Rows of binomial coefficients are log-concave)
For $n \ge 1$ and $0 \le k \le n$,
$$ \binom{n}{k}^2 - \binom{n}{k-1} \binom{n}{k+1} $$
is the number of pairs of lattice paths that do not meet, from $(0, 1)$ to $(k, n - k + 1)$ and from $(1, 0)$ to $(k + 1, n - k)$. In particular it is positive.
:::

::: proof
Put $A_1 = (0, 1)$, $A_2 = (1, 0)$, $B_1 = (k, n - k + 1)$ and $B_2 = (k + 1, n - k)$. Both lists are in southeast order. Each path from an $A$ to a $B$ has $n$ steps, and by @eq:lgv-lattice-count
$$ m(A_1, B_1) = m(A_2, B_2) = \binom{n}{k} , \quad m(A_1, B_2) = \binom{n}{k+1} , \quad m(A_2, B_1) = \binom{n}{k-1} . $$
So @prop:lgv-two-paths gives the count. One pair that does not meet is $N^{n-k} E^k$ from $A_1$ with $E^k N^{n-k}$ from $A_2$. The first path has $x \le k$ and $y \ge 1$. The second runs along $y = 0$ and then along $x = k + 1$. So they share no point, and the count is at least 1.
:::

::: lean prop:lgv-log-concave-binomial
:::

@fig:lgv-two-paths shows the two kinds of pairs. The proof gives more than the inequality: it counts the difference. A proof by algebra writes $\binom{n}{k-1}\binom{n}{k+1} / \binom{n}{k}^2 = \frac{k (n - k)}{(k + 1)(n - k + 1)} < 1$ in one line, but it does not say what the difference counts. The paths give a proof by counting, and the same method shows that many other sequences are log-concave (@exr:lgv-log-concave).

::: figure fig:lgv-two-paths {fig=d2-lgv-two-paths width=1.0}
The case $n = 6$, $k = 3$. Left: the pair from the proof of @prop:lgv-log-concave-binomial, which does not meet. Right: a pair from $A_1$ to $B_2$ and from $A_2$ to $B_1$, which must meet; the circle marks the meeting point. There are $20^2 - 15 \cdot 15 = 175$ pairs of the first kind.
:::

::: check chk:lgv-noncrossing
1. Count by hand the pairs of paths that do not meet for $n = 2$ and $k = 1$, and compare with $\binom{2}{1}^2 - \binom{2}{0}\binom{2}{2}$.
2. Take $A_1 = (0, 0)$, $A_2 = (2, 0)$, $B_1 = (1, 2)$, $B_2 = (3, 1)$. Are both lists in southeast order? Find the number of pairs that do not meet.
:::
