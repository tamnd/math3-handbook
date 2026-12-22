---
title: Disjoint occurrence
---

Two increasing events are at least as likely together as apart. Ask instead that they occur on disjoint sets of points. Then the probability drops below the product.

## The disjoint occurrence of two events

::: definition def:corr-disjoint-occurrence (Disjoint occurrence)
Let $n \ge 0$, and let $\mathcal{A}, \mathcal{B}$ be families of subsets of $[n]$. A set $S \subseteq [n]$ lies in $\mathcal{A} \square \mathcal{B}$ when there are disjoint sets $K, L \subseteq [n]$ such that every $T$ with $T \cap K = S \cap K$ lies in $\mathcal{A}$, and every $T$ with $T \cap L = S \cap L$ lies in $\mathcal{B}$. The family $\mathcal{A} \square \mathcal{B}$ is the *disjoint occurrence* of $\mathcal{A}$ and $\mathcal{B}$.
:::

::: lean def:corr-disjoint-occurrence
:::

The points of $K$ certify that $S$ lies in $\mathcal{A}$, whatever the other points do, and the points of $L$ certify $\mathcal{B}$. Always $\mathcal{A} \square \mathcal{B} \subseteq \mathcal{A} \cap \mathcal{B}$; take $T = S$. If $\mathcal{A} = \mathcal{P}([n])$, then $K = \emptyset$ works, and $\mathcal{A} \square \mathcal{B} = \mathcal{B}$.

For up-sets, $S \in \mathcal{A} \square \mathcal{B}$ exactly when $S$ holds disjoint sets $K \in \mathcal{A}$ and $L \in \mathcal{B}$. Indeed, if $K$ certifies $\mathcal{A}$, then $T = S \cap K$ shows $S \cap K \in \mathcal{A}$. Conversely, if $K \subseteq S$ lies in $\mathcal{A}$, then each $T$ with $T \cap K = K$ holds $K$ and lies in $\mathcal{A}$. The package uses this form, and tests each split of $S$ into $K$ and $S \setminus K$.

::: example ex:corr-box-sizes (Two pairs out of four points)
Let $n = 4$ and let $\mathcal{A}$ be the up-set of the sets with at least $2$ elements. A set lies in $\mathcal{A} \square \mathcal{A}$ when it holds two disjoint sets of size $2$, so $\mathcal{A} \square \mathcal{A} = \{[4]\}$. Under the uniform measure $\mu(\mathcal{A}) = 11/16$, and $\mu(\mathcal{A} \square \mathcal{A}) = 1/16 \le (11/16)^2$, while $\mu(\mathcal{A} \cap \mathcal{A}) = 11/16$.
:::

## The inequality of van den Berg and Kesten

::: theorem thm:corr-bk (The inequality of van den Berg and Kesten) {lean="none: the van den Berg-Kesten inequality is not in Mathlib; the proof is long"}
Let $n \ge 0$, let $p = (p_1, \dots, p_n)$ with each $p_i$ in $[0, 1]$, and let $\mathcal{A}, \mathcal{B}$ be up-sets of subsets of $[n]$. Then
$$ \mu_p(\mathcal{A} \square \mathcal{B}) \le \mu_p(\mathcal{A}) \, \mu_p(\mathcal{B}) . $$ {#eq:corr-bk}
:::

J. van den Berg and H. Kesten proved the theorem in 1985 [@vandenbergkesten1985]. We do not prove it here. The test of the package checks @eq:corr-bk on $300$ random pairs of up-sets with random product measures, for $n \le 7$.

The two authors asked whether @eq:corr-bk holds for all families, not only for up-sets. D. Reimer proved this in 2000 [@reimer2000], so the inequality holds for any two events of a product measure. The book does not give his proof. For an up-set and a down-set, $\mathcal{A} \square \mathcal{B} = \mathcal{A} \cap \mathcal{B}$ (@chk:corr-bk), so Reimer's theorem contains @prop:corr-decreasing for families.

## Crossings of a box

P3 opened each edge of an $L \times L$ grid of points with probability $p$ and asked whether an open path crosses from the left side to the right side (@ex:indep-percolation). With seed $8$ and $400$ samples, it found the fraction $0.527$ of crossings for $p = 1/2$ and $L = 10$.

Let $H$ be the event that an open crossing exists. It is increasing in the set of the open edges, and $H \square H$ is the event that two crossings exist with no common edge. By @thm:corr-bk, two edge-disjoint open crossings exist with probability at most $\mathbb{P}(H)^2$. For @fig:corr-bk a program finds the largest number of edge-disjoint open crossings as a largest flow, by augmenting paths with capacity $1$ on each open edge.

::: figure fig:corr-bk {fig=d4-corr-bk width=1}
One sample of bond percolation on the $10 \times 10$ grid of points with $p = 1/2$ (seed 13); the open edges are gray. Two open crossings from the left side to the right side, in two colors, share no edge. In $1000$ samples (seed 5), $541$ have an open crossing and $111$ have two edge-disjoint ones, and $0.111 \le 0.541^2 \approx 0.293$, as @thm:corr-bk says.
:::

The estimate $0.541$ agrees with the estimate $0.527$ of P3 within the sampling error; the standard errors are about $0.016$ and $0.025$. The bound $0.293$ is far from $0.111$. Crossings of boxes are the main tool of the proof by H. Kesten in 1980 that the critical probability of bond percolation on $\mathbb{Z}^2$ is $1/2$ [@kesten1980].

::: check chk:corr-bk
1. Let $\mathcal{A}$ be an up-set and $\mathcal{D}$ a down-set. Show that $\mathcal{A} \square \mathcal{D} = \mathcal{A} \cap \mathcal{D}$. Hint: for $S \in \mathcal{A} \cap \mathcal{D}$, take $K = S$ and $L = [n] \setminus S$.
2. Let $n = 3$, $\mathcal{A} = \{S : 1 \in S\}$ and $\mathcal{B} = \{S : 2 \in S\}$. Find $\mathcal{A} \square \mathcal{B}$, and compare $\mu_p(\mathcal{A} \square \mathcal{B})$ with $\mu_p(\mathcal{A}) \, \mu_p(\mathcal{B})$.
3. For which up-sets $\mathcal{A}$ is $\mathcal{A} \square \mathcal{A} = \mathcal{A}$?
:::
