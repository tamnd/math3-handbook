---
title: Two rectangles
---

## A tall and a wide rectangle

In this chapter $\operatorname{vol}$ is Lebesgue measure on $\mathbb{R}^n$, and $A + B = \{ a + b : a \in A, \ b \in B \}$ is the Minkowski sum of @def:cbod-minkowski-sum. For $\lambda \in \mathbb{R}$ the set $\lambda A$ is $\{ \lambda a : a \in A \}$. We start with two rectangles in the plane.

::: example ex:brmk-rectangles (A tall and a wide rectangle)
Let $A = [0, 1] \times [0, 4]$ and $B = [0, 4] \times [0, 1]$, as in @fig:brmk-rectangles. A point of $A + B$ is $(a_1 + b_1, a_2 + b_2)$ with $a_1 \in [0, 1]$, $b_1 \in [0, 4]$, $a_2 \in [0, 4]$ and $b_2 \in [0, 1]$. The sum of two intervals is an interval, $[0, 1] + [0, 4] = [0, 5]$, so
$$ A + B = [0, 5] \times [0, 5] , \qquad \operatorname{vol}(A + B) = 25 . $$
Both rectangles have the area $4$, and $25$ is much more than $4 + 4 = 8$. The square roots give $\sqrt{25} = 5$ against $\sqrt{4} + \sqrt{4} = 4$.
:::

Now take two equal squares $Q = [0, 2]^2$. Then $Q + Q = [0, 4]^2$ has the area $16$, and the square roots give $4 = 2 + 2$. So the square root of the area can add up exactly, while the area itself never does here: $16 > 4 + 4$.

The same holds for every convex body $K$ (@def:cbod-convex-body) and every $\lambda \ge 0$. A point $x + \lambda y$ with $x, y \in K$ is $(1 + \lambda)$ times the convex combination $\frac{1}{1 + \lambda} x + \frac{\lambda}{1 + \lambda} y$ of two points of $K$. So $K + \lambda K \subseteq (1 + \lambda) K$, and $(1 + \lambda) x = x + \lambda x$ gives the reverse inclusion. A dilate by $\lambda$ multiplies the volume by $\lambda^n$ (@prop:omeas-dilation), so
$$ \operatorname{vol}(K + \lambda K)^{1/n} = (1 + \lambda) \operatorname{vol}(K)^{1/n} = \operatorname{vol}(K)^{1/n} + \operatorname{vol}(\lambda K)^{1/n} . $$ {#eq:brmk-homothetic}
A translation does not change a volume, and $(K + x) + (\lambda K + y) = (K + \lambda K) + (x + y)$. So @eq:brmk-homothetic holds for $K + x$ and $\lambda K + y$ as well.

## The n-th root

The aim of the chapter is the inequality
$$ \operatorname{vol}(A + B)^{1/n} \ge \operatorname{vol}(A)^{1/n} + \operatorname{vol}(B)^{1/n} $$ {#eq:brmk-bm}
for nonempty compact sets $A, B \subseteq \mathbb{R}^n$. The sets must be nonempty, since $\varnothing + B = \varnothing$. By @eq:brmk-homothetic the inequality is an equality for two homothetic convex bodies.

Why the root of order $n$? Ask for an inequality $\operatorname{vol}(A + B)^p \ge \operatorname{vol}(A)^p + \operatorname{vol}(B)^p$ with some $p > 0$. The cube $C = [0, 1]^n$ has $C + C = [0, 2]^n$, so the inequality for $A = B = C$ reads $2^{np} \ge 2$, and it fails for $p < 1/n$. For $p > 1/n$ it follows from @eq:brmk-bm. Put $q = np > 1$. For $x, y \ge 0$ with $x + y > 0$ and $s = x/(x + y)$,
$$ x^q + y^q = (x + y)^q \big( s^q + (1 - s)^q \big) \le (x + y)^q , $$
since $s^q \le s$ and $(1 - s)^q \le 1 - s$. With $x = \operatorname{vol}(A)^{1/n}$ and $y = \operatorname{vol}(B)^{1/n}$ this gives the inequality with the power $p$. So the exponent $1/n$ gives the strongest inequality of this form.

## The line

In dimension $1$ the inequality has a proof of three lines, and it shows the main idea: the sum contains a copy of each set, and the two copies overlap in one point only.

::: example ex:brmk-line (Compact sets on the line)
Let $A, B \subseteq \mathbb{R}$ be nonempty and compact. Then $\operatorname{vol}(A + B) \ge \operatorname{vol}(A) + \operatorname{vol}(B)$.

A translation of $A$ or of $B$ moves $A + B$ by the same amount and changes no length. So we may assume $\max A = 0 = \min B$; both exist since the sets are compact. Then $A = A + 0 \subseteq A + B$ and $B = 0 + B \subseteq A + B$. Also $A \subseteq (-\infty, 0]$ and $B \subseteq [0, \infty)$, so $A \cap B \subseteq \{0\}$, a null set. Hence $\operatorname{vol}(A + B) \ge \operatorname{vol}(A \cup B) = \operatorname{vol}(A) + \operatorname{vol}(B)$.
:::

For two intervals $[a, b] + [c, d] = [a + c, b + d]$, and the lengths add up exactly. In dimension $1$ each convex body is an interval, so equality holds for all pairs of convex bodies. Two intervals are always homothetic: $[c, d] = \lambda [a, b] + x$ with $\lambda = (d - c)/(b - a)$ when $a < b$.

::: example ex:brmk-far-intervals (Two far intervals plus a short one)
Let $A = [0, 1] \cup [5, 6]$ and $B = [0, 0.5]$. Then $A + B = [0, 1.5] \cup [5, 6.5]$ has the length $3$, against $\operatorname{vol}(A) + \operatorname{vol}(B) = 2.5$. Each of the two pieces of $A$ grows by the whole length of $B$. With $m$ far pieces the sum gains $m \operatorname{vol}(B)$, which is much more than $\operatorname{vol}(B)$.
:::

::: pitfall pit:brmk-null-set
A set of volume $0$ can make a sum much larger. For $A = \{0, 1\}$ and $B = [0, 1]$ the sum $A + B = [0, 2]$ has the length $2$, while $\operatorname{vol}(A) + \operatorname{vol}(B) = 1$. So the inequality is strict here, although $B$ is a convex body. The case of equality in @sec:brmk-equality is for two convex bodies with interior points.
:::

::: check chk:brmk-opening

1. Find $A + B$ for $A = [0, 2] \times [0, 1]$ and $B = [0, 1] \times [0, 2]$. Compare the square root of its area with the sum of the square roots of the two areas.
2. Find the length of $\{0, 1, 2\} + [0, 1]$.
3. Why does @eq:brmk-bm need nonempty sets?
:::
