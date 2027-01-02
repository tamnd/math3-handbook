---
title: Paracompact spaces
---

The definition of $\dim$ uses finite covers only. In a paracompact space the same bound on the order holds for all open covers. Dowker proved this, and first for locally finite covers of normal spaces.

## Locally finite covers

A locally finite family is point-finite, so a locally finite open cover of a normal space has an open shrinking (@prop:pcpt-shrinking). The theorem below adds a bound on the order.

::: theorem thm:covd-dowker-normal (Dowker's theorem for normal spaces) {lean="none: Mathlib has no covering dimension; not yet tied"}
Let $X$ be a normal space and $n \ge -1$. The following are equivalent.

1. $\dim X \le n$.
2. Each locally finite open cover of $X$ has an open shrinking of order at most $n$.
3. Each locally finite open cover of $X$ has an open refinement of order at most $n$.
:::

::: proof
1 implies 2. Let $\dim X \le n$ and let $(U_s)_{s \in S}$ be a locally finite open cover. Let $\mathcal{T}$ be the set of finite nonempty subsets of $S$, and for $T \in \mathcal{T}$ put
$$ F_T = \bigcap_{s \in T} \overline{U_s} \ \cap \bigcap_{s \in S \setminus T} (X \setminus U_s) . $$
We check four facts.

1. Each $F_T$ is closed, as an intersection of closed sets, so $\dim F_T \le n$ by @prop:covd-closed.
2. The sets $F_T$ cover $X$. Let $x \in X$ and $T(x) = \{ s : x \in U_s \}$. This set is finite, since the cover is locally finite, and nonempty, since it is a cover. Then $x \in U_s \subseteq \overline{U_s}$ for $s \in T(x)$ and $x \notin U_s$ for $s \notin T(x)$, so $x \in F_{T(x)}$.
3. Each $F_T$ meets $U_s$ only for $s \in T$, since $F_T \subseteq X \setminus U_s$ for $s \notin T$.
4. The family $(F_T)_{T \in \mathcal{T}}$ is locally finite. Let $x \in X$, and let $O$ be an open neighbourhood of $x$ that meets $U_s$ only for $s$ in a finite set $S_0$. For $s \notin S_0$ the open set $O$ misses $U_s$, so it misses $\overline{U_s}$. If $O$ meets $F_T$, then $O$ meets $\overline{U_s}$ for each $s \in T$, so $T \subseteq S_0$. There are finitely many such $T$.

By @lem:covd-locfin-shrink, applied to the closed cover $(F_T)$ and the open cover $(U_s)$, there is an open cover $(V'_s)_{s \in S}$ with $V'_s \subseteq U_s$ and $\operatorname{ord}(V'_s) \le n$. This cover is point-finite, so @prop:pcpt-shrinking gives an open shrinking $(V_s)$ of it. Then $\overline{V_s} \subseteq V'_s \subseteq U_s$, and $\operatorname{ord}(V_s) \le \operatorname{ord}(V'_s) \le n$.

2 implies 3, since a shrinking is a refinement.

3 implies 1. A finite open cover is locally finite. So each finite open cover has an open refinement of order at most $n$, and part 2 of @lem:covd-shrink-order gives $\dim X \le n$.
:::

The statement and this proof follow [@engelking1978, Theorem 3.2.1], where the closed sets $F_T$ appear in the same form. The work is in @lem:covd-locfin-shrink, which changes the cover on one closed set $F_T$ at a time.

## Dowker's theorem for paracompact spaces

::: theorem thm:covd-dowker (Dowker's theorem) {lean="none: Mathlib has ParacompactSpace but no covering dimension; the tie waits for Math3/G27/Ch04Covering.lean"}
Let $X$ be a paracompact Hausdorff space and $n \ge -1$. The following are equivalent.

1. $\dim X \le n$.
2. Each open cover of $X$ has a locally finite open shrinking of order at most $n$.
3. Each open cover of $X$ has an open refinement of order at most $n$.
:::

The plan of the proof: the space is normal by Dieudonné's theorem. Take a locally finite open refinement of the cover. Group its members by a choice of a set of the cover that contains them. The grouped cover is locally finite, and @thm:covd-dowker-normal shrinks it.

::: proof
By @thm:metz-paracompact-normal the space $X$ is normal, so $\dim X$ is defined.

1 implies 2. Let $\dim X \le n$, and let $(U_s)_{s \in S}$ be an open cover. Let $(W_t)_{t \in T}$ be a locally finite open refinement (@def:metz-paracompact). For each $t$ choose $s(t) \in S$ with $W_t \subseteq U_{s(t)}$, and put
$$ W'_s = \bigcup \{ W_t : s(t) = s \} \qquad (s \in S) . $$
The sets $W'_s$ are open, they cover $X$, and $W'_s \subseteq U_s$. The family $(W'_s)_{s \in S}$ is locally finite. Indeed, let $O$ be a neighbourhood of a point that meets $W_t$ only for $t$ in a finite set $T_0$. If $O$ meets $W'_s$, then $O$ meets some $W_t$ with $s(t) = s$, so $s \in s(T_0)$, a finite set. By @thm:covd-dowker-normal the cover $(W'_s)$ has an open shrinking $(V_s)_{s \in S}$ of order at most $n$. Then $\overline{V_s} \subseteq W'_s \subseteq U_s$, so $(V_s)$ is a shrinking of $(U_s)$. It is locally finite because $V_s \subseteq W'_s$.

2 implies 3, since a shrinking is a refinement.

3 implies 1. As in @thm:covd-dowker-normal, part 2 of @lem:covd-shrink-order applies to the finite open covers.
:::

By Stone's theorem (@thm:metz-stone) each metrizable space is paracompact, so the theorem holds for all metric spaces. The Sorgenfrey line is paracompact (@ex:pcpt-sorgenfrey), and @exr:pcpt-sorgenfrey-disjoint gives each open cover of it a refinement by pairwise disjoint open sets, of order $0$. So $\dim \mathbb{R}_{\ell} = 0$ by part 3 of the theorem. @exr:covd-sorgenfrey proves this from the definition.

Paracompactness cannot be dropped from 1 implies 3. A cover of finite order is point-finite, so a space with property 3 has a point-finite open refinement of each open cover. Engelking notes that some normal spaces do not have this property, and that 1 and 3 are not equivalent for some normal spaces [@engelking1978, Section 3.2].

## Ostrand's theorem

A family of order $0$ is a family of pairwise disjoint sets. The union of $n + 1$ such families has order at most $n$, since a point lies in at most one set of each family. The converse holds after a change of the cover.

::: remark rem:covd-ostrand (Ostrand's theorem)
Let $X$ be a normal space and $n \ge 0$. Then $\dim X \le n$ exactly when for each locally finite open cover $(U_s)_{s \in S}$ of $X$ there are $n + 1$ families $\mathcal{V}_i = (V_{i, s})_{s \in S}$ of open sets, $i = 1, \dots, n + 1$, with three properties [@engelking1978, Theorem 3.2.4]. Each $\mathcal{V}_i$ has order at most $0$, $V_{i, s} \subseteq U_s$, and all the sets $V_{i, s}$ together cover $X$. Engelking's notes credit the theorem to Ostrand, who first proved it for metrizable spaces [@engelking1978, notes to Section 3.2], [@ostrand1965]. The title of that paper ties it to Hilbert's thirteenth problem. @exr:covd-ostrand proves the theorem for finite covers.
:::

The bricks of the wall in @fig:covd-opening take three colours so that bricks of one colour do not touch. Take bricks of width $1$, with the rows starting at the points of $\mathbb{Z}$ and of $\mathbb{Z} + \tfrac12$. Give a brick that starts at $x = a$ the colour $2a \bmod 3$, and count a brick cut at the end of the wall from the start of the whole brick. Each colour is a family of order $0$, and the three families cover the wall, as Ostrand's theorem predicts for $n = 2$.

::: check chk:covd-dowker
1. In the proof of @thm:covd-dowker-normal, let $X = \mathbb{R}$ and $U_k = (k - 1, k + 1)$ for $k \in \mathbb{Z}$. Which sets $F_T$ are nonempty?
2. Why is the grouped family $(W'_s)$ in the proof of @thm:covd-dowker locally finite, while the family $(U_s)$ need not be?
3. Where does the proof of @thm:covd-dowker-normal use that the cover is locally finite, and not only point-finite?
:::
