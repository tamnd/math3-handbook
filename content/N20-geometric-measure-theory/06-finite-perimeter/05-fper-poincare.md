---
title: Two inequalities on balls
---

A set can hide a large part of its boundary outside a ball $B$. How much boundary must it have inside? If $E$ fills one half of $B$, then the boundary in $B$ must separate the two halves. This section makes the statement exact. The result is the main tool for the local study of a set.

For a ball $B$ and $u \in L^1(B)$ let $u_B = \frac{1}{|B|} \int_B u \, dx$ be the mean.

::: theorem thm:fper-poincare (Poincaré inequality for BV functions)
There is a constant $C$ that depends only on $n$, such that for each ball $B$ of radius $r$ in $\mathbb{R}^n$ and each $u \in BV(B)$
$$ \int_B |u - u_B| \, dx \le C r \, |Du|(B) , $$ {#eq:fper-poincare}
and for $n \ge 2$ also
$$ \Big( \int_B |u - u_B|^{n/(n-1)} \, dx \Big)^{(n-1)/n} \le C \, |Du|(B) . $$ {#eq:fper-sobolev-poincare}
:::

::: proof
For $u \in W^{1,1}(B)$ both inequalities are in @cor:esm-sobolev-poincare with $p = 1$, since $|Du|(B) = \int_B |\nabla u|$. For $u \in BV(B)$ take $u_h$ as in @thm:fper-approximation with $U = B$. The means of $u_h$ tend to $u_B$, and a subsequence of $(u_h)$ converges to $u$ almost everywhere. By Fatou's lemma the left side for $u$ is at most the lower limit of the left sides for $u_h$. The right sides tend to $C r |Du|(B)$ and $C |Du|(B)$.
:::

The constant in @eq:fper-sobolev-poincare has no factor $r$. Both sides scale in the same way: if $u_\lambda(x) = u(\lambda x)$, then both get the factor $\lambda^{1 - n}$.

::: theorem thm:fper-relative (Relative isoperimetric inequality)
Let $n \ge 2$. There is a constant $C(n)$ such that for each ball $B \subset \mathbb{R}^n$ and each measurable set $E$
$$ \min \big( |E \cap B|, |B \setminus E| \big)^{(n-1)/n} \le C(n) \, P(E; B) . $$ {#eq:fper-relative}
This is the **relative isoperimetric inequality**.
:::

::: proof
Let $P(E; B) < \infty$, since otherwise there is nothing to show. The two sets $E \cap B$ and $B \setminus E$ have the same perimeter in $B$. So we may assume $m = \frac{|E \cap B|}{|B|} \le \frac12$. The number $m$ is the mean of $1_E$ on $B$, and $1_E - m = 1 - m \ge \frac12$ on $E$. With $q = \frac{n}{n-1}$ the inequality @eq:fper-sobolev-poincare gives
$$ \tfrac12 |E \cap B|^{1/q} \le \Big( \int_B |1_E - m|^q \, dx \Big)^{1/q} \le C \, P(E; B) . $$
So @eq:fper-relative holds with $C(n) = 2C$.
:::

The word *relative* says that we count only the boundary inside $B$, as in @fig:fper-relative (a). The constant does not depend on the radius or on the center. For $n = 1$ the power on the left would be $0$. In place of the theorem we have for an interval $B$: if $E \cap B$ and $B \setminus E$ both have positive measure, then $P(E; B) \ge 1$. This follows from @prop:fper-line.

::: figure fig:fper-relative {fig=n20-fper-relative width=0.95}
(a) A chord with the half-angle $\alpha = 60°$ cuts the disc in two unequal parts. Only the chord counts in $P(E; B)$. (b) The quotient @eq:fper-chord as a function of $\alpha$.
:::

::: example ex:fper-chord (Chords of a disc)
Let $B$ be a disc of radius $r$ in the plane, and let $E$ be the smaller part that a chord cuts off, as in @fig:fper-relative. If the chord is seen from the center under the angle $2\alpha \le \pi$, then $|E| = r^2(\alpha - \sin \alpha \cos \alpha)$ and $P(E; B) = 2r \sin \alpha$. The quotient of the two sides of @eq:fper-relative without the constant is
$$ \frac{|E|^{1/2}}{P(E; B)} = \frac{\sqrt{\alpha - \sin \alpha \cos \alpha}}{2 \sin \alpha} . $$ {#eq:fper-chord}
For a diameter it is $\frac12 \sqrt{\frac\pi2} = 0.6267$. So $C(2)$ cannot be smaller than this number. For short chords the quotient tends to $0$, because a thin part has a small area for its chord. The number does not contain $r$.
:::

If the ball grows to the whole space, the theorem says something about the size of $E$.

::: corollary cor:fper-one-finite (One side is finite)
Let $n \ge 2$ and $P(E) < \infty$. Then $|E| < \infty$ or $|\mathbb{R}^n \setminus E| < \infty$.
:::

::: proof
Let $M = (C(n) P(E))^{n/(n-1)}$. For each $r > 0$ one of the numbers $|E \cap B(0, r)|$ and $|B(0, r) \setminus E|$ is at most $M$. One of the two cases happens for arbitrarily large $r$. In this case the measure of the whole set is at most $M$, because the numbers increase with $r$.
:::

A half-line in $\mathbb{R}$ has the perimeter $1$, so this is false for $n = 1$.

::: check chk:fper-poincare
1. What does @eq:fper-relative say if $P(E; B) = 0$?
2. Is @eq:fper-relative true for the union of two disjoint balls in place of $B$, with some constant?
3. In @ex:fper-chord let $E$ be a small disc inside $B$. What is the quotient?
:::
