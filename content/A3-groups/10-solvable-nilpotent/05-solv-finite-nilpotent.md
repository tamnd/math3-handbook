---
title: Finite nilpotent groups
---

Take $G = Q_8 \times (\mathbb{Z}/3)^2$, of order $72 = 8 \cdot 9$. Its elements of order a power of 2 are the eight pairs $(q, 0)$, and its elements of order a power of 3 are the nine pairs $(1, v)$. So each Sylow subgroup is unique, hence normal, and every element is a product of one element from each, as the grid of @fig:solv-sylow-product shows. Both factors are nilpotent, and so is $G$. This section proves that the finite nilpotent groups are exactly the groups built in this way.

::: figure fig:solv-sylow-product {fig=a3-solv-sylow-product width=0.85}
The 72 elements of $Q_8 \times (\mathbb{Z}/3)^2$ in a grid of 8 rows and 9 columns. The shaded column is the Sylow 2-subgroup $P_2 = Q_8 \times \{0\}$, and the shaded row is the Sylow 3-subgroup $P_3$. Each element is the product of the shaded element in its row and the shaded element in its column.
:::

## Normalizers grow

In an abelian group every subgroup is normal, so its normalizer is the whole group. Nilpotent groups keep a weak form of this.

::: proposition prop:solv-normalizers-grow (Normalizers grow)
Let $G$ be a nilpotent group, and let $H$ be a subgroup of $G$ with $H \neq G$. Then $H \subsetneq N_G(H)$.
:::

::: proof
Let $Z_0 \subseteq Z_1 \subseteq \dots \subseteq Z_c = G$ be the upper central series. Since $Z_0 = \{e\} \subseteq H$ and $Z_c = G \not\subseteq H$, there is a largest $i < c$ with $Z_i \subseteq H$. Choose $x \in Z_{i+1}$ with $x \notin H$. For every $h \in H$ we have $[x, h] \in Z_i \subseteq H$, and so $x h x^{-1} = [x, h] \, h \in H$. Hence $x$ normalizes $H$ (@def:act-centralizer), and $x \in N_G(H)$ but $x \notin H$.
:::

::: lean prop:solv-normalizers-grow
:::

## The Sylow subgroups of a nilpotent group

::: theorem thm:solv-finite-nilpotent (Finite nilpotent groups)
Let $G$ be a finite group, and let $p_1, \dots, p_k$ be the distinct primes that divide $|G|$. The following are equivalent.

1. $G$ is nilpotent.
2. Every subgroup $H \neq G$ satisfies $H \subsetneq N_G(H)$.
3. Every Sylow subgroup of $G$ is normal.
4. $G$ is isomorphic to $P_1 \times \dots \times P_k$, where $P_j$ is a Sylow $p_j$-subgroup of $G$.
:::

::: proof
*1 implies 2.* This is @prop:solv-normalizers-grow.

*2 implies 3.* Let $P$ be a Sylow subgroup and $N = N_G(P)$. By @prop:syl-normalizer-self, $N_G(N) = N$. By condition 2, $N$ cannot be a proper subgroup, so $N = G$ and $P$ is normal in $G$.

*3 implies 4.* Each $P_j$ is normal, so it is the only Sylow $p_j$-subgroup (@cor:syl-normal-iff-unique). Let $M_j = P_1 P_2 \cdots P_j$. We show by induction on $j$ that $M_j$ is a normal subgroup of order $|P_1| \cdots |P_j|$ and that $M_j \cong P_1 \times \dots \times P_j$. For $j = 1$ this is clear. Let $j > 1$. The order of $M_{j-1}$ is prime to $p_j$, so by Lagrange's theorem $M_{j-1} \cap P_j = \{e\}$. Both are normal, so $M_j = M_{j-1} P_j$ is the internal direct product of $M_{j-1}$ and $P_j$ (@def:sdp-internal-direct), and @thm:sdp-internal-direct gives $M_j \cong M_{j-1} \times P_j$. It is normal as a product of normal subgroups. For $j = k$ the order of $M_k$ is $|G|$, so $M_k = G$.

*4 implies 1.* Each $P_j$ is nilpotent by @prop:solv-p-group-nilpotent. It remains to show that a direct product $H \times K$ of nilpotent groups is nilpotent. Commutators in $H \times K$ are computed in each coordinate: $[(h, k), (h', k')] = ([h, h'], [k, k'])$. By induction on $i$ this gives $\gamma_i(H \times K) \subseteq \gamma_i(H) \times \gamma_i(K)$. If $\gamma_{c+1}(H)$ and $\gamma_{c+1}(K)$ are trivial, so is $\gamma_{c+1}(H \times K)$.
:::

::: lean thm:solv-finite-nilpotent
:::

::: corollary cor:solv-coprime-commute (Elements of coprime orders)
In a finite nilpotent group, two elements whose orders are coprime commute.
:::

::: proof
Write $G = P_1 \times \dots \times P_k$ as in @thm:solv-finite-nilpotent. Let $x$ have order $m$. The coordinate of $x$ in $P_j$ has an order that divides $m$ and is a power of $p_j$, so it is $e$ unless $p_j$ divides $m$. If $y$ has an order prime to $m$, the coordinates where $x$ and $y$ differ from $e$ lie in different factors. Elements of different factors commute, so $xy = yx$.
:::

::: lean cor:solv-coprime-commute
:::

The theorem gives a quick test. In $S_3$ there are three Sylow 2-subgroups, so $S_3$ is not nilpotent. In $D_6$, of order 12, the subgroups $\{e, r^3, r^j s, r^{j+3} s\}$ for $j = 0, 1, 2$ are three different Sylow 2-subgroups, so $D_6$ is not nilpotent, as we found in @ex:solv-dihedral. In $A_4$ the element $(1\ 2)(3\ 4)$ of order 2 and the element $(1\ 2\ 3)$ of order 3 do not commute, so $A_4$ is not nilpotent either. The four classes of groups met in this chapter are nested, as @fig:solv-nested-classes shows.

::: figure fig:solv-nested-classes {fig=a3-solv-nested-classes width=0.85}
Four classes of finite groups, each inside the next: abelian, nilpotent, solvable, all finite groups. The group $\mathbb{Z}/6$ is abelian, $Q_8$ is nilpotent and not abelian, $S_3$ is solvable and not nilpotent, and $A_5$ is not solvable.
:::

::: check chk:solv-finite-nilpotent
1. Is $\mathbb{Z}/4 \times S_3$ nilpotent? Use the Sylow subgroups.
2. A finite nilpotent group has order 45. Show that it is abelian.
3. Find two elements of coprime orders in $S_4$ that do not commute.
:::
