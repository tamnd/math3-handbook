---
title: Abelian Sylow subgroups
---

Burnside's theorem has the assumption that $P$ is central in its normalizer $N = N_G(P)$. Suppose now only that $P$ is abelian. Then the transfer still sees something, but not all of $P$. What is lost, and what is left?

In $S_3 \times \mathbb{Z}/3$ the Sylow 3-subgroup is $P = A_3 \times \mathbb{Z}/3$. An element of order 2 inverts the first factor and fixes the second one. The first factor lies in the derived subgroup, so no homomorphism to an abelian group sees it. The second factor is a quotient of the group. The next theorem says that every abelian Sylow subgroup is a product of these two types.

::: theorem thm:tnsf-abelian-sylow (Transfer to an abelian Sylow subgroup) {lean="none: Mathlib has the focal subgroup theorem as Subgroup.commutator_inf_eq_focalSubgroup, not the statement with the normalizer"}
Let $P$ be an abelian Sylow $p$-subgroup of a finite group $G$, let $N = N_G(P)$, and let $V : G \to P$ be the transfer. Then:

1. $P \cap G' = P \cap N' = P \cap \ker V$;
2. $V(G) = P \cap Z(N)$;
3. $P = (P \cap G') \times (P \cap Z(N))$.
:::

::: proof
Let $k = |G : P|$, a number prime to $p$. We compute $V$ on $P$ with @lem:tnsf-evaluation. The lemma of Burnside replaces the conjugation in $G$ by a conjugation in $N$.

*On $P$ the transfer is a power map modulo $N'$.* Let $x \in P$. Then $V(x)$ is a product of elements $s_j^{-1}x^{r_j}s_j$ in $P$. By @lem:tnsf-burnside-fusion there are $u_j \in N$ with $s_j^{-1}x^{r_j}s_j = u_j^{-1}x^{r_j}u_j$. This element differs from $x^{r_j}$ by a commutator of elements of $N$, and this commutator lies in $P$. So
$$
V(x) \in x^k\,(P \cap N') .
$$ {#eq:tnsf-power-mod}

*Part 1.* Since $P$ is abelian, $G' \le \ker V$. So we have the inclusions $P \cap N' \le P \cap G' \le P \cap \ker V$. Let $x \in P$ with $V(x) = 1$. By @eq:tnsf-power-mod $x^k \in P \cap N'$. As $k$ is prime to the order of $x$, the element $x$ is a power of $x^k$. So $x \in P \cap N'$, and the three groups are equal.

*The image commutes with $N$.* Let $u \in N$ and $g \in G$, and let $t_i$ be the representatives with $gt_i = t_{i'}h_i$. Conjugation by $u$ gives
$$
ugu^{-1} \cdot ut_iu^{-1} = ut_{i'}u^{-1} \cdot uh_iu^{-1} .
$$
The elements $ut_iu^{-1}$ are representatives for the cosets of $uPu^{-1} = P$. So $V(ugu^{-1}) = uV(g)u^{-1}$. But $V$ is a homomorphism to an abelian group, so $V(ugu^{-1}) = V(g)$. Hence $u$ commutes with $V(g)$, and $V(G) \le P \cap Z(N)$.

*Parts 2 and 3.* Let $x \in P \cap Z(N)$. Then the elements $u_j$ above commute with $x$, and $V(x) = x^k$ exactly. The power map is bijective on $P \cap Z(N)$. So $V(P \cap Z(N)) = P \cap Z(N)$, which proves part 2, and $V(P) = P \cap Z(N)$ as well. It also shows that $P \cap Z(N)$ meets $\ker V$ only in 1. The kernel of $V$ on $P$ is $P \cap G'$ by part 1. So $|P| = |P \cap G'|\,|P \cap Z(N)|$, and two subgroups of the abelian group $P$ with intersection 1 and this product of orders give part 3.
:::

The group $P \cap G'$ is called the focal subgroup of $P$. Chapter 5 computes it for all Sylow subgroups. In the abelian case, part 1 says that it can be computed in the normalizer, which is often a small group. @fig:tnsf-abelian shows the two factors for $S_3 \times \mathbb{Z}/3$.

::: figure fig:tnsf-abelian {fig=a15-tnsf-abelian width=0.8}
Left: the nine elements of the Sylow 3-subgroup $P$ of $S_3 \times \mathbb{Z}/3$. The horizontal axis is the focal part $P \cap G'$, and the vertical axis is the central part $P \cap Z(N)$. An element of order 2 reflects the picture in the vertical axis. Right: the transfer $V$ to $P$ sends each row to one point of the vertical axis. On this axis it is $x \mapsto x^2$, and so the upper and the lower row change places.
:::

If $P \le Z(N)$, then $P \cap G' = 1$, and we have @thm:tnsf-burnside again. For a cyclic $P$ there is nothing between the two extreme cases.

::: corollary cor:tnsf-cyclic-either (Cyclic Sylow subgroups) {lean="none: not in Mathlib in this form"}
Let the Sylow $p$-subgroup $P$ of $G$ be cyclic. Then $G$ has a normal $p$-complement, or $P \le G'$.
:::

::: proof
A cyclic $p$-group is not a direct product of two subgroups other than 1, since each of them would contain the only subgroup of order $p$. So by part 3 one of the two factors is 1. If $P \cap G' = 1$, then $P \le Z(N)$, and @thm:tnsf-burnside applies. If $P \cap Z(N) = 1$, then $P \le G'$.
:::

::: example ex:tnsf-abelian (Two normalizers)
Let $G = A_5$ and $p = 2$. Then $P = V_4$ and $N = A_4$. Here $N' = V_4$ and $Z(N) = 1$. So $P \le G'$, as it must be in a simple group.

Let $G$ be a group with $P \cong \mathbb{Z}/3 \times \mathbb{Z}/3$, and let $N/C_G(P)$ have order 2. The element of order 2 acts on $P$ as a linear map $\tau$ over $\mathbb{F}_3$ with $\tau^2 = 1$. If $\tau = -1$, then $P \cap Z(N) = 1$, and $G$ has no quotient of order 3. If $\tau$ has the eigenvalues 1 and $-1$, then $P \cap G'$ and $P \cap Z(N)$ are the two eigenspaces of order 3. So $G$ has a normal subgroup of index 3. We need not know anything else about $G$.
:::

For a Sylow subgroup that is not abelian part 1 can fail. In $S_4$ the group $P$ of order 8 is its own normalizer. So $P \cap N' = P'$ has order 2. But $P \cap G' = P \cap A_4 = V_4$ has order 4. This is the loss that we saw in @ex:tnsf-s4.

::: check chk:tnsf-abelian-sylow
1. Let $G = S_5$ and $p = 5$. Find $N$, $N'$ and both factors of $P$.
2. Let $P$ be abelian, and let $N/C_G(P)$ have order 2, with $p$ odd. Which elements lie in $P \cap G'$?
3. Let $P$ be cyclic of order $p^2$. Can $P \cap G'$ have order $p$?
:::
