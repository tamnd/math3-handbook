---
title: The double negation topology
---

Each topos has the operator $\neg\neg$ of @ex:lawt-not-not. Its sheaves form a Boolean topos, and it is the smallest subtopos that keeps the empty object. On a space it keeps the regular open sets, and on a poset it gives the dense topology that forcing uses.

::: definition def:lawt-double-negation (Double negation topology) {lean="none: this chapter has no Lean ties"}
The operator $\neg\neg \colon \Omega \to \Omega$ is the **double negation topology** of $\mathcal{E}$. A subtopos $\mathsf{Sh}_j(\mathcal{E})$ is *dense* if the initial object $0$ is a $j$-sheaf.
:::

By @prop:etop-internal-heyting, $\chi_{\neg A} = \neg \chi_A$, so the closure of $A \le X$ for $\neg\neg$ is $\neg\neg A$, computed in the Heyting algebra $\operatorname{Sub}(X)$. We use three facts that hold in each Heyting algebra $H$. First, $a \le \neg\neg a$, since $a \wedge \neg a \le 0$. Second, $\neg$ reverses the order, so $\neg\neg\neg a \le \neg a$, and the first fact for $\neg a$ gives $\neg\neg\neg a = \neg a$. Third, $\neg (a \vee b) = \neg a \wedge \neg b$: since $x \wedge {-}$ is a left adjoint, it keeps joins, so $x \wedge (a \vee b) = 0$ exactly when $x \wedge a = 0$ and $x \wedge b = 0$.

::: theorem thm:lawt-double-negation (Double negation gives a Boolean topos) {lean="none: this chapter has no Lean ties"}
1. The topos $\mathsf{Sh}_{\neg\neg}(\mathcal{E})$ is Boolean.
2. For a sheaf $S$, its subobjects in $\mathsf{Sh}_{\neg\neg}(\mathcal{E})$ are the regular elements $A = \neg\neg A$ of $\operatorname{Sub}(S)$. Meets and negations are those of $\operatorname{Sub}(S)$, and the join of $A$ and $B$ is $\neg\neg (A \vee B)$.
:::

::: proof
The inclusion is a right adjoint, so it keeps monos. So the subobjects of $S$ in the sheaf topos are the subobjects in $\mathcal{E}$ that are sheaves. These are the closed subobjects, by items 3 and 4 of @prop:lawt-sheaf-facts, that is, the $A$ with $\neg\neg A = A$.

The meet $A \wedge B$ is a pullback, and limits of sheaves are sheaves, so it is the meet in both posets. By the second fact, $\neg A$ is regular. For a regular $C$, $C \wedge A = 0$ exactly when $C \le \neg A$, so $\neg A$ is the negation among regular elements. Let $A, B$ be regular. For a regular $C$, $A \vee B \le C$ implies $\neg\neg (A \vee B) \le \neg\neg C = C$, and $\neg\neg (A \vee B)$ is regular. So $\neg\neg (A \vee B)$ is the least regular upper bound of $A$ and $B$. This proves item 2.

For item 1, by the third fact and $A \wedge \neg A = 0$,
$$ \neg\neg (A \vee \neg A) = \neg (\neg A \wedge \neg\neg A) = \neg 0 = S . $$
So $A$ has the complement $\neg A$ in the sheaf topos, as @def:etop-boolean asks.
:::

The proof is the finite part of @prop:gtop-regular-elements, done in $\operatorname{Sub}(S)$, which need not be a frame. For a Boolean $\mathcal{E}$, $\neg\neg = 1_\Omega$ by @thm:etop-boolean-forms, and the theorem gives $\mathcal{E}$ back. For the trivial topos it gives the trivial topos, which is Boolean.

## The smallest dense subtopos

::: proposition prop:lawt-dense (Dense subtoposes) {lean="none: this chapter has no Lean ties"}
For an operator $j$ on $\mathcal{E}$, these conditions are equivalent.

1. $\mathsf{Sh}_j(\mathcal{E})$ is dense.
2. $j \bot = \bot$.
3. $j \le \neg\neg$.

So $\mathsf{Sh}_{\neg\neg}(\mathcal{E})$ is the smallest dense subtopos of $\mathcal{E}$.
:::

::: proof
The map $\bot \colon 1 \to \Omega$ classifies $0 \le 1$, so (2) says that $0$ is closed in $1$. The object $1$ is a sheaf, as the limit of the empty diagram (@prop:lawt-sheaf-facts). If $0$ is a sheaf, it is closed in the separated object $1$ by item 4. If $0$ is closed in $1$, it is a sheaf by item 3. So (1) $\Leftrightarrow$ (2).

(3) $\Rightarrow$ (2): $j \bot \le \neg\neg \bot = \bot$. (2) $\Rightarrow$ (3): let $A \le X$. Closure keeps meets and is inflationary, so
$$ \overline{A} \wedge \neg A \le \overline{A} \wedge \overline{\neg A} = \overline{A \wedge \neg A} = \overline{0} . $$
Since $X \times {-}$ is a left adjoint, $X \times 0 \cong 0$, so $0 \le X$ is the pullback of $0 \le 1$. Closure commutes with pullback (@thm:lawt-closure), so $\overline{0} \le X$ is the pullback of the closure of $0$ in $1$, which is $0$ by (2). So $\overline{A} \le \neg\neg A$ for each $A$, and $j \le \neg\neg$. The last claim follows from @lem:lawt-order.
:::

The trivial subtopos of $\top \, !_\Omega$ is dense only when $\mathcal{E}$ is trivial, since then $\top = \bot$.

## Posets, graphs and the plane

::: example ex:lawt-poset-not-not (Double negation on a poset)
Let $P$ be a poset and $p \in P$. In $\mathsf{PSh}(P)$ the subobjects of $\mathsf{y}(p)$ are the sieves on $p$ (@def:pshf-sieve), as in Section 1.4. For a sieve $S$, the set $\{ q \le p : \text{no } r \le q \text{ lies in } S \}$ is a sieve that misses $S$, and each sieve that misses $S$ lies in it. So it is $\neg S$. By @thm:lawt-grothendieck, $S$ covers $p$ for $\neg\neg$ when $\neg\neg S$ is maximal, that is, when $\neg S = \varnothing$. This says that each $q \le p$ has some $r \le q$ in $S$. So $\neg\neg$ is the dense topology of @def:gtop-dense. The subobjects of $1$ are the down-sets $U$ of $P$, and the $\neg\neg$-sheaves among them are the regular down-sets $U = \neg\neg U$. They form a complete Boolean algebra (@prop:gtop-regular-elements). The down-sets are the open sets of a topology on $P$, and this algebra is the algebra $\operatorname{RO}(P)$ of regular open sets of the volume F9.
:::

::: example ex:lawt-graphs-not-not (Double negation on graphs)
For $\neg\neg$ on graphs, only the sieve $\{s, t\}$ on $E$ covers besides the maximal sieves (@ex:lawt-graph-operators). A matching family on $\{s, t\}$ in a graph $F$ is a pair of vertices $(x, y)$, and an amalgamation is an edge from $x$ to $y$. So $F$ is a sheaf exactly when there is exactly one edge from each vertex to each vertex, a loop at each vertex included. Such a graph is fixed by its set of vertices, so $\mathsf{Sh}_{\neg\neg} \simeq \mathsf{Set}$, a Boolean topos. The empty graph is a sheaf, as @prop:lawt-dense predicts.
:::

@fig:lawt-slit shows the closure of an open set of the plane for $\neg\neg$.

::: example ex:lawt-slit (The regular hull of a slit disk)
Let $D$ be the open unit disk in $\mathbb{R}^2$, let $L = [0, 1) \times \{0\}$ be a slit, and let $D'$ be the closed disk with center $(-1/2, 0)$ and radius $1/4$. Let $U = D \setminus (L \cup D')$. In $\mathsf{Sh}(\mathbb{R}^2)$, $\neg U$ is the interior of the complement of $U$. The slit has no interior, and each point of the unit circle is near points of $U$. So $\neg U = (\mathbb{R}^2 \setminus \overline{D}) \cup \operatorname{int} D'$. Its complement is $\overline{D} \setminus \operatorname{int} D'$, with the interior
$$ \neg\neg U = D \setminus D' . $$
The closure fills the slit, which has no interior, and keeps the hole $D'$, which has interior.
:::

::: figure fig:lawt-slit {fig=f10-lawt-slit width=0.8}
The slit disk $U$ on the left and its regular hull $\neg\neg U$ on the right. The slit is filled in, and the closed disk $D'$ stays out. The program computes $\neg U$ and $\neg\neg U$ as interiors of complements on a grid. It checks that $\neg\neg U$ contains no grid point of $D'$ and each grid point of the slit away from the unit circle.
:::

::: check chk:lawt-double-negation
Which of the four operators on graphs of @ex:lawt-graph-operators give dense subtoposes? Use condition 2 of @prop:lawt-dense.
:::
