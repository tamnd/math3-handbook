---
title: Towers
---

The columns over $A$ in @fig:prc-kac have different heights. If all had the same height $n$, the space would be a stack of $n$ equal floors, and $T$ would go up one floor at a time. Rokhlin's lemma gives this up to a set of small measure.

An atom of $\mu$ is a set $E$ with $\mu(E) > 0$ whose subsets all have the measure $0$ or $\mu(E)$. If $\mu$ has no atoms, there are sets of small positive measure: a set $E$ with $\mu(E) > 0$ has a subset $E'$ with $0 < \mu(E') < \mu(E)$, one of $E'$ and $E \setminus E'$ has at most half the measure of $E$, and we go on with it.

::: theorem thm:prc-rokhlin (Rokhlin's lemma)
Let $(X, \mathcal{B}, \mu, T)$ be an ergodic system without atoms. Let $n \ge 1$ and $\varepsilon > 0$. Then there is a set $B$ such that $B, T^{-1}B, \dots, T^{-(n-1)}B$ are pairwise disjoint and their union has a measure above $1 - \varepsilon$. If $T$ is invertible, then $B' = T^{-(n-1)}B$ has the pairwise disjoint images $B', TB', \dots, T^{n-1}B'$ with the same union.
:::

The sets are the floors of a **Rokhlin tower** of height $n$. For an invertible $T$ its base is $B'$. The rest of the space is the error set.

*The idea.* Take a small set $A$. Almost every point enters $A$ at some time. We put into $B$ the points for which the time still to go is a positive multiple of $n$. A point that needs at least $n$ steps to $A$ is in $B$ at exactly one of the times $0, \dots, n - 1$.

::: proof
Since $\mu$ has no atoms, there is a set $A$ with $0 < \mu(A) < \frac{\varepsilon}{n}$. Let $E_j$ be the set of the points that enter $A$ for the first time at the time $j \ge 0$, as in @eq:prc-entry-sets. Put
$$ B = \bigcup_{k \ge 1} E_{kn} . $$

*The sets are disjoint.* Suppose that $x \in T^{-i}B \cap T^{-i'}B$ with $0 \le i < i' < n$. Then $y = T^i x$ is in some $E_{kn}$ with $k \ge 1$. Let $s = i' - i$, so $0 < s < n \le kn$. Then the orbit of $T^s y$ enters $A$ first at the time $kn - s$. This is not a multiple of $n$, so $T^s y = T^{i'} x$ is not in $B$.

*They cover almost everything.* The system is ergodic and $\mu(A) > 0$, so almost every $x$ is in some $E_j$ (@thm:mps-ergodic-forms). If $j \ge n$, write $j = kn + i$ with $k \ge 1$ and $0 \le i < n$. Then $T^i x \in E_{kn} \subseteq B$, so $x \in T^{-i}B$. The points that are left have $j < n$. Since $E_j \subseteq T^{-j}A$, their measure is at most $n \mu(A) < \varepsilon$.

If $T$ is invertible, then $T^i B' = T^{-(n - 1 - i)}B$, so the images of $B'$ are the same sets in the opposite order.
:::

Ergodicity gives the entry into $A$, however small $A$ is. The identity map has no tower of height $2$ at all. The lack of atoms gives a small set $A$. For the cyclic permutation of three points a tower of height $2$ covers only two of them. The inverse is used only to turn the tower around: without it the images $T^j B'$ need not be disjoint or measurable, and the preimages are the right floors.

For an invertible $T$ we can also cut the columns of @fig:prc-kac from the bottom into blocks of $n$ floors. The base is the union of the lowest floors of the blocks, and in each column at most $n - 1$ floors are left over. @fig:prc-rokhlin shows this for the golden rotation, $A = [0, 0.1)$ and $n = 6$. The error set is large, because $A$ is not small: the bound is $5 \mu(A) = 0.5$.

::: figure fig:prc-rokhlin {fig=n16-prc-rokhlin width=0.95}
A tower of height $6$ for the golden rotation. (a) The columns over $A = [0, 0.1)$, cut into blocks of six floors. The grey floors are left over. (b) The blocks side by side: six floors of measure $0.1361$, and the error set $E$ of measure $0.1836$.
:::

Join the top floor to the base, and the system looks like a cycle of $n$ points, except on a set of measure at most $\varepsilon + \frac{1}{n}$. Chapter 8 uses this for the entropy, and Chapter 9 to make two systems isomorphic. @exr:prc-aperiodic proves Rokhlin's lemma for each standard system in which almost no point is periodic, ergodic or not.

::: check chk:prc-towers
1. Give a Rokhlin tower of height $2$ for the rotation by $\frac14$ on the circle, with an empty error set. Why does the theorem not apply?
2. Why is $k = 0$ left out in the definition of $B$?
3. Show that the base of a tower of height $n$ has a measure of at most $\frac1n$.
:::
