---
title: "Why not all subsets: the Vitali set"
---

In the finite and the countable models every subset of $\Omega$ is an event. For the uniform probability on $[0, 1]$ we took only the Borel sets. Was this caution needed? Could we give every subset of $[0, 1)$ a probability, with the length of each interval and with countable additivity? In 1905 Giuseppe Vitali showed that we cannot [@vitali1905]. This section gives his proof. The proof uses one tool from set theory, the axiom of choice, and nothing else that is new.

## Shifts on a circle

Think of $[0, 1)$ as a circle of length 1, as for the spinner of @sec:ps-uniform-interval. To turn the circle by $r \in [0, 1)$ moves the point $x$ to $x + r$ when $x + r < 1$, and to $x + r - 1$ when $x + r \ge 1$. For $A \subseteq [0, 1)$ we write $A_r$ for the set of the turned points of $A$. A fair probability should not change when we turn the circle: $\mathbb{P}(A_r) = \mathbb{P}(A)$.

The uniform probability passes this test on the Borel sets. For an interval $[c, d) \subseteq [0, 1)$, the turned set is one interval of the same length, or two intervals $[c + r, 1)$ and $[0, d + r - 1)$ whose lengths add up to $d - c$. So the measure $A \mapsto \mathbb{P}(A_r)$ gives each interval its length. By the uniqueness in @thm:uniform-interval-exists, it is the uniform probability, so $\mathbb{P}(A_r) = \mathbb{P}(A)$ for each Borel set $A$.

## The classes modulo the rationals

Call $x$ and $y$ in $[0, 1)$ equivalent when $x - y$ is rational. This is an [[equivalence-relation]]: $x - x = 0$ is rational, $y - x = -(x - y)$, and a sum of two rationals is rational. The [[equivalence-class]] of $x$ is the set of the points $x + q$ in $[0, 1)$ with $q$ rational. Each class is countable, since $\mathbb{Q}$ is countable. So there are uncountably many classes, because $[0, 1)$ is uncountable and a countable union of countable sets is countable. The classes form a [[partition]] of $[0, 1)$. @fig:ps-vitali shows parts of three classes: the class of $0$, which is $\mathbb{Q} \cap [0, 1)$, the class of $\sqrt2 - 1$ and the class of $\pi - 3$.

::: figure fig:ps-vitali {fig=p1-vitali width=1.0}
The classes of $[0, 1)$ modulo the rationals. The first three rows show some points of three classes, the class of $0$, of $\sqrt2 - 1$ and of $\pi - 3$, for the rationals with denominators up to 6. Each class lies dense in $[0, 1)$. The last row shows the points of a Vitali set $V$ in these three classes: one point from each class, drawn larger in the rows above.
:::

::: definition def:ps-vitali-set (Vitali set)
A **Vitali set** is a set $V \subseteq [0, 1)$ that contains exactly one point of each class: for each $x \in [0, 1)$ there is exactly one $v \in V$ with $x - v \in \mathbb{Q}$.
:::

::: lean def:ps-vitali-set
:::

To get a Vitali set, we choose one point from each of the uncountably many classes at once. The axiom of choice says that such a choice exists. Nobody can write down a Vitali set point by point, and this is a sign of its strange nature.

## The theorem

::: theorem thm:no-uniform-all-subsets (No fair probability on all subsets)
There is no function $\mathbb{P}$ from the family of all subsets of $[0, 1)$ to $[0, 1]$ with the following three properties.

1. $\mathbb{P}([0, 1)) = 1$.
2. $\mathbb{P}$ is countably additive.
3. $\mathbb{P}(A_r) = \mathbb{P}(A)$ for each $A \subseteq [0, 1)$ and each $r \in [0, 1)$.
:::

::: proof
Suppose that such a $\mathbb{P}$ exists, and let $V$ be a Vitali set. Let $r_1, r_2, r_3, \ldots$ be a list of the rationals in $[0, 1)$, without repetition. We show that the turned sets $V_{r_1}, V_{r_2}, \ldots$ are pairwise disjoint and that their union is $[0, 1)$.

Disjoint. Let $y \in V_r \cap V_s$ for rationals $r, s \in [0, 1)$. Then $y = v + r - k = w + s - m$ for some $v, w \in V$ and $k, m \in \{0, 1\}$. So $v - w = s - r + k - m$ is rational, and $v$ and $w$ lie in the same class. The set $V$ has one point in each class, so $v = w$. Then $r - k = s - m$. Since $r$ and $s$ lie in $[0, 1)$, the difference $r - s = k - m$ lies in $(-1, 1)$ and is an integer, so it is 0, and $r = s$.

Union. Let $y \in [0, 1)$, and let $v$ be the point of $V$ in the class of $y$. Then $q = y - v$ is rational and lies in $(-1, 1)$. If $q \ge 0$, then $y = v + q$ with $q \in [0, 1)$, so $y \in V_q$. If $q < 0$, then $y = v + (q + 1) - 1$ with $q + 1 \in [0, 1)$, so $y \in V_{q + 1}$.

Now countable additivity and property 3 give
$$ 1 = \mathbb{P}([0, 1)) = \sum_{k=1}^{\infty} \mathbb{P}(V_{r_k}) = \sum_{k=1}^{\infty} \mathbb{P}(V) . $$
If $\mathbb{P}(V) = 0$, the sum is 0. If $\mathbb{P}(V) > 0$, the sum is infinite. Neither is 1, so no such $\mathbb{P}$ exists.
:::

::: lean thm:no-uniform-all-subsets
:::

The uniform probability satisfies properties 1 to 3 on the Borel sets. So the theorem shows that a Vitali set is not a Borel set, and that the uniform probability cannot be extended to all subsets of $[0, 1)$ in a fair way. This is why the axioms of @sec:ps-axioms speak of a σ-algebra of events, and not of all subsets.

::: example ex:ps-vitali-where (Where the proof uses each axiom)
The proof uses countable additivity in the last line. If we only ask for finite additivity, the argument fails, since the sum has infinitely many terms. The proof uses the axiom of choice to get $V$. Without it, mathematics cannot prove that a Vitali set exists. The proof also uses property 3 for the set $V$, which is not a Borel set.
:::

A non-example: the set $\mathbb{Q} \cap [0, 1)$ is not a Vitali set. It is one whole class, so it has infinitely many points in that class and no point in the others. In @fig:ps-vitali it is the first row, while a Vitali set has one point in each row.

::: pitfall pit:ps-vitali-meaning (Not measurable does not mean probability 0)
A Vitali set does not have the probability 0, and it does not have any other probability: it is not an event. In practice such sets never arise, since every set that we can describe with intervals, limits and countable operations is a Borel set. The lesson is about the frame, not about computation: a model must say which sets are events.
:::

::: check chk:ps-vitali
1. Are $\frac{1}{3}$ and $\frac{5}{6}$ in the same class? Are $\sqrt2 - 1$ and $\sqrt2 - \frac54$?
2. In the proof, where do we use that $V$ has at most one point of each class, and where do we use that it has at least one?
3. Turn the interval $[0.7, 0.9)$ by $r = 0.25$. Which set do you get, and what is its length?
:::
