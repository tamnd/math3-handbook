---
title: Subnormal subgroups
---

A normal subgroup of a normal subgroup need not be normal. In $D_4$ a reflection $s$ generates a group $\langle s \rangle$ that is normal in $\langle r^2, s \rangle$. This group of order 4 is normal in $D_4$, but $\langle s \rangle$ is not. Still, such subgroups are much better than arbitrary ones. In this section we collect what survives when "normal" is weakened to "normal after several steps".

## Chains of normal steps

::: definition def:gfit-subnormal (Subnormal subgroup) {lean="none: Mathlib has the notion as Subgroup.IsSubnormal, the tie is planned"}
A subgroup $S$ of a group $G$ is a **subnormal subgroup** if there is a finite chain
$$
S = S_0 \trianglelefteq S_1 \trianglelefteq \dots \trianglelefteq S_m = G ,
$$ {#eq:gfit-chain}
in which each subgroup is normal in the next one.
:::

::: example ex:gfit-d8 (A reflection in $D_8$)
Let $r$ be the rotation of order 8 in $D_8$ and $s$ a reflection. The group has order 16. Then
$$
\langle s \rangle \trianglelefteq \langle r^4, s \rangle \trianglelefteq \langle r^2, s \rangle \trianglelefteq D_8
$$ {#eq:gfit-d8}
with the orders 2, 4, 8 and 16. Each group has index 2 in the next one, so each step is normal. The first group is not normal in $D_8$, because $rsr^{-1} = r^2s$. It needs all three steps. The program of this chapter goes through the 19 subgroups of $D_8$. Seven of them are normal, four of order 4 need two steps, and the eight reflections need three steps, see @fig:gfit-subnormal.
:::

::: figure fig:gfit-subnormal {fig=a15-gfit-subnormal width=0.85}
The two lower rows show the twelve subgroups of $D_8$ that are not normal. Their chains go up to $D_8$ through two copies of $D_4$. Each line means that the lower group is normal in the upper one.
:::

This holds for every finite nilpotent group. If $S < G$, then $S < N_G(S)$ by @prop:solv-normalizers-grow, and we can climb until we reach $G$. So each subgroup of a finite nilpotent group is subnormal. The converse is @exr:gfit-all-subnormal. In $S_3$ the subgroup $\langle (1\ 2) \rangle$ is not subnormal, because the only proper normal subgroups of $S_3$ have orders 1 and 3.

This last argument is general: if $S \ne G$ is subnormal, then we may leave out repetitions in @eq:gfit-chain. So $S$ lies in the proper normal subgroup $S_{m-1}$ of $G$. We use this often for induction on $|G|$. Four more rules follow directly from the definition. Let $S$ be subnormal in $G$.

- If $S \le H \le G$, then $S$ is subnormal in $H$. More generally, $S \cap H$ is subnormal in $H$ for each subgroup $H$. Intersect the chain with $H$.
- If $U$ is subnormal in $S$, then $U$ is subnormal in $G$. Join the two chains.
- If $T$ is also subnormal in $G$, then so is $S \cap T$. It is subnormal in $T$ by the first rule, and then in $G$ by the second one.
- If $N$ is normal in $G$, then $SN/N$ is subnormal in $G/N$. The preimage in $G$ of a subnormal subgroup of $G/N$ is subnormal in $G$.

## Minimal normal subgroups

The intersection of two subnormal subgroups was easy. The subgroup that they generate is harder, since a product $ST$ of two subnormal subgroups need not be a subgroup. The key is an unexpected fact on minimal normal subgroups.

::: lemma lem:gfit-minimal-normalizes (Minimal normal subgroups) {lean="none: not in Mathlib"}
Let $M$ be a minimal normal subgroup of a finite group $G$, and let $S$ be a subnormal subgroup of $G$. Then $M \le N_G(S)$.
:::

::: proof
We use induction on $|G|$. For $S = G$ there is nothing to show. Otherwise $S$ lies in a proper normal subgroup $N$ of $G$, and $S$ is subnormal in $N$. Since $M \cap N$ is normal in $G$, it is $1$ or $M$.

*The case $M \cap N = 1$.* Two normal subgroups with trivial intersection commute (@lem:sdp-commute). So $M$ centralizes $N$ and also $S$.

*The case $M \le N$.* Now $M$ is a normal subgroup of $N$, but perhaps not a minimal one. It contains a minimal normal subgroup of $N$, so it meets the socle $\operatorname{Soc}(N)$ not only in $1$. The [[socle-of-group|socle]] is characteristic in $N$ (@def:prim-socle), so it is normal in $G$. Then $M \cap \operatorname{Soc}(N) \ne 1$ is normal in $G$, and it is $M$ because $M$ is minimal. So $M \le \operatorname{Soc}(N)$. The induction hypothesis holds for $N$: each minimal normal subgroup of $N$ normalizes $S$. The socle is the product of these subgroups, so it normalizes $S$ too, and $M \le N_G(S)$.
:::

In $D_8$ the only minimal normal subgroup is the center $\langle r^4 \rangle$, and a central subgroup normalizes each subgroup. In $S_4$ the lemma says something about $V_4$: it normalizes each of its own subgroups. A normal subgroup that is not minimal can fail. In $D_4$ the subgroup $\langle r \rangle$ is normal, but $r$ does not normalize $\langle s \rangle$.

::: theorem thm:gfit-join (Join of subnormal subgroups) {lean="none: Mathlib has the intersection of subnormal subgroups, not the join"}
Let $S$ and $T$ be subnormal subgroups of a finite group $G$. Then the subgroup $\langle S, T \rangle$ is subnormal in $G$.
:::

::: proof
We use induction on $|G|$. The case $G = 1$ is clear. Let $G \ne 1$, let $M$ be a minimal normal subgroup of $G$, and let $J = \langle S, T \rangle$.

In $G/M$ the images of $S$ and $T$ are subnormal, and they generate $JM/M$. By induction $JM/M$ is subnormal in $G/M$. Hence $JM$ is subnormal in $G$.

By @lem:gfit-minimal-normalizes the group $M$ normalizes $S$ and $T$. So it normalizes $J$. As $J$ normalizes itself, $J$ is normal in $JM$. We add this step at the lower end of the chain for $JM$.
:::

By induction the theorem holds for any finite number of subnormal subgroups. In general $\langle S, T \rangle$ is larger than the set $ST$. The reflections $s$ and $rs$ of $D_8$ generate subnormal subgroups of order 2, and together they give all 16 elements of $D_8$.

## Baer's theorem

Which elements $x$ of $G$ lie in the Fitting subgroup? The definition asks for the normal closure of $x$, a subgroup with many generators. Baer's theorem says that two generators at a time are enough.

If $x \in F(G)$, then each conjugate $gxg^{-1}$ lies in $F(G)$ as well, so $\langle x, gxg^{-1} \rangle$ is nilpotent. In $S_3$ the elements $(1\ 2)$ and $(2\ 3)$ are conjugate and generate $S_3$. So $(1\ 2) \notin F(S_3)$, and this one pair proves it.

::: theorem thm:gfit-baer (Baer) {lean="none: not in Mathlib"}
Let $G$ be a finite group and $x \in G$. Then $x \in F(G)$ if and only if the group $\langle x, gxg^{-1} \rangle$ is nilpotent for each $g \in G$.
:::

The proof first moves to one prime. Then it looks at how the conjugates of a $p$-element lie in the different Sylow $p$-subgroups. If they do not lie in the same way in all of them, we take two Sylow subgroups that are as close as possible. The condition on pairs then produces a third one that is closer to both.

::: proof
We have seen that the condition is necessary. Suppose now that it holds for $x$.

*Step 1: reduction to one prime.* Write $x = \prod_p x_p$, where $x_p$ is the $p$-part of $x$. It is a power of $x$ and has $p$-power order. Fix $p$ and let $K$ be the conjugacy class of $x_p$. For $g \in G$ the elements $x_p$ and $gx_pg^{-1}$ are $p$-elements of the nilpotent group $\langle x, gxg^{-1} \rangle$. So they lie in its unique Sylow $p$-subgroup and generate a $p$-group. If $a, b \in K$ and $a = hx_ph^{-1}$, then $h^{-1}\langle a, b \rangle h$ is generated by $x_p$ and a conjugate of $x_p$. Hence
$$
\langle a, b \rangle \text{ is a } p\text{-group for all } a, b \in K .
$$ {#eq:gfit-pairs}
We will show $K \subseteq O_p(G)$. If this holds for all $p$, then $x$ is a product of elements of the groups $O_p(G)$, and $x \in F(G)$ by @eq:gfit-product. If $x_p = 1$, there is nothing to show, so let $x_p \ne 1$.

*Step 2: two close Sylow subgroups.* Suppose that the set $P \cap K$ is the same for all Sylow $p$-subgroups $P$ of $G$. Each element of $K$ lies in some Sylow $p$-subgroup, and then it lies in all of them. So $K \subseteq O_p(G)$ by @eq:gfit-core, and we are done.

Suppose that this is false. Among all pairs of Sylow $p$-subgroups $P$, $Q$ with $P \cap K \ne Q \cap K$ we choose one for which the set $D = P \cap Q \cap K$ is as large as possible. The groups $P$ and $Q$ are conjugate and $K$ is a class, so $P \cap K$ and $Q \cap K$ have the same size. As they are different, $D$ is a proper subset of both. Let $A = \langle D \rangle$. If $D$ is empty, then $A = 1$. Since $A \le P \cap Q$, we have $A \cap K = D$.

*Step 3: an element $u \in (P \cap K) \setminus D$ that normalizes $A$.* The subgroup $A$ of the $p$-group $P$ is subnormal, so there is a chain $A = A_0 \trianglelefteq A_1 \trianglelefteq \dots \trianglelefteq A_m = P$. We have $A_0 \cap K = D$ and $A_m \cap K \ne D$. Let $i \ge 1$ be the smallest index with $A_i \cap K \ne D$, and take $u \in A_i \cap K$ outside $D$. The element $u$ normalizes $A_{i-1}$. It maps $K$ to itself by conjugation, so it normalizes the set $A_{i-1} \cap K = D$. Hence it normalizes $A = \langle D \rangle$.

In the same way there is $v \in (Q \cap K) \setminus D$ that normalizes $A$.

*Step 4: a third Sylow subgroup.* By @eq:gfit-pairs the group $\langle u, v \rangle$ is a $p$-group. It normalizes the $p$-group $A$, so $A\langle u, v \rangle$ is a $p$-group. It lies in a Sylow $p$-subgroup $R$ of $G$. The set $R \cap P \cap K$ contains $D$ and $u$, so it is larger than $D$. By the choice of $P$ and $Q$ this forces $R \cap K = P \cap K$. The set $R \cap Q \cap K$ contains $D$ and $v$, so also $R \cap K = Q \cap K$. Hence $P \cap K = Q \cap K$, a contradiction.
:::

The pairs in the theorem must be conjugate. It is not enough that $x$ generates a nilpotent group with some conjugates. In $S_4$ the transposition $(1\ 2)$ commutes with $(3\ 4)$, but $(1\ 2)$ and $(2\ 3)$ generate a copy of $S_3$.

::: example ex:gfit-baer (Elements of order 2 in $S_4$)
Let $x = (1\ 2)(3\ 4)$. Its conjugates are the three elements of $V_4$ different from $1$, and each two of them commute. So $x \in F(S_4)$. For $x = (1\ 2)$ the pair $(1\ 2)$, $(2\ 3)$ shows $x \notin F(S_4)$. For $x$ of order 2, the group $\langle x, gxg^{-1} \rangle$ is dihedral, and it is nilpotent exactly if the order of $x \cdot gxg^{-1}$ is a power of 2. So for involutions the theorem is a test on the orders of products.
:::

::: check chk:gfit-subnormal
1. Find a chain as in @eq:gfit-chain from $\langle (1\ 2)(3\ 4) \rangle$ to $S_4$. How many steps does it need?
2. Why is no subgroup of order 2 subnormal in $A_5$?
3. Let $x = (1\ 2)$ and $y = (2\ 3)$ in $S_5$. Find the order of $xy$, and decide with @thm:gfit-baer if $x$ lies in $F(S_5)$.
:::
