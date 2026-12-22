---
title: Filtrations and the adic topology
---

Throughout this chapter $A$ is a commutative ring with $1$, $I$ is an ideal of $A$, and $M$ is an $A$-module. We write $I^0 = A$. The submodules $I^nM$ get smaller as $n$ grows. We call two elements close when their difference lies in $I^nM$ for a large $n$.

::: definition def:acmp-filtration (Filtration)
A filtration of an $A$-module $M$ is a chain $M = M_0 \supseteq M_1 \supseteq M_2 \supseteq \cdots$ of submodules. It is an $I$-filtration when $I M_n \subseteq M_{n+1}$ for every $n \ge 0$.
:::

::: lean def:acmp-filtration
:::

The powers of $I$ give the filtration $M_n = I^nM$. A submodule $N \subseteq M$ has two filtrations of this kind: its own powers $I^nN$, and the induced filtration $N \cap I^nM$. Both are $I$-filtrations, and $I^nN \subseteq N \cap I^nM$. How far apart they can be is the subject of @sec:acmp-artin-rees.

## A topology from a filtration

Let $(M_n)$ be a filtration of $M$. A subset $U \subseteq M$ is open when for each $x \in U$ there is an $n$ with $x + M_n \subseteq U$. This defines a topology on $M$. Each coset $x + M_n$ is open, since $y \in x + M_n$ implies $y + M_n = x + M_n$. Its complement is a union of cosets of $M_n$, so the coset is closed too. Addition is continuous, since $(x + M_n) + (y + M_n) \subseteq x + y + M_n$.

::: definition def:acmp-adic-topology (The $I$-adic topology)
The **$I$-adic topology** on an $A$-module $M$ is the topology given by the filtration $M_n = I^nM$. For $M = A$ it is the $I$-adic topology of the ring $A$.
:::

::: lean def:acmp-adic-topology
:::

In $A$ multiplication is continuous as well: $(x + I^n)(y + I^n) \subseteq xy + I^n$. The map $A \times M \to M$ is continuous for the same reason. @fig:acmp-filtration shows the neighbourhoods $I^nM$ of $0$.

::: figure fig:acmp-filtration {fig=a7-acmp-filtration width=0.6}
The submodules $M \supseteq IM \supseteq I^2M \supseteq I^3M$ drawn as shrinking discs around $0$. The points are integers, for $M = \mathbb{Z}$ and $I = (5)$. The number $125$ is nearer to $0$ than $25$, and $25$ is nearer than $5$.
:::

For $A = \mathbb{Z}$ and $I = (10)$, the numbers $9, 99, 999, \dots$ converge to $-1$, since $10^n - 1 - (-1) = 10^n \in I^n$. In $k[x]$ with $I = (x)$, the sums $1 + x + \dots + x^{n-1}$ satisfy $(1 - x)(1 + x + \dots + x^{n-1}) = 1 - x^n$. So they come close to an inverse of $1 - x$, which $k[x]$ does not contain. The next section adds the missing limits.

A limit is unique only if no nonzero element is close to $0$ to every order. Let $K = \bigcap_{n} M_n$. If $x$ and $y$ are different and $x - y \notin K$, then $x - y \notin M_n$ for some $n$, and the open sets $x + M_n$ and $y + M_n$ are disjoint. If $x - y \in K$, then every open set that contains $x$ contains $y$. So the topology is Hausdorff exactly when
$$ \bigcap_{n \ge 0} M_n = 0 . $$ {#eq:acmp-hausdorff}
For the $I$-adic topology this is the condition $\bigcap_n I^nM = 0$, and @sec:acmp-krull-intersection says when it holds. It fails in $\mathbb{Z}/6$ for $I = (3)$, where $I^n = I$ for all $n \ge 1$. It also fails for $I = A \ne 0$, where the only open sets are $\emptyset$ and $A$.

## Stable filtrations

::: definition def:acmp-stable (Stable $I$-filtration)
A **stable $I$-filtration** of $M$ is an $I$-filtration $(M_n)$ for which there is a $c \ge 0$ with $I M_n = M_{n+1}$ for every $n \ge c$.
:::

::: lean def:acmp-stable
:::

Then $M_{n+c} = I^nM_c$ for all $n \ge 0$. The filtration $(I^nM)$ is stable with $c = 0$. In $\mathbb{Z}$ with $I = (2)$, the chain $\mathbb{Z}, \mathbb{Z}, \mathbb{Z}, (2), (4), (8), \dots$ is stable with $c = 2$. The constant chain $M_n = \mathbb{Z}$ is an $I$-filtration that is not stable, and its topology has only two open sets.

::: proposition prop:acmp-same-topology (Stable filtrations give the same topology)
Let $(M_n)$ and $(M'_n)$ be two stable $I$-filtrations of an $A$-module $M$. Then there is a $c \ge 0$ with
$$ M_{n+c} \subseteq M'_n \qquad \text{and} \qquad M'_{n+c} \subseteq M_n \qquad \text{for all } n \ge 0 . $$ {#eq:acmp-bounded}
So both filtrations define the $I$-adic topology of $M$.
:::

::: proof
Choose $c$ so that $I M_n = M_{n+1}$ and $I M'_n = M'_{n+1}$ for all $n \ge c$. Since $I M'_n \subseteq M'_{n+1}$ for all $n$ and $M'_0 = M$, induction gives $I^nM \subseteq M'_n$. So $M_{n+c} = I^nM_c \subseteq I^nM \subseteq M'_n$. The other inclusion holds by symmetry. By @eq:acmp-bounded, each $M'_n$ contains some $M_m$ and conversely, so the open sets are the same. One of the two filtrations can be $(I^nM)$.
:::

::: lean prop:acmp-same-topology
:::

The filtrations differ by a bounded shift of the index, and this is stronger than equality of the topologies. In $\mathbb{Z}$ with $I = (2)$, the chain $M_n = (4^n)$ gives the $I$-adic topology, but no $c$ satisfies $(2^{n+c}) \subseteq (4^n)$ for all $n$.

::: check chk:acmp-topology
1. In $\mathbb{Z}$ with $I = (3)$, which of $27$, $30$ and $80$ is nearest to $-1$?
2. Show that $(M_n)$ with $M_n = (4^n)$ in $\mathbb{Z}$ is not a $(2)$-filtration.
3. Let $I^2 = 0$. Describe the open sets of the $I$-adic topology of $A$.
:::
