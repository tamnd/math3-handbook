---
title: Two ways not to be a sheaf
---

A presheaf can fail to be a sheaf in two ways: a matching family on a covering sieve has no amalgamation, or it has two. This section shows each fault on the line, and how one construction repairs both.

## A section is missing

For an open set $U \subseteq \mathbb{R}$, let $B(U)$ be the set of the bounded continuous functions $U \to \mathbb{R}$. A restriction of a bounded function keeps its bound, so $B$ is a subpresheaf of the sheaf $C$ of all continuous functions on $\mathsf{Open}(\mathbb{R})$. Two elements of $B(U)$ that agree on each member of an open cover agree at each point. So $B$ is separated.

It is not a sheaf. The intervals $U_n = (-n, n)$ for $n \ge 1$ cover $\mathbb{R}$, and the restrictions of the function $x$ to them form a matching family in $B$. Its only amalgamation in $C(\mathbb{R})$ is $x$, which has no bound, so $B$ lacks this section.

A continuous function on $U$ is *locally bounded*: each point has an open neighborhood on which it is bounded. So each continuous function glues from bounded pieces, and if we add all glued families, $B$ becomes $C$.

## A section too many

Now let $Q(U)$ be the set of the classes of continuous functions on $U$, where $f$ and $g$ lie in one class if $f - g$ has a bound on $U$. A bound on $U$ is a bound on each open $V \subseteq U$, so $Q$ is a presheaf. We write $[f]$ for the class of $f$, and $[f] = 0$ if $f$ has a bound.

On each $U_n$ the function $x$ has the bound $n$, so $[x] \cdot U_n = 0$. So $[x]$ and $0$ have the same restriction to each member of a cover of $\mathbb{R}$, but they differ, since $x$ has no bound on $\mathbb{R}$. Thus $Q$ is not separated: the family $(0)_n$ has two amalgamations.

Each continuous function is locally bounded, so each element of $Q(U)$ is $0$ near each point of $U$. A construction that identifies elements that agree locally must send $Q$ to the presheaf with one element at each stage.

## One repair for both faults

The repair works with families on covers. For a presheaf $P$ and an open set $U$, take all pairs of a covering sieve $S$ of $U$ and a matching family on $S$. Call two such pairs equal if they agree on some covering sieve that lies in both. This new set is $P^+(U)$, the plus construction of Section 3.2.

For $Q$, each pair agrees with the family $0$ on some covering sieve, so $Q^+$ has one element at each stage. For $B$, the pairs are the matching families of bounded functions, and two pairs are equal exactly when they glue to the same continuous function. So $B^+ = C$. The first step repairs the fault of $Q$ and the fault of $B$ at once.

A presheaf can have both faults, and then one step is not enough: the first step makes it separated, and the second adds the missing sections. Section 3.2 gives a presheaf on a space with two points for which this happens. Section 3.3 shows that two steps are always enough. The sites in this chapter are small, as in Chapter 2, and Section 3.2 says where this matters.

::: check chk:shfs-opening
1. Is the function $1/x$ in $B((0, 1))$? Find an open cover of $(0, 1)$ on whose members its restrictions are bounded.
2. In $Q(\mathbb{R})$, is $[\sin x] = 0$? Is $[x^2] = [x]$ in $Q((0, 1))$, and in $Q(\mathbb{R})$?
3. Let $P(U) = \{0, 1\}$ for each open $U \subseteq \mathbb{R}$, also for $U = \varnothing$, with identities as restrictions. The empty family covers $\varnothing$. How many amalgamations does it have, and which fault is this?
:::
