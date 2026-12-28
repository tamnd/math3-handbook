---
title: The solvable radical
---

Two groups of order 1440 are $A_5 \times S_4$ and $\operatorname{Aut}(A_6)$. In the first one a solvable group and a simple group lie side by side. The second one has no solvable normal subgroup except $1$. For a general group we first remove the solvable part at the bottom. The rest has a clear shape.

## The largest solvable normal subgroup

Let $M$ and $N$ be solvable normal subgroups of a finite group $G$. The quotient $MN/N \cong M/(M \cap N)$ is solvable, and so is $N$. So $MN$ is solvable by @thm:solv-closure. Hence the product of all solvable normal subgroups is solvable.

::: definition def:gfit-radical (Solvable radical) {lean="none: Mathlib has no solvable radical of a group"}
The largest solvable normal subgroup of a finite group $G$ is the **solvable radical** of $G$. We write $R(G)$.
:::

It is a characteristic subgroup, and $F(G) \le R(G)$. The group $G$ is solvable if and only if $R(G) = G$. The quotient $G/R(G)$ has the radical $1$: if $N/R(G)$ is a solvable normal subgroup of it, then $N$ is solvable, and $N \le R(G)$.

The Fitting series of Section 7.2 makes sense in every finite group. If it stops at $N$, then $N$ is solvable and $F(G/N) = 1$. So $G/N$ has no abelian normal subgroup except $1$. A solvable normal subgroup different from $1$ would contain one, namely the last member of its derived series that is not $1$. So $R(G/N) = 1$ and $N = R(G)$. The Fitting series always climbs to the radical.

## Above the radical

::: theorem thm:gfit-radical-series (Four layers) {lean="none: not in Mathlib"}
Let $G$ be a finite group with $R = R(G)$, and let $S$ be the normal subgroup with $R \le S$ and $S/R = \operatorname{Soc}(G/R)$.

1. We have $S/R = F^*(G/R) = T_1 \times \dots \times T_k$ with nonabelian simple groups $T_i$ and $k \ge 0$. If $k = 0$, then $G = R$.
2. The conjugation gives an injective homomorphism $G/R \to \operatorname{Aut}(S/R)$.
3. The group $G$ permutes $T_1, \dots, T_k$. Let $K$ be the group of the elements that map each $T_i$ to itself. Then $G/K$ is isomorphic to a subgroup of $S_k$, and $K/S$ is isomorphic to a subgroup of $\operatorname{Out}(T_1) \times \dots \times \operatorname{Out}(T_k)$.
4. Assume Schreier's conjecture for the groups $T_1, \dots, T_k$, that is, assume that all $\operatorname{Out}(T_i)$ are solvable. Then $K/S$ is solvable.
:::

The proof puts together what we know about $F^*$. The radical is gone, so only components are left.

::: proof
Let $\bar{G} = G/R$. We have $R(\bar{G}) = 1$, and so $F(\bar{G}) = 1$. By @cor:gfit-socle the groups $\operatorname{Soc}(\bar{G})$ and $F^*(\bar{G})$ are equal, and they are the direct product of the components $T_1, \dots, T_k$ of $\bar{G}$. These are nonabelian simple groups. Let $\bar{S}$ be this product. By @thm:gfit-bender the centralizer of $\bar{S}$ in $\bar{G}$ lies in $\bar{S}$, so it is $Z(\bar{S}) = 1$. For $k = 0$ this says $\bar{G} = 1$. In general it says that $\bar{G}$ acts faithfully on $\bar{S}$. This proves parts 1 and 2.

The group $\bar{G}$ permutes its components, and $K/R$ is the kernel of this action. So $G/K$ embeds in $S_k$. An element of $K$ acts on each $T_i$ by an automorphism. We get a homomorphism
$$
K/R \to \operatorname{Aut}(T_1) \times \dots \times \operatorname{Aut}(T_k) .
$$ {#eq:gfit-kernel-action}
It is injective by part 2, and it maps $S/R$ onto $\operatorname{Inn}(T_1) \times \dots \times \operatorname{Inn}(T_k)$. We divide by these groups and get part 3. In part 4 the group $K/S$ is isomorphic to a subgroup of a direct product of solvable groups, so it is solvable.
:::

Parts 1 to 3 do not depend on the classification. Only part 4 uses the conjecture, and there it is an assumption. So each finite group has a normal series, see @fig:gfit-radical:
$$
1 \le R \le S \le K \le G
$$ {#eq:gfit-four-layers}
with a solvable group $R$, a product $S/R$ of $k$ nonabelian simple groups, a small group $K/S$ and a permutation group $G/K$ of degree $k$. A nonabelian simple group has at least 60 elements, so $60^k \le |G|$. For $k \le 4$ the group $S_k$ is solvable. Then, under the assumption of part 4, $G/S$ is solvable.

::: figure fig:gfit-radical {fig=a15-gfit-radical width=0.75}
The four layers of a finite group. The numbers on the right are the orders of the layers for the group $\mathrm{GL}_2(5) \wr \mathbb{Z}/2$ of order 460800.
:::

::: example ex:gfit-radical (The group $\mathrm{GL}_2(5)$)
Let $G = \mathrm{GL}_2(5)$, a group of order 480, and let $C$ be the group of the four scalar matrices. Then $C \le R(G)$. The image $\bar{G} = G/C$ has order 120, and it contains the image $\bar{S} \cong A_5$ of $\mathrm{SL}_2(5)$.

Let $\bar{N}$ be a solvable normal subgroup of $\bar{G}$. It meets the simple group $\bar{S}$ in $1$, so it commutes with $\bar{S}$. Let $g \in G$ be a matrix with an image in $\bar{N}$, and let $h = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ or its transpose. Then $ghg^{-1} = \lambda h$ with $\lambda \in \mathbb{F}_5^\times$. The traces give $2 = 2\lambda$, so $\lambda = 1$. So $g$ commutes with these two matrices, and it is a scalar matrix. Hence $\bar{N} = 1$.

So $R(G) = C$ has order 4, and $S/R \cong A_5$ with $k = 1$. The last layer $K/S = G/S$ has order $480/(4 \cdot 60) = 2$. In particular $F(G) = C$, although $G$ is far from nilpotent.
:::

In $W = \mathrm{GL}_2(5) \wr \mathbb{Z}/2$ all four layers are visible. The radical is $C \times C$ of order 16. The quotient $S/R \cong A_5 \times A_5$ has order 3600, and $K$ is the base group, so $K/S$ has order $2 \cdot 2 = 4$. The element that exchanges the two coordinates gives $|G/K| = 2$. Indeed $16 \cdot 3600 \cdot 4 \cdot 2 = 460800 = 480^2 \cdot 2$.

::: pitfall pit:gfit-radical (The radical is not a direct factor)
In $A_5 \times S_4$ the radical has a complement that is a normal subgroup. In general nothing like this is true. In $\mathrm{SL}_2(5)$ the radical $\{\pm I\}$ has no complement at all, because $-I$ is the only element of order 2. Indeed, a matrix $g$ with $g^2 = I$ is diagonalizable with eigenvalues $\pm 1$, and $\det g = 1$ leaves only $\pm I$. So we know $R$ and $G/R$, but we do not know how they are glued together.
:::

::: check chk:gfit-radical
1. Find the solvable radical of $S_5 \times S_4$ and the orders of the four layers.
2. Let $|G| < 60$. What does @thm:gfit-radical-series say about $G$?
3. Let $G$ be almost simple. What are $R$, $k$ and $K$?
:::
