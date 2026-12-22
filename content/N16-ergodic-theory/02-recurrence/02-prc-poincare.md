---
title: Almost every point returns
---

Let $(X, \mathcal{B}, \mu, T)$ be a system (@def:mps-system), so $\mu(X) = 1$ and $\mu(T^{-1}A) = \mu(A)$ for $A \in \mathcal{B}$. A point $x \in A$ returns to $A$ at the time $n \ge 1$ if $T^n x \in A$.

## Poincaré's theorem

Let $B$ be the set of the points of $A$ that never come back to $A$. An orbit cannot be in $B$ at two different times. So the sets $B, T^{-1}B, T^{-2}B, \dots$ are disjoint, as in @fig:prc-poincare. They all have the measure of $B$. If this is positive, the space is too small for them.

::: figure fig:prc-poincare {fig=n16-prc-poincare width=0.9}
What the proof excludes: points $B \subseteq A$ that never return to $A$. The preimages of $B$ are disjoint sets of the same measure. They may meet $A$, but not $B$.
:::

::: theorem thm:prc-poincare (Poincaré's recurrence theorem)
Let $(X, \mathcal{B}, \mu, T)$ be a system and let $A \in \mathcal{B}$. Almost every point of $A$ returns to $A$ infinitely often: there is a null set $Z$ such that for each $x \in A \setminus Z$ we have $T^n x \in A$ for infinitely many $n \ge 1$.
:::

::: proof
The set $B = A \setminus \bigcup_{n \ge 1} T^{-n}A$ is measurable, and it consists of the points of $A$ that never return. Let $0 \le m < n$, and suppose that $x \in T^{-m}B \cap T^{-n}B$. Then $y = T^m x$ is in $B$, and $T^{n-m} y = T^n x$ is in $B \subseteq A$. So $y$ returns to $A$, which is impossible. Hence the sets $T^{-n}B$ with $n \ge 0$ are pairwise disjoint. Each has the measure $\mu(B)$, so $N \mu(B) \le 1$ for each $N$, and $\mu(B) = 0$.

Now let $x \in A$ return only finitely often. Let $n \ge 0$ be the last time with $T^n x \in A$. Then $T^n x \in B$. So $x$ lies in $Z = \bigcup_{n \ge 0} T^{-n}B$, a null set.
:::

The map $T$ need not be invertible, the system need not be ergodic, and the space need not be standard. N10 has a first form for maps of a plane region that keep area (@thm:apm-recurrence). Such a map restricted to the region $D$ keeps the measure $v / v(D)$, so it is a case of our theorem.

The null set cannot be left out. Under the doubling map $x \mapsto 2x \bmod 1$ the point $\frac12$ of $A = [\frac14, \frac34]$ goes to $0$ and stays there, so it never returns.

## Recurrent points

Each set $A$ has its own null set $Z$. If the space has a distance, we want one null set for all small balls. A union of uncountably many null sets can have positive measure, so we use a countable base.

::: corollary cor:prc-recurrent-points (Almost every point is recurrent)
Let $X$ be a compact metric space, let $\mu$ be a probability measure on its Borel sets, and let $T \colon X \to X$ be a Borel map that keeps $\mu$. For almost every $x$ there are times $n_1 < n_2 < \cdots$ with $T^{n_i} x \to x$.
:::

::: proof
The space is separable (@prop:cpt-separable), so it has a countable base $U_1, U_2, \dots$ of open sets (@thm:sax-second-countable). By @thm:prc-poincare there is a null set $Z_j$ such that each point of $U_j \setminus Z_j$ returns to $U_j$ infinitely often. Let $x$ be outside the null set $\bigcup_j Z_j$. For $i \ge 1$ choose a $U_j$ that contains $x$ and lies in the ball with center $x$ and radius $\frac1i$. Infinitely many $n$ have $T^n x \in U_j$, so we can take $n_i > n_{i-1}$ with $d(T^{n_i} x, x) < \frac1i$.
:::

The proof works in each separable metric space, and $T$ need not be continuous. N10 proves that a continuous map of a compact space has a recurrent point (@thm:erg-birkhoff-recurrence). With a measure that $T$ keeps, almost all points are recurrent. This answers the question of @sec:prc-opening: almost every point of the torus comes back as near to its start as we like.

::: pitfall pit:prc-poincare (What the theorem does not say)
The points of $A$ return at different times, so there may be no single $n$ at which more than a small part of $A$ is back in $A$. The theorem also needs a finite measure: for $x \mapsto x + 1$ on the line no point returns to $[0, 1)$. @sec:prc-infinite treats this case.
:::

## A gas in a box

Let $x$ describe the positions and velocities of all molecules of a gas in a closed box. The laws of motion keep a finite measure on the states of a given energy. Let $A$ be the set of the states in which all molecules are in the left half of the box. By the theorem, almost every gas that starts in $A$ will be in $A$ again. In 1896 Zermelo used this as an objection to Boltzmann's theory of heat, in which a gas goes to equilibrium [@zermelo1896]. Boltzmann's answer was the length of the time [@boltzmann1896]. The next section makes this answer exact.

::: check chk:prc-poincare
1. In the proof, where is it used that $\mu(X)$ is finite?
2. Let $T$ be the identity map. What does the theorem say, and what is the set $B$?
3. Give a point of $[0, \frac12)$ whose orbit under the doubling map never returns to $[0, \frac12)$, or show that there is none.
:::
