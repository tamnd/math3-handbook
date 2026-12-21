---
title: Sequences and continuity
---

In a metric space a map is continuous exactly when it keeps limits of sequences (@prop:mcont-sequential). In a topological space one half of this survives.

::: proposition prop:tmap-sequential (Continuous maps keep limits)
Let $f \colon X \to Y$ be continuous at $x$, and let $x_n \to x$ in $X$ (@def:tsp-convergence). Then $f(x_n) \to f(x)$.
:::

::: proof
Let $V$ be a neighbourhood of $f(x)$. Some neighbourhood $U$ of $x$ has $f(U) \subseteq V$. There is an $N$ with $x_n \in U$ for $n \ge N$, and then $f(x_n) \in V$ for $n \ge N$.
:::

::: lean prop:tmap-sequential
:::

The converse fails. Its proof in N3 uses the balls of radius $1/n$ about a point, a countable family of neighbourhoods that shrink to the point. Some spaces have no such family.

::: example ex:tmap-cocountable (A map that keeps limits and is not continuous)
Let $\mathbb{R}_c$ be $\mathbb{R}$ with the cocountable topology, and let $\mathbb{R}_d$ be $\mathbb{R}$ with the discrete topology. By @prop:tsp-cocountable-sequences, a sequence converges to $x$ in $\mathbb{R}_c$ exactly when $x_n = x$ for all $n$ from some point on. In $\mathbb{R}_d$ the same holds, since $\{ x \}$ is a neighbourhood of $x$. So the identity map $\mathbb{R}_c \to \mathbb{R}_d$ keeps all limits. It is not continuous: $\{ 0 \}$ is open in $\mathbb{R}_d$, and it is not open in $\mathbb{R}_c$, since its complement is not countable.
:::

@fig:tmap-sequential shows why the sequence $x_n = 1/n$ does not converge to $0$ in $\mathbb{R}_c$: the set of all points other than the $x_n$ is open, it holds $0$, and it holds no $x_n$.

::: figure fig:tmap-sequential {fig=g1-tmap-sequential width=0.95}
Top: the cocountable line. The thick set $U = \mathbb{R} \setminus \{ x_1, x_2, \dots \}$ is open and holds $0$, so $x_n = 1/n$ does not converge to $0$. Bottom: the discrete line, where $\{ 0 \}$ is open. The identity keeps limits, and the preimage of $\{ 0 \}$ is not open.
:::

Two ways out lead on from here. Chapter 6 shows that the converse holds when each point has a countable family of neighbourhoods that test convergence, as in a metric space. Chapter 8 replaces sequences by nets, which are indexed by any directed set, and with nets the converse holds in each space.

::: check chk:tmap-sequences
1. Let $X$ have the discrete topology. Which sequences of $X$ converge? Show that each map from $X$ to a space keeps limits of sequences.
2. Show that a map from $\mathbb{R}_c$ to any space keeps limits of sequences.
:::
