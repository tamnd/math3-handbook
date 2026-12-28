---
title: Solutions
---

## Check yourself

::: answer chk:gfit-opening
1. The element $(1\ 3)(2\ 4)$ commutes with $(1\ 2)(3\ 4)$ and does not lie in the subgroup. The class of $(1\ 2)(3\ 4)$ in $S_4$ has three elements, so the centralizer has order $24/3 = 8$.
2. Here $Z(N) = N$ has order 7 and $\operatorname{Aut}(N)$ has order 6. So $|G|$ is a multiple of 7 that divides 42, that is, 7, 14, 21 or 42.
3. The group $A_3 \times \mathbb{Z}/2$, which is cyclic of order 6. The other normal subgroups of order 6 are isomorphic to $S_3$.
:::

::: answer chk:gfit-fitting
1. We have $O_2 = V_4 \times 1$ of order 4 and $O_3 = 1 \times A_3$ of order 3. So $F(A_4 \times S_3)$ has order 12.
2. For $G \ne 1$ the series is $1 < G$, and for $G = 1$ it has only one term. These are the finite nilpotent groups.
3. The group $G/F(G)$ embeds in $\operatorname{Aut}(\mathbb{Z}/5)$, which has order 4. So $|G|$ is 5, 10 or 20. The maps $x \mapsto ax + b$ of $\mathbb{F}_5$ with $a$ in a subgroup of $\mathbb{F}_5^\times$ show that all three occur.
:::

::: answer chk:gfit-subnormal
1. One chain is $\langle (1\ 2)(3\ 4) \rangle \trianglelefteq V_4 \trianglelefteq S_4$. The first group is not normal in $S_4$, so two steps are necessary.
2. The group $A_5$ is simple, so a proper subnormal subgroup lies in the normal subgroup $1$.
3. The product $(1\ 2)(2\ 3) = (1\ 2\ 3)$ has order 3. So $\langle x, y \rangle$ is a copy of $S_3$ and is not nilpotent. By Baer's theorem $x \notin F(S_5)$.
:::

::: answer chk:gfit-components
1. Two, namely $A_5 \times 1$ and $1 \times A_5$. The layer has order 3600.
2. No, because it is not perfect. Its derived subgroup is $Q_8$.
3. Use part 1 of @thm:gfit-layer with $U = N$. The case $K \le N$ is impossible, because a perfect group different from $1$ is not solvable.
:::

::: answer chk:gfit-generalized
1. $F^* = A_5 \times A_3$ has order 180.
2. The group $G/F^*(G)$ embeds in $\operatorname{Aut}(\mathbb{Z}/3)$, which has order 2. So $|G|$ is 3 or 6. The groups are $\mathbb{Z}/3$ and $S_3$, because $\mathbb{Z}/6$ is its own Fitting subgroup.
3. No. If it acted as $a \in A_6$, then $a^{-1}(1\ 2)$ would commute with all of $A_6$. But the centralizer of $A_6$ in $S_6$ is $1$, and $(1\ 2)$ is odd.
:::

::: answer chk:gfit-p-solvable
1. For all primes $p > 5$, because then $S_5$ is a $p'$-group. For $p \in \{2, 3, 5\}$ the step $A_5$ is neither a $p$-group nor a $p'$-group.
2. $O_{3'}(S_4) = V_4$ and $O_{3',3}(S_4) = A_4$. The next step has order 2.
3. We have $N_G(R) = A_4 \times R$, and this group has no normal subgroup of odd order except $1$. So $O_{2'}(N_G(R)) = 1$. This agrees with the theorem, since $O_{2'}(G) = 1 \times A_3$ contains it.
:::

::: answer chk:gfit-almost-simple
1. Only $S_5$ and $S_6$. The other two have $F^* = A_5 \times \mathbb{Z}/2$ and $F^* = A_5 \times A_5$, and these groups are not simple.
2. By @thm:gfit-power it is $120^2 \cdot 2 = 28800$.
3. It is $12|34|56$, $13|26|45$, $14|25|36$, $15|23|46$, $16|24|35$.
:::

::: answer chk:gfit-radical
1. $R = 1 \times S_4$ has order 24. The other layers have the orders 60, 2 and 1.
2. Since $60^k \le |G| < 60$, we have $k = 0$. So $G = R(G)$ is solvable.
3. $R = 1$, $k = 1$ and $K = G$.
:::

::: answer chk:gfit-computing
1. Let $a = (1\ 2\ 3\ 4)$ and $b = (1\ 2)$. The element $axa^{-1}$ fixes 4 if and only if $x$ fixes $a^{-1}(4) = 3$. The element $bxb^{-1}$ fixes 4 for every $x \in H$. So the first round leaves the elements that fix 3 and 4, namely $1$ and $(1\ 2)$. The second round removes $(1\ 2)$, because $a(1\ 2)a^{-1} = (2\ 3)$ is no longer in the set. The core is $1$.
2. By @cor:gfit-socle it is the socle of $G$ and a direct product of nonabelian simple groups.
3. For the first two rows. In these rows $|R(G)| = |G|$.
:::

## Exercises

::: solution exr:gfit-dihedral
The group $\langle r \rangle$ of the rotations is cyclic and normal, so $\langle r \rangle \le F(D_n)$. Its index is 2, so $F(D_n)$ is $\langle r \rangle$ or $D_n$.

If $n$ is a power of 2, then $D_n$ is a 2-group, and it is nilpotent. So $F(D_n) = D_n$.

If an odd prime $q$ divides $n$, then $x = r^{n/q}$ has order $q$. For a reflection $s$ we have $sxs^{-1} = x^{-1} \ne x$. In a finite nilpotent group two elements of coprime orders commute, because it is the direct product of its Sylow subgroups. So $D_n$ is not nilpotent, and $F(D_n) = \langle r \rangle$.
:::

::: solution exr:gfit-direct-product
The group $F(G) \times F(H)$ is a nilpotent normal subgroup of $G \times H$, so it lies in $F(G \times H)$. For the other inclusion let $N = F(G \times H)$. The projection $G \times H \to G$ is surjective. So the image of $N$ is a nilpotent normal subgroup of $G$, and it lies in $F(G)$. In the same way the image in $H$ lies in $F(H)$. Hence $N \le F(G) \times F(H)$.
:::

::: solution exr:gfit-two-core
The Sylow $p$-subgroup of $F(G)$ is $O_p(G)$. So by @exr:gfit-direct-product we have $O_p(G \times H) = O_p(G) \times O_p(H)$. Now $O_2(S_4) = V_4$, $O_3(S_4) = 1$, $O_2(S_3) = 1$ and $O_3(S_3) = A_3$. Hence $O_2(S_4 \times S_3) = V_4 \times 1$ has order 4, and $O_3(S_4 \times S_3) = 1 \times A_3$ has order 3. The Fitting subgroup has order 12.
:::

::: solution exr:gfit-not-quasisimple
The center is $1 \times \mathbb{Z}/2$, and the quotient by it is $A_5$, a simple group. But $[G, G] = A_5 \times 1 \ne G$, so $G$ is not perfect.

The normal subgroup $A_5 \times 1$ is simple and not abelian, so it is a component. Another component would commute with it and so lie in the abelian group $1 \times \mathbb{Z}/2$. So it is the only one.
:::

::: solution exr:gfit-subnormal-nilpotent
Let $S$ be nilpotent with a chain $S = S_0 \trianglelefteq S_1 \trianglelefteq \dots \trianglelefteq S_m = G$. We show $S \le F(S_i)$ by induction on $i$. For $i = 0$ we have $F(S) = S$. Let $S \le F(S_i)$ with $i < m$. The group $F(S_i)$ is characteristic in $S_i$, and $S_i$ is normal in $S_{i+1}$. So $F(S_i)$ is a nilpotent normal subgroup of $S_{i+1}$ (@lem:prim-characteristic), and $S \le F(S_i) \le F(S_{i+1})$. For $i = m$ we get $S \le F(G)$.
:::

::: solution exr:gfit-star-quotients
1. If $G$ is solvable, then each quotient $H$ is solvable and has no components. So $F^*(H) = F(H)$.

   For the converse we use induction on $|G|$. The group $G = 1$ is solvable. Let $G \ne 1$. By @thm:gfit-bender we have $F^*(G) \ne 1$, so $F(G) = F^*(G) \ne 1$. Each quotient of $G/F(G)$ is a quotient of $G$, so $G/F(G)$ is solvable by induction. As $F(G)$ is solvable too, $G$ is solvable (@thm:solv-closure).
2. Let $V$ be the group of the 25 translations. It is an abelian normal subgroup, so $V \le F(G)$. A map $v \mapsto Av + b$ commutes with the translation by $w$ if and only if $Aw = w$. If this holds for all $w$, then $A = I$. So $C_G(V) = V$. A component of $G$ would commute with $F(G)$, hence with $V$, and it would lie in $V$. This is impossible because $V$ is abelian. So $E(G) = 1$ and $F^*(G) = F(G)$. The quotient $G/V \cong \mathrm{SL}_2(5)$ is not solvable, so $G$ is not solvable.
:::

::: solution exr:gfit-cyclic
Let $F = F(G)$. It is abelian, so $F \le C_G(F)$, and $C_G(F) \le F$ by @thm:gfit-solvable. So $C_G(F) = F$, and $G/F$ embeds in $\operatorname{Aut}(F)$ by @eq:gfit-action. The automorphism group of a cyclic group is abelian (@prop:hom-aut-cyclic). So $G/F$ is abelian, and $G' \le F$ is cyclic.
:::

::: solution exr:gfit-perfect-center
Let $W/Z(G)$ be the center of $G/Z(G)$. Then $[G, W] = [W, G] \le Z(G)$, and so
$$
[[G, W], G] = 1 \quad \text{and} \quad [[W, G], G] = 1 .
$$ {#eq:gfit-perfect-center}
By @lem:pgrp-three-subgroups we get $[[G, G], W] = 1$. Since $[G, G] = G$, the group $W$ is central in $G$. So $W = Z(G)$.
:::

::: solution exr:gfit-wreath
Let $B = T_1 \times \dots \times T_k$ be the base group of $W = T \wr S_k$. Each $T_i$ is normal in $B$, and $B$ is normal in $W$. So the simple groups $T_i$ are components.

Let $K$ be another component. By @thm:gfit-layer it commutes with each $T_i$, so $K \le C_W(B)$. An element $b\sigma$ with $b \in B$ and $\sigma \ne 1$ maps some $T_i$ to another factor, so it does not centralize $B$. Hence $C_W(B) = Z(B) = 1$ and $K = 1$, a contradiction.

So $E(W) = B$. The group $F(W)$ commutes with $E(W)$ by @eq:gfit-ef, so $F(W) \le C_W(B) = 1$. Hence $F^*(W) = B$.
:::

::: solution exr:gfit-solvable-core
A solvable group is $p$-solvable. If $O_{p'}(G) = 1$, then part 1 of @thm:gfit-hall-higman gives $C_G(O_p(G)) \le O_p(G)$.

Conversely let $C_G(O_p(G)) \le O_p(G)$. The normal subgroups $O_{p'}(G)$ and $O_p(G)$ have coprime orders, so they meet in $1$ and commute (@lem:sdp-commute). Hence $O_{p'}(G) \le C_G(O_p(G)) \le O_p(G)$, and $O_{p'}(G) = 1$.

The second argument does not use that $G$ is solvable, so this direction is true for every finite group. The first one is false for $G = A_5$ and $p = 2$: both $O_2(G)$ and $O_{2'}(G)$ are $1$, but $C_G(1) = G$.
:::

::: solution exr:gfit-aut-a5
Conjugation gives a homomorphism $S_5 \to \operatorname{Aut}(A_5)$ with kernel $C_{S_5}(A_5)$. This is a normal subgroup of $S_5$ that does not contain $A_5$, so it is $1$ by @cor:alt-normal-sn.

The map is surjective. An element of order 3 in $A_5$ is a 3-cycle, because two disjoint 3-cycles need six points. So each automorphism $\alpha$ of $A_5$ maps 3-cycles to 3-cycles. By part 2 of @lem:gfit-transpositions it is the conjugation by some $g \in S_5$. In particular $|\operatorname{Aut}(A_5)| = 120$.
:::

::: solution exr:gfit-normal-fitting
The group $F(N)$ is characteristic in $N$, so it is normal in $G$ (@lem:prim-characteristic). It is nilpotent, so $F(N) \le N \cap F(G)$. In the other direction $N \cap F(G)$ is a normal subgroup of $N$, and it is nilpotent as a subgroup of $F(G)$. So it lies in $F(N)$.

For $G = S_3$ and $H = \langle (1\ 2) \rangle$ we have $F(H) = H$, but $H \cap F(G) = H \cap A_3 = 1$.
:::

::: solution exr:gfit-s6-classes
1. We write a class by the lengths of the cycles that are longer than 1.

   | Type | Order | Size | Type | Order | Size |
   | --- | --- | --- | --- | --- | --- |
   | $()$ | 1 | 1 | $(4)$ | 4 | 90 |
   | $(2)$ | 2 | 15 | $(4, 2)$ | 4 | 90 |
   | $(2, 2)$ | 2 | 45 | $(5)$ | 5 | 144 |
   | $(2, 2, 2)$ | 2 | 15 | $(6)$ | 6 | 120 |
   | $(3)$ | 3 | 40 | $(3, 2)$ | 6 | 120 |
   | $(3, 3)$ | 3 | 40 | | | |

   An automorphism preserves the order of an element and the size of a class. So only $(2)$ and $(2, 2, 2)$, $(3)$ and $(3, 3)$, $(4)$ and $(4, 2)$, $(6)$ and $(3, 2)$ can be exchanged. But $\varphi$ maps the only subgroup $A_6$ of index 2 to itself, so it preserves the sign. The 4-cycles are odd, and the elements of type $(4, 2)$ are even. So three pairs are left.
2. The first pair is exchanged by @thm:gfit-s6.

   Suppose that $\varphi$ maps 3-cycles to 3-cycles. By part 2 of @lem:gfit-transpositions there is a $g \in S_6$ with $\varphi(x) = gxg^{-1}$ for all $x \in A_6$. Let $\psi(s) = g^{-1}\varphi(s)g$, so $\psi$ is the identity on $A_6$. For $s \in S_6$ and $x \in A_6$ we get $\psi(s)x\psi(s)^{-1} = \psi(sxs^{-1}) = sxs^{-1}$. So $s^{-1}\psi(s)$ centralizes $A_6$, and it is $1$. Hence $\varphi$ is the conjugation by $g$, but $\varphi$ is not inner. So the second pair is exchanged.

   Let $c$ be a 6-cycle. Then $c^3$ has type $(2, 2, 2)$, so $\varphi(c)^3 = \varphi(c^3)$ is a transposition. The cube of a 6-cycle is not a transposition. So $\varphi(c)$ is an element of order 6 of the other type $(3, 2)$.
:::

::: solution exr:gfit-all-subnormal
Let $P$ be a Sylow subgroup of $G$, and suppose that $N_G(P) \ne G$. The subgroup $N_G(P)$ is subnormal and proper, so it lies in a proper normal subgroup $M$ of $G$. Then $P \le M$ is a Sylow subgroup of $M$. The Frattini argument (@prop:syl-frattini) gives $G = M \cdot N_G(P) = M$, a contradiction. So each Sylow subgroup is normal, and $G$ is nilpotent by @thm:solv-finite-nilpotent.
:::

::: solution exr:gfit-involutions
1. Let $x \in K$. For each $g \in G$ the group $\langle x, gxg^{-1} \rangle$ is a 2-group, so it is nilpotent. By @thm:gfit-baer we have $x \in F(G)$. The Sylow 2-subgroup of $F(G)$ is $O_2(G)$, and it contains all elements of order 2 of $F(G)$. So $K \subseteq O_2(G)$. As $K$ generates $G$, we get $G = O_2(G)$.
2. Let $x, y \in K$ with $x \ne y$, and let $z = xy$ have order $m$. Then $xzx^{-1} = yx = z^{-1}$. So $\langle z \rangle$ is normal in $\langle x, y \rangle = \langle z, x \rangle$, and the order of this group divides $2m$. If $m$ is a power of 2, it is a 2-group, and we can use part 1. For $x = y$ the group has order 2.
:::

::: solution exr:gfit-complete
Let $I = \operatorname{Inn}(T) \cong T$. The group $A$ is almost simple, so $F^*(A) = I$ by @prop:gfit-almost-simple. By @thm:gfit-bender $C_A(I) \le I$, so $C_A(I) = Z(I) = 1$. In particular $Z(A) = 1$.

Let $\beta$ be an automorphism of $A$. It maps the characteristic subgroup $F^*(A) = I$ to itself. Since $t \mapsto c_t$ is an isomorphism from $T$ to $I$, there is an $\alpha \in \operatorname{Aut}(T) = A$ with $\beta(c_t) = c_{\alpha(t)}$ for all $t \in T$. By @eq:gfit-inner-conjugate this is $\alpha c_t \alpha^{-1}$.

Let $\psi(a) = \alpha^{-1}\beta(a)\alpha$ for $a \in A$. This is an automorphism of $A$ and the identity on $I$. For $a \in A$ and $i \in I$ we have $aia^{-1} \in I$, so $\psi(a)i\psi(a)^{-1} = \psi(aia^{-1}) = aia^{-1}$. Hence $a^{-1}\psi(a)$ centralizes $I$, and it is $1$. So $\psi$ is the identity, and $\beta$ is the conjugation by $\alpha$.
:::

::: solution exr:gfit-transitive-six
One way is to build all subgroups from the cyclic ones. Start with $1$, and add to each subgroup $H$ that is found one more element $x$. Keep one subgroup from each conjugacy class. This gives 56 classes of subgroups of $S_6$, and 16 of them are transitive. The test `TestTransitiveSix` in the package `fitting` finds this list:

| $\lvert G \rvert$ | $\lvert F(G) \rvert$ | $\lvert F^*(G) \rvert$ | Number of groups |
| --- | --- | --- | --- |
| 6 | 3 | 3 | 1 |
| 6 | 6 | 6 | 1 |
| 12 | 4 | 4 | 1 |
| 12 | 6 | 6 | 1 |
| 18 | 9 | 9 | 1 |
| 24 | 4 | 4 | 2 |
| 24 | 8 | 8 | 1 |
| 36 | 9 | 9 | 2 |
| 48 | 8 | 8 | 1 |
| 60 | 1 | 60 | 1 |
| 72 | 9 | 9 | 1 |
| 120 | 1 | 60 | 1 |
| 360 | 1 | 360 | 1 |
| 720 | 1 | 360 | 1 |

In four rows $F(G) = 1$. Then $F^*(G)$ is a product of nonabelian simple groups, and its order 60 or 360 allows only one factor. So these four groups are almost simple by @prop:gfit-almost-simple. The other twelve groups have $F(G) \ne 1$ and are not almost simple.
:::

::: solution exr:gfit-lean
1. The orders 4 and 9 are coprime, so $M \cap N = 1$ and $|MN| = 36$. So $G = MN$ is a product of two normal nilpotent subgroups, and it is nilpotent by @thm:gfit-fitting. In this case we do not need the general theorem: $M$ and $N$ commute, so $G \cong M \times N$.
2. The proof in Lean follows this second way.

```lean
import Mathlib

/-- A group of order 36 with normal subgroups of orders 4 and 9 is nilpotent. -/
theorem nilpotent_of_card_36 {G : Type*} [Group G] [Finite G]
    (h : Nat.card G = 36) (M N : Subgroup G) [M.Normal] [N.Normal]
    (hM : Nat.card M = 4) (hN : Nat.card N = 9) : Group.IsNilpotent G := by
  -- M and N are a 2-group and a 3-group, so they are nilpotent.
  have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  have : Group.IsNilpotent M :=
    (IsPGroup.of_card (n := 2) (by rw [hM]; norm_num) : IsPGroup 2 M).isNilpotent
  have : Group.IsNilpotent N :=
    (IsPGroup.of_card (n := 2) (by rw [hN]; norm_num) : IsPGroup 3 N).isNilpotent
  -- The orders are coprime, so M and N meet in 1 and commute.
  have hc : M.IsComplement' N :=
    Subgroup.isComplement'_of_coprime (by rw [hM, hN, h]) (by rw [hM, hN]; decide)
  have hcomm : ∀ (m : M) (n : N), Commute (m : G) (n : G) := fun m n =>
    Subgroup.commute_of_normal_of_disjoint M N inferInstance inferInstance
      hc.disjoint m n m.2 n.2
  -- So (m, n) ↦ mn is a homomorphism of M × N onto G.
  let f : M × N →* G := MonoidHom.noncommCoprod M.subtype N.subtype hcomm
  refine Group.nilpotent_of_surjective f fun g => ?_
  obtain ⟨p, hp⟩ := hc.surjective g
  exact ⟨p, hp⟩
```
:::
