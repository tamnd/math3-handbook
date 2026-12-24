---
title: Projective modules and the Cartan matrix
---

A6 met the principal indecomposable modules of an Artinian ring (@def:jrad-principal-indecomposable) and said that for $k[G]$ they are the projective modules of this theory. Here we use them.

## The principal indecomposable modules

By @prop:jrad-pim-simple, each $S_j$ is the top $P_j/JP_j$ of a principal indecomposable module $P_j = k[G]e$, unique up to isomorphism. Since $k[G]/J \cong \bigoplus_j S_j^{n_j}$ with $n_j = \dim S_j$ (@cor:artw-closed), the lifted idempotents give
$$ k[G] \cong P_1^{n_1} \oplus \dots \oplus P_l^{n_l} . $$
Each $P_j$ is a summand of $k[G]$, so it is projective. Taking dimensions, $|G| = \sum_j n_j\dim P_j$.

::: definition def:modr-cartan (Cartan matrix) {lean="none: the definition counts the composition factors of the projective indecomposable modules, and Mathlib has no such counts for representations, so it is left to a later pass"}
Let $c_{ij}$ be the number of times $S_i$ is a composition factor of $P_j$. The **Cartan matrix of a group algebra** $k[G]$ is the $l \times l$ matrix $C = (c_{ij})$. Its entries are the Cartan invariants.
:::

So $\dim P_j = \sum_i c_{ij}n_i$, and $c_{jj} \ge 1$.

::: theorem thm:modr-cdc (Brauer reciprocity) {lean="none: Mathlib has no theory of Brauer characters and modular representations of finite groups, and the proof is left to a later pass"}
$C = D^{\mathsf T}D$. In particular $C$ is symmetric.
:::

We prove it only when $p \nmid |G|$. Then $k[G]$ is semisimple, so $J = 0$ and $P_j = S_j$. So $C = I$, and $D^{\mathsf T}D = I$ by @cor:modr-coprime. The general case lifts each $P_j$ to a lattice over $R$ and counts in two ways [@serre1977, Part III]. @exr:modr-reciprocity outlines it.

## Examples

For $C_p$, the only principal indecomposable module is $k[G] = J_p$, with $p$ trivial factors. So $C = (p)$. The matrix $D$ is a column of $p$ entries $1$, and $D^{\mathsf T}D = (p)$.

For $S_3$ at $p = 2$, @sec:modr-indecomposable found $k[G] = P_1 \oplus V_0^2$, with $P_1$ of dimension $2$ and two trivial factors. So $P_{V_0} = V_0$, and $C = \operatorname{diag}(2, 1)$.

For $S_3$ at $p = 3$, put $s = (1\,2)$. Then $e = -(1 + s)$ is an idempotent, since $(1 + s)^2 = 2(1 + s)$. The module $k[G]e$ has the basis $ge$ for $g$ in a set of coset representatives of $\langle s \rangle$. So it is the permutation module $k^3$ of @sec:modr-opening. Its submodules form a chain with the factors $1$, $\operatorname{sgn}$ and $1$, so it is indecomposable with the top $1$. So $P_1 = k^3$, and $P_{\operatorname{sgn}} = P_1 \otimes \operatorname{sgn}$. This gives
$$ C_{S_3, 3} = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}, \qquad \det C = 3 , $$
and $D^{\mathsf T}D$ is the same for the matrix $D_{S_3, 3}$ of @prop:modr-small.

For $S_4$ at $p = 2$, @thm:modr-cdc and $D_{S_4, 2}$ give the matrix of @fig:modr-cartan:
$$ C_{S_4, 2} = \begin{pmatrix} 4 & 2 \\ 2 & 3 \end{pmatrix}, \qquad \det C = 8 . $$
Then $\dim P_1 = 4 + 2 \cdot 2 = 8$ and $\dim P_{V_0} = 2 + 3 \cdot 2 = 8$, and $1 \cdot 8 + 2 \cdot 8 = 24$. For $S_4$ at $p = 3$, $\det C = 3$, and each $P_j$ has dimension $3$, so $\sum_j n_j \dim P_j = 3(1 + 1 + 3 + 3) = 24$.

::: figure fig:modr-cartan {fig=a8-modr-cartan width=0.9}
The product $D^{\mathsf T}D$ for $S_4$ at $p = 2$. The entry $4$ counts the four rows with a $1$ in the first column, and the entry $2$ counts the rows with a $1$ in both columns.
:::

In each example here, $\det C$ is a power of $p$. The package finds $\det C = 16$ and $9$ for $S_5$ at $p = 2$ and $3$.

::: check chk:modr-cartan
1. Find $C$ for $C_2 \times C_2$ at $p = 2$.
2. Use $C_{S_3, 2}$ to find $\dim P_1$ and $\dim P_{V_0}$, and check that $|G| = \sum_j n_j\dim P_j$.
3. Find $C$ for $S_4$ at $p = 3$ from $D_{S_4, 3}$.
:::
