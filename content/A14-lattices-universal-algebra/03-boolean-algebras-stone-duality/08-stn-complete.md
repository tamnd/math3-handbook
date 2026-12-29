---
title: Complete Boolean algebras
---

A Boolean algebra is *complete* when each subset $M$ has a least upper bound $\bigvee M$. Then $M$ also has a greatest lower bound, the complement of $\bigvee \{a' : a \in M\}$. Power sets are complete, and $\operatorname{FC}(\mathbb{N})$ is not (@sec:stn-opening). In $\mathbb{N}^*$ the set of the even numbers is open, and its closure, which adds $\infty$, is not open. This is the general picture.

::: definition def:stn-extremally-disconnected (Extremally disconnected space) {lean="none: Mathlib has ExtremallyDisconnected at commit fc4f59e577f; the tie waits for Math3/A14/Ch03Stone.lean"}
An **extremally disconnected space** is a topological space in which the closure of each open set is open.
:::

::: proposition prop:stn-complete (Complete algebras) {lean="none: Mathlib has ExtremallyDisconnected and Stonean at commit fc4f59e577f and no form of this result; the tie waits for Math3/A14/Ch03Stone.lean"}
A Boolean algebra $A$ is complete exactly when its Stone space $S(A)$ is extremally disconnected.
:::

::: proof
Write $S = S(A)$ and $\overline{O}$ for the closure of $O$. Recall that $a \le b$ exactly when $\widehat{a} \subseteq \widehat{b}$ (@thm:stn-stone-space).

Let $A$ be complete, let $O$ be open, let $M$ be the set of the $a$ with $\widehat{a} \subseteq O$, and let $s = \bigvee M$. Then $O = \bigcup_{a \in M} \widehat{a} \subseteq \widehat{s}$, and $\widehat{s}$ is closed, so $\overline{O} \subseteq \widehat{s}$. Suppose that $U \in \widehat{s} \setminus \overline{O}$. Some basic set $\widehat{b}$ contains $U$ and misses $O$, and we may replace $b$ by $b \wedge s$. Then $b \ne 0$ and $b \le s$. For each $a \in M$, $\widehat{a} \cap \widehat{b} = \varnothing$, so $a \le b'$. Thus $s \le b'$, and $b = b \wedge s = 0$, which is false. So $\overline{O} = \widehat{s}$, which is open.

Conversely, let $S$ be extremally disconnected and $M \subseteq A$. The set $\overline{O}$ with $O = \bigcup_{a \in M} \widehat{a}$ is clopen, so $\overline{O} = \widehat{s}$ for some $s$. Each $a \in M$ satisfies $\widehat{a} \subseteq \widehat{s}$, so $a \le s$. If $t \ge a$ for all $a \in M$, then $O \subseteq \widehat{t}$, and $\widehat{t}$ is closed, so $\widehat{s} \subseteq \widehat{t}$ and $s \le t$. So $s = \bigvee M$.
:::

The space $\beta \mathbb{N}$ is extremally disconnected, since $\mathcal{P}(\mathbb{N})$ is complete. The Cantor set is not, as the next example shows.

::: example ex:stn-cantor-join (A missing join in the clopen sets of the Cantor set)
For $n \ge 1$ let $P_n = C \cap [2 \cdot 3^{-n}, 3^{-n+1}]$, a piece of level $n$ (@ex:stn-cantor-clopen). These pieces are pairwise disjoint, and $P_n \subseteq [0, 3^{-n+1}]$. Let $M$ be the set of the pieces $P_n$ with $n$ odd. We show that $M$ has no join in $\operatorname{Clop} C$.

Let $K$ be a clopen upper bound of $M$. The points $3^{-n+1}$ with $n$ odd lie in $K$ and tend to $0$. Since $K$ is closed, $0 \in K$. Since $K$ is open, it contains a piece $C \cap [0, 3^{-m}]$, so it contains $P_n$ for each $n > m$. Choose an even $n > m$. The set $K \setminus P_n$ is clopen, and it is again an upper bound of $M$, since $P_n$ misses each member of $M$. It is smaller than $K$. So no upper bound is least, and $\operatorname{Clop} C$ is not complete. By @prop:stn-complete and @thm:stn-recover, the Cantor set is not extremally disconnected. Indeed, the closure of $\bigcup M$ adds the point $0$, and it is not open.
:::

## Regular open sets

Each space gives a complete Boolean algebra. For an open set $O$ of a space $X$, put $O^\perp = X \setminus \overline{O}$, the largest open set disjoint from $O$. Call $O$ *regular open* when $O = O^{\perp\perp}$, that is, when $O$ is the interior of its closure. In $\mathbb{R}$ the set $(0, 1) \cup (1, 2)$ is open and not regular open, since the interior of its closure is $(0, 2)$. Let $\operatorname{RO}(X)$ be the set of the regular open sets.

::: proposition prop:stn-regular-open (The regular open algebra) {lean="none: Mathlib at commit fc4f59e577f has no algebra of regular open sets; the tie waits for Math3/A14/Ch03Stone.lean"}
Let $X$ be a topological space. Then $\operatorname{RO}(X)$, ordered by inclusion, is a complete Boolean algebra. The meet of two elements is $O \cap P$, the join of a family is $(\bigcup_i O_i)^{\perp\perp}$, and the complement of $O$ is $O^\perp$.
:::

::: proof
Let $O$, $P$ and $W$ be open sets.

1. If $O \subseteq P$, then $P^\perp \subseteq O^\perp$, since $\overline{O} \subseteq \overline{P}$.
2. If $O \cap W = \varnothing$, then $O \subseteq W^\perp$, since an open set that misses $W$ misses $\overline{W}$. In particular $O \subseteq O^{\perp\perp}$.
3. $O^{\perp\perp\perp} = O^\perp$. Indeed, (2) for $O^\perp$ gives $O^\perp \subseteq O^{\perp\perp\perp}$, and (1) for $O \subseteq O^{\perp\perp}$ gives $O^{\perp\perp\perp} \subseteq O^\perp$. So each $O^{\perp\perp}$ is regular open.
4. $(O \cup P)^\perp = O^\perp \cap P^\perp$, since $\overline{O \cup P} = \overline{O} \cup \overline{P}$.
5. $O \cap W^{\perp\perp} \subseteq (O \cap W)^{\perp\perp}$. Indeed, the open set $V = O \cap (O \cap W)^\perp$ misses $W$. So $V \subseteq W^\perp$ by (2), and $V \cap W^{\perp\perp} = \varnothing$. Thus $O \cap W^{\perp\perp}$ misses $(O \cap W)^\perp$, and (2) gives the claim.
6. $(O \cap P)^{\perp\perp} = O^{\perp\perp} \cap P^{\perp\perp}$. By (1) used twice, the left side lies in the right side. By (5) used twice, then (1) and (3), $O^{\perp\perp} \cap P^{\perp\perp} \subseteq (O^{\perp\perp} \cap P)^{\perp\perp} \subseteq (O \cap P)^{\perp\perp}$.

For $O, P \in \operatorname{RO}(X)$, (6) gives $(O \cap P)^{\perp\perp} = O \cap P$, so $O \cap P$ is regular open. Let $J = (\bigcup_i O_i)^{\perp\perp}$. It is regular open by (3), and it contains each $O_i$ by (2). If $R \in \operatorname{RO}(X)$ contains each $O_i$, then $J \subseteq R^{\perp\perp} = R$ by (1). So $J$ is the join, and $\operatorname{RO}(X)$ is a complete lattice with least element $\varnothing$ and largest element $X$.

Next, $O^\perp$ is regular open by (3), $O \cap O^\perp = \varnothing$, and by (4) $O \vee O^\perp = (O \cup O^\perp)^{\perp\perp} = (O^\perp \cap O^{\perp\perp})^\perp = \varnothing^\perp = X$. So $O^\perp$ is a complement of $O$.

For distributivity, let $O, P, Q \in \operatorname{RO}(X)$. Then (5) with $W = P \cup Q$ gives
$$ O \cap (P \vee Q) \subseteq ((O \cap P) \cup (O \cap Q))^{\perp\perp} = (O \cap P) \vee (O \cap Q) . $$
The other inclusion holds in each lattice. By @sec:stn-recall, a complemented distributive lattice is a Boolean algebra.
:::

The join in $\operatorname{RO}(X)$ is not the union, and the complement is not the set complement. For a Boolean algebra $A$, the algebra $\operatorname{RO}(S(A))$ is complete, and @exr:stn-completion shows that it contains a copy of $A$.

## Projective spaces

A compact Hausdorff space $P$ is *projective* when it has the following lifting property. For each continuous surjection $f \colon X \to Y$ of compact Hausdorff spaces and each continuous map $g \colon P \to Y$, there is a continuous $k \colon P \to X$ with $f \circ k = g$.

::: theorem thm:stn-gleason (Gleason's theorem) {lean="none: Mathlib has CompHaus.Gleason at commit fc4f59e577f; the tie waits for Math3/A14/Ch03Stone.lean"}
A compact Hausdorff space is projective exactly when it is extremally disconnected.
:::

This book does not prove the theorem. Mathlib proves it as `CompHaus.Gleason` and as `CompactT2.projective_iff_extremallyDisconnected` [@mathlib2026]. The docstring of `CompactT2.ExtremallyDisconnected.projective`, which proves that extremally disconnected spaces are projective, names Theorem 2.5 of Gleason's paper of 1958. Mathlib also proves, as `StoneCech.projective`, that $\beta D$ is projective for each discrete space $D$. Mathlib calls the extremally disconnected compact Hausdorff spaces *Stonean*, and they form its category `Stonean`. By @prop:stn-complete and @exr:stn-ed-zero-dim, these spaces are exactly the Stone spaces of the complete Boolean algebras.

::: check chk:stn-complete

1. Which subsets of a discrete space are regular open?
2. Find $(0, 1)^\perp$ and $((0, 1) \cup (1, 2))^{\perp\perp}$ in $\mathbb{R}$.
:::
