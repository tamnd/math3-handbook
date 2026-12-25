---
title: Determinacy from large cardinals
---

Open games are determined in ZF. For analytic games ZFC is not enough, if ZFC is consistent. Here a measurable cardinal helps. It is far above all the reals, and still it decides games with natural numbers. From Chapter 10 this section uses only Sections 10.1 to 10.3. It works in ZFC.

## The auxiliary game

Let $A \subseteq \mathcal{N}$ be analytic. By @lem:dsdt-tree-form and @lem:dsdt-kb there is a tree $T$ with

$$ x \notin A \iff T_x \text{ is well-founded} \iff {<_{\mathrm{KB}}} \text{ is a well-order of } T_x . $$ {#eq:dsdt-ad-tree}

In $G(A)$ player II wants the last statement. This is not a closed condition: at no finite time can we see that it still holds. So we ask II for more. He must also write down ordinals that *prove* the well-order.

Let $\kappa$ be a measurable cardinal. Let $t_0, t_1, \dots$ be a list of $\omega^{<\omega}$ without repetition and with $\operatorname{len}(t_i) \le i$. In the *auxiliary game* $G^*$ the moves are

$$ \begin{array}{lccccc} \text{I:} & x_0 & & x_2 & & \cdots \\ \text{II:} & & (x_1, \xi_0) & & (x_3, \xi_1) & \cdots \end{array} $$ {#eq:dsdt-auxiliary}

with $x_i \in \omega$ and $\xi_i < \kappa$. The ordinal $\xi_i$ belongs to the node $t_i$. When II plays $\xi_i$, at least $i$ terms of $x$ are known, so both players know if $t_i \in T_x$. The rules for II are:

- if $t_i \notin T_x$, then $\xi_i = 0$;
- if $t_i, t_j \in T_x$, then $\xi_i < \xi_j$ exactly if $t_i <_{\mathrm{KB}} t_j$.

Player I wins if II breaks a rule. If II never breaks a rule, then II wins.

A broken rule is visible after finitely many moves. So $G^*$ is an open game for I. The moves are in the well-ordered set of the numbers and the pairs in $\omega \times \kappa$. By @thm:dsdt-gale-stewart $G^*$ is determined.

## Analytic determinacy

::: theorem thm:dsdt-analytic-determinacy (Martin)
If there is a measurable cardinal, then $G(A)$ is determined for each analytic set $A \subseteq \mathcal{N}$.
:::

::: proof
This is the hardest proof of the section. You can skip it on a first reading. We show: the player who wins $G^*$ also wins $G(A)$.

*Case 1: II wins $G^*$ with a strategy $\rho$.* Then II plays $G(A)$ like this: he plays $G^*$ in his head with $\rho$, and he says only the numbers $x_1, x_3, \dots$ aloud. The ordinals stay in his head. In the end no rule is broken. So $t_i \mapsto \xi_i$ is a map from $T_x$ into $\kappa$ that preserves the order $<_{\mathrm{KB}}$. So $<_{\mathrm{KB}}$ is a well-order of $T_x$, and $x \notin A$. So II wins $G(A)$.

*Case 2: I wins $G^*$ with a strategy $\tau$.* In $G(A)$ player I has a problem. Her strategy $\tau$ wants to see ordinals, and in $G(A)$ player II does not name any. So she must imagine ordinals for him. She needs that the answers of $\tau$ do not depend on *which* ordinals she imagines.

Let $q = (x_0, \dots, x_{2k - 1})$ be a position of $G(A)$ in which I has the move. Then II has played $k$ ordinals in $G^*$, for the nodes $t_0, \dots, t_{k - 1}$. The position $q$ decides which of them are in the tree. Let $d_q$ be the number of these nodes. For a set $u$ of $d_q$ ordinals with $0 < \xi < \kappa$ let $p_q(u)$ be the position of $G^*$ with the numbers of $q$ in which II gives the elements of $u$ to these nodes, in the order that the rules demand, and $0$ to the other nodes. There is exactly one way to do this. Let

$$ F_q(u) = \tau(p_q(u)) \in \omega . $$ {#eq:dsdt-coloring}

So $F_q$ is a coloring of the sets with $d_q$ elements. For all other finite $u \subseteq \kappa$ let $F_q(u) = 0$. We put all $F_q$ together: let $F(u)$ be the function $q \mapsto F_q(u)$. There are only countably many $q$, so $F$ has at most $2^{\aleph_0}$ colors. A measurable cardinal is inaccessible (@thm:msbl-inaccessible), so $2^{\aleph_0} < \kappa$. By @thm:msbl-normal and @thm:msbl-rowbottom there is a set $H \subseteq \kappa$ of size $\kappa$ on which $F(u)$ depends only on the number of elements of $u$. We can assume that $0 \notin H$.

Now I plays $G(A)$ with the strategy $\tau'$ that has as $\tau'(q)$ the common value of $F_q(u)$ for all $u \subseteq H$ with $d_q$ elements.

*This strategy wins.* Let $x$ be a play that follows $\tau'$, and suppose that $x \notin A$. By @eq:dsdt-ad-tree the order $<_{\mathrm{KB}}$ is a well-order of $T_x$, and $T_x$ is countable. The set $H$ is uncountable, so its order type is at least $\omega_1$. So there is an order-preserving map $e : T_x \to H$. Let $\xi_i = e(t_i)$ if $t_i \in T_x$, and $\xi_i = 0$ if not. Consider the play of $G^*$ with the numbers $x$ and these ordinals. Player II breaks no rule. Player I follows $\tau$ in it: in the position after $q = x \restriction 2k$ the ordinals are $p_q(u)$ for a set $u \subseteq H$, and so $\tau$ gives $F_q(u) = \tau'(q) = x_{2k}$. So I plays with her winning strategy and loses. This is a contradiction.
:::

Look at the use of the large cardinal. Player II can choose his ordinals only after he knows the whole future of $x$, because a countable well-order can have any type below $\omega_1$. Player I must answer before that. The homogeneous set $H$ makes the answers independent of these ordinals.

::: corollary cor:dsdt-coanalytic-perfect (Coanalytic sets)
If there is a measurable cardinal, then each coanalytic set of reals has the perfect set property.
:::

::: proof
Let $B$ be coanalytic. We show that $G(B)$ is determined. Then @cor:dsdt-regularity-from-games gives the claim. Let $A$ be the set of the $x$ with $(x_1, x_2, x_3, \dots) \notin B$. It is analytic, so $G(A)$ is determined. In $G(A)$ the first move of I has no meaning. After it, II plays the role of the first player of $G(B)$, and he wins exactly if the sequence from $x_1$ on is in $B$. So a winning strategy of II in $G(A)$ is one of I in $G(B)$. A winning strategy $\tau$ of I in $G(A)$, after her first move, is one of II in $G(B)$.
:::

If $\mathbf{V} = \mathbf{L}$, then this corollary is false (@prop:dsdt-l-thin-set). So it is false that all analytic games are determined in $\mathbf{L}$. If ZFC is consistent, then ZFC does not prove analytic determinacy.

## The map

We state the further results without proof. In each line the hypothesis is the one of the source.

- *Borel games.* ZFC proves that $G(A)$ is determined for each Borel set $A$ [@martin1975]. No large cardinal is needed. But the proof uses the power set of the power set of $\omega$, and so on through all countable levels. Friedman showed that this cannot be avoided: Zermelo's set theory, which has no replacement axioms, does not prove it, if it is consistent [@friedman1971].
- *Analytic games.* A measurable cardinal is more than enough. The exact strength is known: all $\Sigma^1_1$ games without a parameter are determined if and only if $0^\#$ exists. One direction is from Martin, the other one from Harrington [@harrington1978].
- *Projective games.* Let $n \ge 1$. If there are $n$ Woodin cardinals and a measurable cardinal above them, then all $\mathbf{\Pi}^1_{n + 1}$ games are determined [@martinsteel1989]. So if there are infinitely many Woodin cardinals, then all projective games are determined.
- *Games in $\mathbf{L}(\mathbb{R})$.* If there are infinitely many Woodin cardinals and a measurable cardinal above all of them, then $\mathsf{AD}$ is true in $\mathbf{L}(\mathbb{R})$. This is a theorem of Woodin [@kanamori2003, Section 32; @moschovakis2009, Section 6H]. A supercompact cardinal gives this hypothesis, and an earlier theorem got from it that all sets of reals in $\mathbf{L}(\mathbb{R})$ are measurable [@shelahwoodin1990].

::: figure fig:dsdt-map {fig=f9-dsdt-map width=0.98}
Where the regularity of definable sets is proved and refuted. A row is a class of sets of reals, and a column is a property. "ZFC" means that ZFC proves it for the whole class. "MC" means that $\mathbf{V} = \mathbf{L}$ refutes it and a measurable cardinal proves it. "WC" means that $\mathbf{V} = \mathbf{L}$ refutes it and Woodin cardinals prove it.
:::

Read the first two columns and then the third one. Coanalytic sets are measurable in ZFC. But that each uncountable one has a perfect subset is not a theorem of ZFC, if ZFC is consistent. For $\mathbf{\Sigma}^1_2$ sets a measurable cardinal gives all three regularity properties, by a theorem of Solovay [@moschovakis2009, Section 6G]. It does not give the determinacy of all $\mathbf{\Sigma}^1_2$ games.

The map has a common pattern. Under $\mathbf{V} = \mathbf{L}$ the good behavior stops as early as ZFC permits. Large cardinals move the border upwards, and with Woodin cardinals it covers all sets of reals in $\mathbf{L}(\mathbb{R})$. In Section 10.8 we saw that these cardinals do not decide CH. CH speaks about *all* sets of reals, and there the axiom of choice makes sets without any regularity.

::: check chk:dsdt-large-cardinals
1. Why must the ordinals of II in $G^*$ come from a set much larger than $\omega_1$ for this proof? Which step fails for $\kappa = \omega_1$?
2. In Case 1 we did not use that $\kappa$ is measurable. Which size of $\kappa$ is enough there?
3. Which entries of @fig:dsdt-map say that a Borel set has the perfect set property, and which theorem of this chapter proves it?
4. Let $M$ be a countable transitive model of ZFC, and let $A$ be a closed set whose tree is in $M$. Write "I has a winning strategy in $G(A)$" with quantifiers over reals. Do $M$ and $M[G]$ agree about it?
:::
