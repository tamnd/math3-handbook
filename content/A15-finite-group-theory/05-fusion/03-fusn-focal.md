---
title: The focal subgroup
---

Section 4.6 computed the group $P \cap G'$ for an abelian Sylow subgroup $P$. For $G = S_4$ the method failed: $P \cap G' = V$ has order 4, and the normalizer $N_G(P) = P$ gives only $P'$, of order 2. The difference is the fusion that comes from outside $P$. In this section we compute $P \cap G'$ from the fusion, for each $P$.

## The generators

If $y = gxg^{-1}$, then $x^{-1}y = x^{-1}gxg^{-1} = [x^{-1}, g]$. So for fused elements $x, y$ of $P$ the quotient $x^{-1}y$ is a commutator of $G$, and it lies in $P \cap G'$.

::: definition def:fusn-focal (Focal subgroup) {lean="none: Mathlib has it as Subgroup.focalSubgroup, and the tie is not made yet"}
The **focal subgroup** of $P$ in $G$ is
$$
\operatorname{Foc}_G(P) = \langle x^{-1}y : x, y \in P \text{ are fused in } G \rangle .
$$ {#eq:fusn-focal}
:::

We saw above that $\operatorname{Foc}_G(P) \le P \cap G'$. The focal subgroup contains $P'$. Indeed, for $u, v \in P$ the elements $x = u^{-1}$ and $y = vu^{-1}v^{-1}$ are fused, and $x^{-1}y = uvu^{-1}v^{-1} = [u, v]$.

::: example ex:fusn-focal-five (The five groups of the opening)
Take $P = D_4$ in the notation of Section 5.1, so $P' = \{1, r^2\}$. The elements $r$ and $r^{-1}$ are fused, with quotient $r^{-2} = r^2$. The other generators come from the elements of order 2.

1. In $D_4$ we get the quotients $s^{-1}r^2s = r^2$ and $(rs)^{-1}r^3s = r^2$. The focal subgroup is $\{1, r^2\}$, of order 2.
2. In $S_4$ and $S_5$ the element $r^2$ is also fused to $rs$, with quotient $r^{-2}rs = r^3s$. The focal subgroup is $V$, of order 4.
3. In $\mathrm{GL}_3(2)$ and $A_6$ all five elements are fused. The quotients $r^3s$ and $r^{-2}s = r^2s$ generate $P$. The focal subgroup is $P$, of order 8.

@fig:fusn-focal shows the three cases.
:::

::: figure fig:fusn-focal {fig=a15-fusn-focal width=0.95}
The focal subgroup of $P = D_4$ (filled circles) in the five groups of Section 5.1. The number below each panel is its order. The quotient $P/\operatorname{Foc}_G(P)$ has order 4, 2 or 1.
:::

## The theorem

::: theorem thm:fusn-focal (Focal subgroup theorem) {lean="none: Mathlib has it as Subgroup.commutator_inf_eq_focalSubgroup, and the tie is not made yet"}
Let $P$ be a Sylow $p$-subgroup of a finite group $G$. Then $P \cap G' = \operatorname{Foc}_G(P)$.
:::

::: proof
Put $F = \operatorname{Foc}_G(P)$. We know $F \le P \cap G'$ and $P' \le F$. So $F$ is normal in $P$, and $P/F$ is abelian. We need a homomorphism on $G$ that is as good as the identity on $P/F$. The [[transfer-homomorphism|transfer]] does this.

Let $W : G \to P/F$ be the transfer $G \to P/P'$ of @def:tnsf-transfer, followed by the projection $P/P' \to P/F$. Let $x \in P$. By @lem:tnsf-evaluation
$$
W(x) = \prod_j s_j^{-1}x^{r_j}s_j\,F, \qquad \sum_j r_j = |G : P| .
$$
Both $x^{r_j}$ and $s_j^{-1}x^{r_j}s_j$ lie in $P$, and they are fused. So they have the same coset modulo $F$. Hence
$$
W(x) = \prod_j x^{r_j}F = x^{|G : P|}F \qquad (x \in P) .
$$ {#eq:fusn-transfer-power}
Now let $x \in P \cap G'$. The group $P/F$ is abelian, so $W(x) = F$. By @eq:fusn-transfer-power $x^{|G : P|} \in F$. The order of $xF$ in $P/F$ divides $|G : P|$, and it is a power of $p$. But $|G : P|$ is prime to $p$. So $x \in F$.
:::

The proof is the proof of @thm:tnsf-burnside with one change. There the factors $s_j^{-1}x^{r_j}s_j$ were equal to $x^{r_j}$. Here they are equal only modulo $F$, and $F$ is the smallest subgroup for which this holds.

## The largest abelian p-quotient

::: corollary cor:fusn-abelian-quotient (Abelian quotients from fusion) {lean="none: not in Mathlib in this form"}
The largest quotient of $G$ that is an abelian $p$-group is isomorphic to $P/\operatorname{Foc}_G(P)$. In particular $G$ has a normal subgroup of index $p$ if and only if $\operatorname{Foc}_G(P) \ne P$.
:::

::: proof
Let $W$ be the map of the last proof. By @eq:fusn-transfer-power and since $|G : P|$ is prime to $p$, $W$ maps $P$ onto $P/F$. So $P/F$ is a quotient of $G$.

Let $N$ be a normal subgroup of $G$ such that $G/N$ is an abelian $p$-group. The index of $PN/N$ in $G/N$ divides $|G : P|$ and is a power of $p$, so $PN = G$. Since $G/N$ is abelian, $F \le G' \le N$. So $|G/N| = |P : P \cap N| \le |P/F|$.

Let $M$ be the kernel of $W$. The group $G/(M \cap N)$ embeds in $G/M \times G/N$, so it is also an abelian $p$-group. By the bound its order is at most $|P/F| = |G/M|$. Hence $M \cap N = M$, and $M \le N$. So $G/M \cong P/F$ is the largest quotient.

If $P \ne F$, then the abelian $p$-group $G/M$ has a subgroup of index $p$, and its preimage in $G$ is normal of index $p$. If $P = F$, there is no quotient of order $p$.
:::

For the five groups the largest abelian 2-quotients have the orders 4, 2, 2, 1 and 1. For $S_4$ and $S_5$ the quotient of order 2 is given by the sign.

If a subgroup controls fusion, then it has the same generators in @eq:fusn-focal. This gives a second theorem of Grün.

::: corollary cor:fusn-controlled-focal (Control of fusion and the derived subgroup) {lean="none: not in Mathlib"}
If $H$ controls fusion in $P$, then $P \cap G' = P \cap H'$. In particular:

1. if $P$ is abelian, then $P \cap G' = P \cap N_G(P)'$;
2. if $Z(P)$ is weakly closed in $P$, then $P \cap G' = P \cap N_G(Z(P))'$.
:::

::: proof
The group $P$ is a Sylow $p$-subgroup of $H$. Two elements of $P$ are fused in $G$ if and only if they are fused in $H$. So $\operatorname{Foc}_G(P) = \operatorname{Foc}_H(P)$, and @thm:fusn-focal for $G$ and for $H$ gives the claim. The two cases are @thm:fusn-abelian and @thm:fusn-grun.
:::

Statement 1 is a part of @thm:tnsf-abelian-sylow. The rest of that theorem, the decomposition $P = (P \cap G') \times (P \cap Z(N))$, does not hold for all $P$. In $S_4$ we have $N = P$, and $P \cap Z(N) = \{1, r^2\}$ lies inside $P \cap G' = V$.

::: example ex:fusn-focal-quaternion (A focal subgroup from a small subgroup)
Let $G = \mathbb{F}_5^2 \rtimes \mathrm{SL}_2(3)$ and $p = 2$, as in @ex:fusn-quaternion. The subgroup $H = \mathrm{SL}_2(3)$ controls fusion in $P = Q_8$. An element of order 3 permutes the three subgroups of order 4 of $P$ in a cycle. So $H' = Q_8$, and $P \cap G' = P \cap H' = P$. Hence $G$ has no normal subgroup of index 2.
:::

::: check chk:fusn-focal
1. Compute $\operatorname{Foc}_G(P)$ for $G = A_4$ and $p = 2$, and for $G = A_4$ and $p = 3$.
2. Let $G$ be a finite group with $G = G'$. What is $\operatorname{Foc}_G(P)$?
3. Where does the proof of @thm:fusn-focal use that $P$ is a Sylow subgroup?
:::
