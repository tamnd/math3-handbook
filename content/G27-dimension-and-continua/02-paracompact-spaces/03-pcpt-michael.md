---
title: Michael's theorem
---

To prove that a regular space is paracompact, it is enough to find refinements that are weaker in one of three ways. This is Michael's theorem of 1953.

## The four conditions

::: theorem thm:pcpt-michael (Michael's theorem) {lean="none: Mathlib has ParacompactSpace but not the weaker refinement conditions; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Let $X$ be a regular space. The following four conditions are equivalent.

1. Each open cover of $X$ has a locally finite open refinement, that is, $X$ is paracompact.
2. Each open cover of $X$ has a refinement that is an open cover and σ-locally finite.
3. Each open cover of $X$ has a refinement that is a cover and locally finite. Its members are arbitrary sets.
4. Each open cover of $X$ has a refinement that is a cover by closed sets and locally finite.
:::

The order of the conditions differs from that of Munkres, who proves the same equivalence [@munkres2000, Lemma 41.3]. Engelking gives it in Section 5.1 [@engelking1989]. Only the step from (3) to (4) uses regularity.

The proof has four steps. The step (1) ⇒ (2) is clear. For (2) ⇒ (3), we cut each member of the $n$-th family by the union of the earlier families. For (3) ⇒ (4), we take closures, and regularity makes them small. For (4) ⇒ (1), we enlarge the closed sets to open ones with a second locally finite closed cover.

::: proof
*(1) ⇒ (2).* A locally finite family is σ-locally finite.

*(2) ⇒ (3).* Let $\mathcal{U}$ be an open cover and $\mathcal{V} = \bigcup_{n \ge 1} \mathcal{V}_n$ an open refinement, with each $\mathcal{V}_n$ locally finite. Put $W_n = \bigcup \mathcal{V}_n$. For $V \in \mathcal{V}_n$ let
$$ V' = V \setminus (W_1 \cup \dots \cup W_{n-1}) , $$
and let $\mathcal{C}$ be the family of all these sets $V'$ (@fig:pcpt-michael). Each $V'$ lies in $V$, so in a member of $\mathcal{U}$. The family covers $X$: for $x \in X$ let $n$ be the least index with $x \in W_n$, and choose $V \in \mathcal{V}_n$ with $x \in V$; then $x \in V'$. It is locally finite: let $x \in X$, and choose $n$ and $V \in \mathcal{V}_n$ with $x \in V$. The open set $V$ lies in $W_n$, so it meets no $V'$ that comes from $\mathcal{V}_m$ with $m > n$. For each $m \le n$ the point $x$ has a neighbourhood $N_m$ that meets only finitely many members of $\mathcal{V}_m$. So $V \cap N_1 \cap \dots \cap N_n$ is a neighbourhood of $x$ that meets only finitely many members of $\mathcal{C}$.

*(3) ⇒ (4).* Let $\mathcal{U}$ be an open cover. For each $x \in X$ choose $U \in \mathcal{U}$ with $x \in U$, and by regularity an open $W_x$ with $x \in W_x \subseteq \overline{W_x} \subseteq U$ (@prop:sax-regular-nbhd). By (3) the open cover $\{ W_x \}$ has a locally finite refinement $\mathcal{C}$. The closures $\overline{C}$ with $C \in \mathcal{C}$ cover $X$, they form a locally finite family by @lem:metz-closure-union, and each $\overline{C}$ lies in some $\overline{W_x}$, so in a member of $\mathcal{U}$.

*(4) ⇒ (1).* Let $\mathcal{U}$ be an open cover, and let $\mathcal{B}$ be a locally finite closed refinement of it, by (4). Each point has an open neighbourhood that meets only finitely many members of $\mathcal{B}$. These neighbourhoods form an open cover; let $\mathcal{C}$ be a locally finite closed refinement of it, again by (4). Then each $C \in \mathcal{C}$ meets only finitely many members of $\mathcal{B}$.

For $B \in \mathcal{B}$ put
$$ E(B) = X \setminus \bigcup \{ C \in \mathcal{C} : C \cap B = \emptyset \} . $$
The union is a union of a locally finite family of closed sets, so it is closed (@lem:metz-closure-union), and $E(B)$ is open. A point of $B$ lies in no $C$ that misses $B$, so $B \subseteq E(B)$. If $C \in \mathcal{C}$ misses $B$, then $C$ also misses $E(B)$.

For each $B$ choose $U(B) \in \mathcal{U}$ with $B \subseteq U(B)$, and put $D(B) = E(B) \cap U(B)$. The sets $D(B)$ are open, they lie in members of $\mathcal{U}$, and they cover $X$, since $B \subseteq D(B)$ and $\mathcal{B}$ covers $X$. It remains to show that the family $(D(B))_{B \in \mathcal{B}}$ is locally finite.

Let $x \in X$. Choose an open neighbourhood $N$ of $x$ that meets only finitely many members $C_1, \dots, C_k$ of $\mathcal{C}$. Since $\mathcal{C}$ covers $X$, we have $N \subseteq C_1 \cup \dots \cup C_k$. If $N$ meets $D(B)$, then some $C_i$ meets $E(B)$, and so $C_i$ meets $B$. Each $C_i$ meets only finitely many $B$. So $N$ meets $D(B)$ for only finitely many $B$.
:::

::: figure fig:pcpt-michael {fig=g27-pcpt-michael width=0.95}
The step (2) ⇒ (3) on a line. Top: the open intervals of $\mathcal{V}_1$, $\mathcal{V}_2$ and $\mathcal{V}_3$, where $\mathcal{V}_1$ does not cover. Bottom: the sets $V'$, where each interval of $\mathcal{V}_n$ loses the part covered by $W_1 \cup \dots \cup W_{n-1}$. The cut sets need not be open, and they still cover the line.
:::

The step (4) ⇒ (1) does not use regularity, so it holds in each space. The step (2) ⇒ (3) makes sets that are not open, and the step (3) ⇒ (4) repairs this with closures, which is where regularity enters.

## A first use

A regular space in which each open cover has a countable subcover is paracompact. Indeed, a countable subcover $\{ U_1, U_2, \dots \}$ is an open refinement, and it is σ-locally finite, since each family $\{ U_n \}$ with one member is locally finite. Condition (2) holds, so the space is paracompact. Section 2.5 applies this to the Sorgenfrey line.

Michael's theorem also shortens the proof of @thm:metz-stone in G1. Its part (b) shows that for each $n$ the sets $V_{\alpha, n}$ form a discrete family, so the refinement is σ-discrete. By condition (2), part (a) and condition 2 of the centres can be left out.

::: check chk:pcpt-michael
1. In the step (2) ⇒ (3), why is the neighbourhood $V \cap N_1 \cap \dots \cap N_n$ needed, and not only $N_n$?
2. Which of the four conditions fail for the space $[0, \omega_1)$ of @prop:pcpt-omega-one, which is regular?
3. Where does the proof of (3) ⇒ (4) use that the closures of a locally finite family form a locally finite family?
:::
