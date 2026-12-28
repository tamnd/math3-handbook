---
title: The generalized Fitting subgroup
---

We have two normal subgroups of $G$ that commute: the nilpotent group $F(G)$ and the layer $E(G)$. In $S_4$ the first one was enough, in $S_5$ the second one. In the group of order 240 in Section 7.1 we needed both. Their product is the subgroup that the chapter is looking for.

::: definition def:gfit-generalized (Generalized Fitting subgroup) {lean="none: not in Mathlib"}
The **generalized Fitting subgroup** of a finite group $G$ is the product $F^*(G) = E(G)F(G)$.
:::

It is a characteristic subgroup of $G$. If $G$ is solvable, it has no components, and $F^*(G) = F(G)$. The intersection $E(G) \cap F(G)$ is a nilpotent normal subgroup of $E(G)$, and it lies in $Z(E(G))$ by @eq:gfit-ef. As $Z(E(G))$ is an abelian normal subgroup of $G$, it lies in $F(G)$. So $E(G) \cap F(G) = Z(E(G))$.

## It contains its centralizer

::: theorem thm:gfit-bender (Bender) {lean="none: not in Mathlib"}
Let $G$ be a finite group. Then $C_G(F^*(G)) \le F^*(G)$.
:::

The proof follows the one for solvable groups in @thm:gfit-solvable. There a minimal normal subgroup $M/Z$ was abelian and gave a contradiction. Now it can also be a product of nonabelian simple groups. Then it produces a component in the wrong place.

::: proof
Let $F = F(G)$, $C = C_G(F^*(G))$ and $Z = C \cap F^*(G)$. All of these are normal subgroups of $G$. The group $C$ centralizes $Z \le F^*(G)$, so $Z \le Z(C)$. Suppose that $C \ne Z$. Then $C/Z$ contains a minimal normal subgroup $M/Z$ of $G/Z$.

*The case that $M/Z$ is abelian.* As $M \le C$ centralizes $Z$, the series $1 \le Z \le M$ is a central series. So $M$ is a nilpotent normal subgroup of $G$, and $M \le F$. Then $M \le C \cap F^*(G) = Z$, which is false.

*The case that $M/Z$ is not abelian.* By @thm:prim-minimal-normal it is a product of nonabelian simple groups, each normal in $M/Z$. Let $L/Z$ be one of them. We apply @lem:gfit-lift with $D = M$: the group $K = [L, L]$ is a component of $G$. So $K \le E(G) \le F^*(G)$. But $K \le M \le C$ centralizes $F^*(G)$, so $K$ centralizes itself and is abelian. A component is not abelian, so this is a contradiction.
:::

Together with @eq:gfit-bound this answers the question of Section 7.1. If $N = F^*(G)$, then $G/Z(N)$ embeds in $\operatorname{Aut}(N)$. In particular, for a given group $N$ only finitely many finite groups $G$ have $F^*(G) \cong N$. The theorem also shows that $F^*(G) \ne 1$ for $G \ne 1$.

::: example ex:gfit-star (Four generalized Fitting subgroups)
*The group $S_5$.* Here $F(S_5) = 1$. The simple group $A_5$ is a component. Another component would commute with $A_5$, but $C_{S_5}(A_5) = 1$. So $F^*(S_5) = E(S_5) = A_5$.

*The group $\mathrm{SL}_2(5)$.* It is quasisimple, so $F^*(\mathrm{SL}_2(5)) = \mathrm{SL}_2(5)$. The Fitting subgroup is the center $\{\pm I\}$. For the group $G = \mathrm{SL}_2(5) \cdot \langle 2I \rangle$ we get $E(G) = \mathrm{SL}_2(5)$, $F(G) = \langle 2I \rangle$ and $F^*(G) = G$.

*The group $A_5 \times S_4$.* The layer contains $A_5 \times 1$. Another component would centralize it and so lie in $1 \times S_4$, which is solvable. So $E = A_5 \times 1$. A nilpotent normal subgroup has a projection to $A_5$ that is normal and nilpotent, so it lies in $1 \times S_4$. Hence $F = 1 \times V_4$, and $F^*(A_5 \times S_4) = A_5 \times V_4$ has order 240, see @fig:gfit-star.

*The group $W = A_5 \wr \mathbb{Z}/2$ of order 7200.* Let $B = A_5 \times A_5$ be its base group. An element of $W$ that centralizes $B$ does not exchange the two factors, so it lies in $B$ and is $1$. The two factors are components, and another component would lie in $C_W(B) = 1$. The group $F(W)$ commutes with $B = E(W)$ by @eq:gfit-ef, so it is $1$ too. Hence $F^*(W) = B$ has order 3600.
:::

::: figure fig:gfit-star {fig=a15-gfit-star width=0.8}
The subgroups $E = E(G)$ and $F = F(G)$ meet in $Z(E)$ and generate $F^* = F^*(G)$. The centralizer of $F^*$ is $Z(F)$, inside $F$. The numbers are the orders for the group $A_5 \times S_4$.
:::

The centralizer in the theorem is easy to name. An element of $F^*(G)$ that centralizes $F^*(G)$ is central in it. The center of $F^*(G)$ is an abelian normal subgroup of $G$, so it lies in $F(G)$ and in $Z(F(G))$. In the other direction $Z(F(G))$ commutes with $E(G)$ and with $F(G)$. Hence
$$
C_G(F^*(G)) = Z(F(G)) .
$$ {#eq:gfit-star-center}

If there is no nilpotent part, the generalized Fitting subgroup is a subgroup that we know from Chapter 1.

::: corollary cor:gfit-socle (Groups with trivial Fitting subgroup) {lean="none: Mathlib has no Fitting subgroup"}
Let $G$ be a finite group with $F(G) = 1$. Then $F^*(G) = E(G) = \operatorname{Soc}(G)$, and this group is a direct product of nonabelian simple groups. These simple groups are the components of $G$.
:::

::: proof
We have $F^*(G) = E(G)$, and $Z(E(G)) \le F(G) = 1$. By part 3 of @thm:gfit-layer the group $E(G)$ is the direct product of its components, and they are simple.

Let $N$ be a minimal normal subgroup of $G$. It is not abelian because $F(G) = 1$. So it is a product of simple components, and $N \le E(G)$. Hence $\operatorname{Soc}(G) \le E(G)$. In the other direction let $K$ be a component and $N$ the product of all its conjugates. Then $N$ is normal in $G$ and is not $1$, so it contains a minimal normal subgroup $N_0$ of $G$. As we saw above, $N_0$ is a product of components of $G$. Such a component $L \le N$ is not abelian, so it does not commute with all conjugates of $K$. By @thm:gfit-layer it is one of them. So $N_0$ contains one conjugate of $K$, and then all of them. So $K \le N = N_0 \le \operatorname{Soc}(G)$.
:::

## Inner automorphisms on chief factors

@thm:gfit-chief describes $F(G)$ by the action on chief factors: its elements act as the identity on all of them. For $F^*(G)$ we allow a little more. Let $H/K$ be a chief factor of $G$. An element $g \in G$ acts on $H/K$ as an [[inner-automorphism|inner automorphism]] if there is an $h \in H$ with $gxg^{-1}K = hxh^{-1}K$ for all $x \in H$. This means that $h^{-1}g$ centralizes $H/K$. If $C_G(H/K)$ is the group of the elements that centralize $H/K$, then the condition is
$$
g \in H \cdot C_G(H/K) .
$$ {#eq:gfit-inner}
For an abelian factor inner automorphisms are trivial, and the condition is $g \in C_G(H/K)$.

Take $G = S_5$ with the chief series $1 < A_5 < S_5$. An odd permutation does not act on $A_5$ as conjugation by an element of $A_5$. The even ones do. So the condition for all factors gives $A_5 = F^*(S_5)$.

::: theorem thm:gfit-inner (Action on all chief factors) {lean="none: Mathlib has no chief factors"}
Let $G$ be a finite group. Then $F^*(G)$ is the set of the elements of $G$ that act on each chief factor of $G$ as an inner automorphism.
:::

The first half is short: a component goes into a chief factor or commutes with it. For the second half we write such an element as a product of an element of $E(G)$ and an element $c$ that commutes with $E(G)$. Then we show that all these elements $c$ form a nilpotent group.

::: proof
Let $I$ be the intersection of the groups $H \cdot C_G(H/K)$ in @eq:gfit-inner over all chief factors $H/K$ of $G$. Both $H$ and $C_G(H/K)$ are normal in $G$, so $I$ is a normal subgroup of $G$. We must show $I = F^*(G)$. Let $E = E(G)$ and $F = F(G)$.

*Step 1: $F^*(G) \le I$.* By @thm:gfit-chief the group $F$ lies in all $C_G(H/K)$. Let $L$ be a component of $G$ and $H/K$ a chief factor. The image $LK/K$ is subnormal in $G/K$. By @lem:gfit-quasisimple it is $1$ or quasisimple, so it is $1$ or a component of $G/K$. We apply part 1 of @thm:gfit-layer in $G/K$ to this component and to the normal subgroup $H/K$. Either $LK/K \le H/K$, and then $L \le H$. Or $LK/K$ commutes with $H/K$, and then $L \le C_G(H/K)$. In both cases $L \le H \cdot C_G(H/K)$.

*Step 2: $I = E \cdot C_I(E)$.* Let $g \in I$. The group $E/Z(E)$ is a direct product of nonabelian simple groups $T_1, \dots, T_n$, and $G$ permutes them. For an orbit of $G$ on this set, let $H_j/Z(E)$ be the product of the $T_i$ in this orbit. A normal subgroup of $H_j/Z(E)$ is a product of some of the $T_i$ by the following argument. If it contains an element $m$ with a part $m_i \ne 1$ in $T_i$, then it contains $[m, t] = [m_i, t]$ for all $t \in T_i$. Some of these are not $1$, because $Z(T_i) = 1$. So it meets the simple group $T_i$ not only in $1$, and it contains $T_i$. If the subgroup is also normal in $G/Z(E)$, then it contains the whole orbit. Thus $H_j/Z(E)$ is a chief factor of $G$.

By assumption $g$ acts on $H_j/Z(E)$ as an element $h_j \in H_j$ does. Let $e$ be the product of the $h_j$ over all orbits. As $H_i/Z(E)$ and $H_j/Z(E)$ commute for $i \ne j$, the element $e \in E$ acts on all of $E/Z(E)$ as $g$ does. So $c = e^{-1}g$ centralizes $E/Z(E)$. Then $x \mapsto cxc^{-1}x^{-1}$ maps $E$ to $Z(E)$. This map is a homomorphism, since its values are central:
$$
cxyc^{-1}(xy)^{-1} = cxc^{-1} \cdot (cyc^{-1}y^{-1}) \cdot x^{-1} = cxc^{-1}x^{-1} \cdot cyc^{-1}y^{-1} .
$$ {#eq:gfit-central-map}
A homomorphism from the perfect group $E$ to an abelian group is trivial. So $c$ centralizes $E$. By Step 1 we have $e \in I$, so $c \in C_I(E)$.

*Step 3: $C = C_I(E)$ is nilpotent.* The group $C$ is normal in $G$. Take a chain $1 = C_0 < C_1 < \dots < C_m = C$ of normal subgroups of $G$ in which each $C_i/C_{i-1}$ is a chief factor. If all these factors are abelian, then the elements of $C \le I$ act as the identity on them. So the chain is a central series of $C$, and $C$ is nilpotent.

Suppose that some factor is not abelian, and let $H/A = C_i/C_{i-1}$ be the lowest one. Then $A$ is solvable, and $H \le I$ acts as the identity on the factors below $A$. Let $D$ be the last member of the derived series of $H$, so $D = [D, D]$. The quotient $H/A$ is a product of nonabelian simple groups and is perfect. So each member of the derived series of $H$ maps onto $H/A$, and $H = DA$.

We claim that $D$ commutes with $A$. We show $[D, C_j] = 1$ for $j = 0, 1, \dots, i - 1$ by induction. It is clear for $j = 0$. Let it be true for $j - 1$, and let $x \in C_j$. For $d, d' \in D$ the elements $[d, x]$ and $[d', x]$ lie in $C_{j-1}$, so they commute with $D$. Hence
$$
[dd', x] = d\,[d', x]\,d^{-1} \cdot [d, x] = [d', x]\,[d, x] .
$$ {#eq:gfit-anti}
So $d \mapsto [d, x]^{-1}$ is a homomorphism from $D$ to the solvable group $C_{j-1}$. The image is perfect and solvable, so it is $1$. This proves $[D, C_j] = 1$.

Now $D \cap A$ is central in $D$, and $D/(D \cap A) \cong H/A$ is a product of nonabelian simple groups. The group $D$ is characteristic in $H$ and so normal in $G$. By @lem:gfit-lift there is a component $K$ of $G$ with $K \le D \le C$. But $K \le E$, and $C$ centralizes $E$. So $K$ is abelian, a contradiction.

*Conclusion.* The nilpotent normal subgroup $C$ lies in $F$. By Step 2 we get $I = EC \le EF = F^*(G)$.
:::

For a solvable group all chief factors are abelian, and the theorem says the same as @thm:gfit-chief. For other groups it explains why quotients can be difficult. The image of $F^*(G)$ in $G/N$ always lies in $F^*(G/N)$, because each chief factor of $G/N$ is one of $G$.

::: check chk:gfit-generalized
1. Find $F^*(S_5 \times S_3)$ and its order.
2. Let $G$ be a finite group and $F^*(G) = \mathbb{Z}/3$. Which two groups can $G$ be?
3. Does an element of $S_6$ of cycle type $(2)$ act on the chief factor $A_6$ as an inner automorphism?
:::
