---
title: Compact spaces
---

An open cover of a topological space $X$ is a family of open sets whose union is $X$, as in @def:cpt-open-cover. A subcover is a part of the family that is still a cover.

::: definition def:tcpt-compact (Compact space)
A topological space $X$ is **compact** when each open cover of $X$ has a finite subcover. A subset $K$ of $X$ is compact when it is compact as a subspace.
:::

::: lean def:tcpt-compact
:::

For a metric space this is @def:cpt-compact. A subset $K$ of $X$ is compact exactly when each family of open sets of $X$ whose union contains $K$ has a finite part whose union contains $K$. Indeed, the open sets of the subspace $K$ are the sets $U \cap K$ with $U$ open in $X$ (@def:spq-subspace). So compactness of a subset does not depend on the space around it, as in @prop:cpt-intrinsic.

Some examples:

- A finite space is compact, since it has only finitely many open sets. So is each space with only finitely many open sets, such as an indiscrete space.
- A discrete space is compact exactly when it is finite: the points form an open cover, and no proper part of it is a cover.
- In the cofinite topology each subset $A$ is compact. Take an open cover of $A$ and one set $U$ of it that meets $A$. Then $A \setminus U$ is finite, and finitely many more sets of the cover hold it.
- The interval $[0, 1]$ is compact by @thm:cpt-heine-borel, and $\mathbb{R}$ is not: the intervals $(-n, n)$ cover it, and finitely many of them cover only a bounded set.
- In the Sorgenfrey line the set $[0, 1]$ is not compact. The sets $[0, 1 - 1/n)$ with $n \ge 2$ and $[1, 2)$ are open and cover $[0, 1]$. The point $1$ lies only in $[1, 2)$, and finitely many of the other sets miss each point of an interval $(1 - 1/m, 1)$.

Covers by open sets turn into families of closed sets when we take complements. A family of sets has the finite intersection property when each finite part of it has a nonempty intersection (@def:cpt-fip). @fig:tcpt-fip shows such a family.

::: figure fig:tcpt-fip {fig=g1-tcpt-fip width=0.75}
Four closed sets $F_1, \dots, F_4$ of a disc. Each two, and each three, of them meet, and all four have the shaded point in common. In a compact space this always happens for a family with the finite intersection property.
:::

::: theorem thm:tcpt-fip (Compactness by closed sets)
A topological space $X$ is compact exactly when each family of closed sets of $X$ with the finite intersection property has a nonempty intersection.
:::

::: proof
Let $\mathcal{F}$ be a family of closed sets, and let $\mathcal{U}$ be the family of their complements, which are open. By De Morgan's laws, $\bigcap \mathcal{F} = \varnothing$ exactly when $\mathcal{U}$ covers $X$. A finite part of $\mathcal{F}$ has an empty intersection exactly when the matching part of $\mathcal{U}$ covers $X$. So the statement "each open cover has a finite subcover" says that a family of closed sets with an empty intersection has a finite part with an empty intersection. That is the contrapositive of the statement of the theorem.
:::

::: lean thm:tcpt-fip
:::

As an example, the closed sets $[n, \infty)$ of $\mathbb{R}$ have the finite intersection property and an empty intersection. This is one more proof that $\mathbb{R}$ is not compact.

::: check chk:tcpt-covers
1. Is the Sierpiński space compact? Is $\mathbb{N}$ with the cofinite topology compact?
2. Show that $\mathbb{Z}$, as a subspace of $\mathbb{R}$, is not compact.
3. Use @thm:tcpt-fip to show that in a compact space each decreasing sequence $F_1 \supseteq F_2 \supseteq \cdots$ of nonempty closed sets has a nonempty intersection.
:::
