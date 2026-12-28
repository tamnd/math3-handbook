---
title: The socle decides
---

Let $G$ be a primitive group with a normal subgroup $N \ne 1$. A point stabilizer $G_x$ is a maximal subgroup of $G$. The subgroup $N_x = N \cap G_x$ need not be maximal in $N$. But it is maximal in a weaker sense, and this weaker sense is exactly what we need. This section makes it precise.

## A subgroup that the stabilizer respects

Look at $G = S_5 \wr S_2$ on the 25 cells again, with $N = A_5 \times A_5$ and $x = (0, 0)$. Here $N_x = A_4 \times A_4$, and this group is not maximal in $N$, since $A_4 \times A_5$ lies between. But the reflection $s$ fixes $x$, and conjugation by $s$ turns $A_4 \times A_5$ into $A_5 \times A_4$. The intermediate group is destroyed by an element of $G_x$.

A subgroup $J$ of $N$ is called *$G_x$-invariant* if $gJg^{-1} = J$ for all $g \in G_x$. The group $N_x$ is $G_x$-invariant, because $N$ is normal in $G$. The next lemma compares the groups between $N_x$ and $N$ with those between $G_x$ and $G$, see @fig:onan-socle.

::: lemma lem:onan-maximal-invariant (Primitivity from a normal subgroup) {lean="none: not in Mathlib"}
Let $G$ act transitively on $X$ with $|X| \ge 2$. Let $N$ be a normal subgroup of $G$ that is transitive on $X$, and let $x \in X$.

1. The map $J \mapsto JG_x$ is a bijection from the $G_x$-invariant subgroups $J$ with $N_x \le J \le N$ to the subgroups $H$ with $G_x \le H \le G$. Its inverse is $H \mapsto H \cap N$.
2. $G$ is primitive on $X$ if and only if $N_x$ is maximal among the $G_x$-invariant subgroups of $N$ other than $N$.
3. Let $N$ be regular on $X$. Then $G$ is primitive if and only if $1$ and $N$ are the only $G_x$-invariant subgroups of $N$.
4. Suppose that $N$ is the direct product of nonabelian simple normal subgroups $T_1, \dots, T_k$. Then $G$ permutes these groups by conjugation, and $G_x$ gives the same permutations of them as $G$.
:::

::: proof
Since $N$ is transitive, $G = NG_x$ by @lem:prim-transitive.

1. If $J$ is $G_x$-invariant, then $JG_x = G_xJ$ is a subgroup, and it contains $G_x$. An element of $JG_x \cap N$ is a product $jg$ with $j \in J$ and $g \in G_x$. Here $g = j^{-1}(jg)$ lies in $N$, so $g \in N_x \le J$. Hence $JG_x \cap N = J$. Conversely, let $G_x \le H \le G$ and $J = H \cap N$. As $N$ is normal in $G$ and $G_x \le H$, the group $J$ is $G_x$-invariant, and it contains $N_x$. An element $h \in H$ is a product $h = ng$ with $n \in N$ and $g \in G_x \le H$. So $n = hg^{-1} \in H \cap N = J$, and $H = JG_x$.
2. By @cor:prim-maximal $G$ is primitive if and only if $G_x$ and $G$ are the only subgroups that contain $G_x$, where $G_x \ne G$ because $|X| \ge 2$. By part 1 this says that $N_x$ and $N$ are the only $G_x$-invariant subgroups between $N_x$ and $N$, and $N_x \ne N$.
3. This is part 2 with $N_x = 1$, because each subgroup of $N$ contains $1$.
4. By part 2 of @thm:prim-minimal-normal the groups $T_i$ are the only minimal normal subgroups of $N$. (The proof there uses only that they are simple and not abelian, and not that they are isomorphic.) So conjugation by $g \in G$ permutes them. An element of $N$ maps each $T_i$ to itself. As $G = NG_x$, each permutation of the factors that comes from $G$ comes from $G_x$ already.
:::

::: figure fig:onan-socle {fig=a15-onan-socle width=0.85}
Subgroups of a primitive group $G$ with a transitive normal subgroup $N$. Lines go up from a subgroup to a larger one. An invariant group $J$ between $N_x$ and $N$ on the left would give the group $JG_x$ between $G_x$ and $G$ on the right. For a primitive group there is no such $J$ except $N_x$ and $N$.
:::

Part 2 gives a tool that we use again and again. Let $G$ be primitive, and let $J \le N$ be any $G_x$-invariant subgroup. If $J$ contains $N_x$, then $J = N_x$ or $J = N$. If $J$ does not contain $N_x$, we can still use the group $JN_x$. It is $G_x$-invariant, so $J \le N_x$ or $JN_x = N$.

::: pitfall pit:onan-not-maximal (Maximal among the invariant subgroups)
In general $N_x$ is not a maximal subgroup of $N$. For a regular $N$ we have $N_x = 1$, and $1$ is maximal in $N$ only if $N$ has prime order. The plane over $\mathbb{F}_5$ is an example: $V$ has six subgroups of order 5, and $\mathrm{GL}_2(5)$ leaves none of them in place.
:::

The hypothesis that $N$ is transitive is necessary. It holds for each normal subgroup $N \ne 1$ of a primitive group (@thm:prim-normal-transitive). When we want to prove that a group is primitive, we must check it first.

## The group inside the automorphisms of its socle

Let $G$ be primitive and let $N = \operatorname{Soc}(G)$ be nonabelian. By @thm:prim-two-minimal there are two cases. Either $N$ is the only minimal normal subgroup, or $N = M \times C$ with two isomorphic minimal normal subgroups. In both cases $N = T_1 \times \dots \times T_k$, where all $T_i$ are isomorphic to one nonabelian simple group $T$. For the rest of the chapter $T$ and $k$ have this meaning.

::: proposition prop:onan-embedding (The socle controls the group) {lean="none: not in Mathlib"}
Let $G$ be primitive with nonabelian socle $N \cong T^k$. Then $C_G(N) = 1$. Conjugation embeds $G$ in $\operatorname{Aut}(N) \cong \operatorname{Aut}(T) \wr S_k$. So $|G| \le |\operatorname{Aut}(T)|^k \, k!$.
:::

::: proof
If $N$ is the only minimal normal subgroup, then $C_G(N) = 1$ by @thm:prim-two-minimal, since $N$ is not abelian. If there are two, $M$ and $C$, then $C_G(M) = C$ and $C_G(C) = M$. So $C_G(N) = C \cap M = 1$. The kernel of $G \to \operatorname{Aut}(N)$ is $C_G(N)$. The structure of $\operatorname{Aut}(N)$ is @thm:gfit-power.
:::

So for a given socle there are only finitely many groups, whatever the set $X$ is. In the example of the 25 cells $\operatorname{Aut}(T) = S_5$ and $k = 2$, and $G = S_5 \wr S_2$ is the largest possible group.

## Three shapes of the stabilizer

Let $p_i \colon N \to T_i$ be the projection to the factor $T_i$, and let $R_i = p_i(N_x)$. Suppose that $N$ is the only minimal normal subgroup. Then $G$, and so $G_x$, permutes $T_1, \dots, T_k$ transitively. The group $N_x$ is $G_x$-invariant, so $G_x$ permutes the groups $R_1, \dots, R_k$ in the same way. Hence one of three things happens for all $i$ at once:

- $R_i = 1$. Then $N_x = 1$, and $N$ is regular.
- $1 \ne R_i \ne T_i$. Then $R_1 \times \dots \times R_k$ is a $G_x$-invariant subgroup of $N$, not equal to $N$, and it contains $N_x$. By @lem:onan-maximal-invariant it is equal to $N_x$. So $N_x$ is a product of subgroups of the factors.
- $R_i = T_i$. Then $N_x$ maps onto every factor, but it is not $N$.

The second shape is $A_4 \times A_4$ in our example. In the third shape $N_x$ lies across the factors, as the diagonal of $A_5 \times A_5$ in @ex:prim-two-minimal. The next section describes all such subgroups.

::: check chk:onan-socle
1. Let $G = S_4$ act on 4 points, and let $N = V_4$. Which subgroups of $N$ are $G_x$-invariant?
2. Let $G = A_n$ on $n \ge 5$ points, and $N = G$. What does part 2 of @lem:onan-maximal-invariant say in this case?
3. A primitive group has the socle $A_5 \times A_5$. Give an upper bound for its order from @prop:onan-embedding.
:::
