---
title: Neighbourhoods and sequences
---

In this section $X$ is a topological space.

::: definition def:tsp-neighbourhood (Neighbourhood)
A set $N \subseteq X$ is a **neighbourhood** of a point $x$ when there is an open set $U$ with $x \in U \subseteq N$.
:::

::: lean def:tsp-neighbourhood
:::

A neighbourhood need not be open, as in @fig:tsp-neighbourhoods. In a metric space, $N$ is a neighbourhood of $x$ exactly when it contains a ball $B(x, r)$.

::: figure fig:tsp-neighbourhoods {fig=g1-tsp-neighbourhoods width=0.9}
Left: an open set $U$ with $x \in U \subseteq N$, so $N$ is a neighbourhood of $x$. Right: the closed square $S$ is not a neighbourhood of a point $x$ of its edge, since each disc about $x$ leaves $S$.
:::

A set $U$ is open exactly when it is a neighbourhood of each of its points. If $U$ is open, take $U$ itself. Conversely, choose for each $x \in U$ an open $U_x$ with $x \in U_x \subseteq U$. Then $U$ is the union of the sets $U_x$, so it is open.

Let $\mathcal{N}(x)$ be the family of the neighbourhoods of $x$. It has four properties.

1. $X \in \mathcal{N}(x)$, and $x \in N$ for each $N \in \mathcal{N}(x)$.
2. If $N \in \mathcal{N}(x)$ and $N \subseteq M$, then $M \in \mathcal{N}(x)$.
3. If $N, M \in \mathcal{N}(x)$, then $N \cap M \in \mathcal{N}(x)$.
4. Each $N \in \mathcal{N}(x)$ contains an $M \in \mathcal{N}(x)$ that is a neighbourhood of each of its points.

For property 3, intersect the two open sets; for property 4, take $M$ to be the open set $U$ of the definition. Conversely, families with these four properties come from exactly one topology, so a topology can also be given by its neighbourhoods. Hausdorff started from neighbourhoods in this way (@exr:tsp-hausdorff-axioms).

## Convergent sequences

::: definition def:tsp-convergence (Convergent sequence)
A sequence $(x_n)$ in $X$ **converges** to a point $x$ when for each neighbourhood $N$ of $x$ there is an $n_0$ with $x_n \in N$ for all $n \ge n_0$. Then $x$ is a **limit** of the sequence, and we write $x_n \to x$.
:::

::: lean def:tsp-convergence
:::

In a metric space each ball about $x$ is a neighbourhood, and each neighbourhood contains a ball, so this is @def:mtop-limit. In a general space limits need not be unique. In the indiscrete topology the only neighbourhood of each point is $X$, so each sequence converges to each point. In the Sierpiński space the constant sequence $1, 1, 1, \dots$ converges to $1$ and to $0$.

Half of @thm:mtop-closed-sequential holds in each space. Let $F$ be closed, $x_n \in F$ for each $n$ and $x_n \to x$. If $x \notin F$, then $X \setminus F$ is a neighbourhood of $x$ that contains no $x_n$. So $x \in F$. The other half fails.

::: proposition prop:tsp-cocountable-sequences (Sequences in the cocountable topology)
Give $\mathbb{R}$ the cocountable topology. A sequence converges to $x$ exactly when $x_n = x$ for all large $n$.
:::

::: proof
A sequence that is constant from some point on converges. Conversely, let $x_n \to x$. The set $C = \{ x_n : x_n \ne x \}$ is countable, so $U = \mathbb{R} \setminus C$ is open, and $x \in U$. So $x_n \in U$ for all large $n$, and then $x_n = x$.
:::

So in this space each set $A$ contains the limits of the sequences in $A$. The closed sets, however, are $\mathbb{R}$ and the countable sets, and $[0, 1]$ is not closed. Its closure is $\mathbb{R}$, since each nonempty open set has a countable complement and meets $[0, 1]$. Sequences do not find the closure here. Chapter 8 replaces them by nets and filters, which do.

::: check chk:tsp-neighbourhoods
1. In $\mathbb{R}$, is $[0, 1]$ a neighbourhood of $1/2$? Of $1$? Is $\mathbb{Q}$ a neighbourhood of $0$?
2. Find all limits of the sequence $0, 1, 0, 1, \dots$ in the Sierpiński space.
3. In the discrete topology, which sequences converge?
:::
