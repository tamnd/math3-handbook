---
title: Blocks
---

The matrix $C_{S_3, 2} = \operatorname{diag}(2, 1)$ splits into two blocks, and $C_{S_4, 2}$ does not. This splitting comes from the center of $k[G]$.

## Blocks of k[G]

A central idempotent $f \ne 0$ is primitive if it is not the sum of two nonzero orthogonal central idempotents. Since $Z(k[G])$ has finite dimension, $1 = f_1 + \dots + f_s$ with orthogonal primitive central idempotents $f_i$. They are unique: for a primitive central idempotent $f$, each $ff_i$ is $0$ or $f$ and also $0$ or $f_i$, so $f$ is one of the $f_i$.

::: definition def:modr-block (Block)
The **block of a group algebra** $k[G]$ for $f_i$ is the two-sided ideal $B_i = k[G]f_i$. Then $k[G] = B_1 \times \dots \times B_s$ as rings.
:::

::: lean def:modr-block
:::

A module $M$ is $f_1M \oplus \dots \oplus f_sM$, so an indecomposable module lies in one block: one $f_i$ acts on it as $1$, and the others as $0$. Then $f_i$ acts as $1$ on all its composition factors. So each $P_j$ and its factors lie in one block, and $C$ is block diagonal.

The blocks also split $\operatorname{Irr}(G)$. Let $\rho$ have its matrices in $\mathrm{GL}_d(R)$. A class sum $z_K$ acts as the scalar $\omega_\chi(z_K)$ (@def:chor-central-character), and $\rho(z_K)$ has entries in $R$, so $\omega_\chi(z_K) \in R$. The reduction of $z_K$ is the class sum in $k[G]$, which acts on $k^d$ as $\theta(\omega_\chi(z_K))$. The class sums span $Z(k[G])$, by the proof of @prop:chor-class-sums. So the center acts on $k^d$ by scalars, and exactly one $f_i$ acts as $1$. So all the composition factors of $\bar\chi$ lie in one block, which is the block of $\chi$.

For $S_3$ at $p = 2$ there are two blocks, $\{1, \operatorname{sgn}\}$ and $\{\chi_2\}$. For $S_3$ at $p = 3$ and $S_4$ at $p = 2$ there is one, since $C$ is not block diagonal. For $S_4$ at $p = 3$, @fig:modr-blocks shows three: $\{1, \operatorname{sgn}, \chi_2\}$, $\{\chi_3\}$ and $\{\chi_3'\}$.

::: figure fig:modr-blocks {fig=a8-modr-blocks width=0.9}
The irreducible characters of $S_4$, grouped into blocks for $p = 2$ and for $p = 3$, with the simple modules of each block below it.
:::

## Defect zero

::: theorem thm:modr-defect-zero (Blocks of defect zero) {lean="none: Mathlib has no theory of Brauer characters and modular representations of finite groups, and the proof is left to a later pass"}
Let $|G| = p^am$ with $p \nmid m$, and let $\chi \in \operatorname{Irr}(G)$ with $p^a \mid \chi(1)$. Then $\chi$ is the only irreducible character in its block. Its reduction $\bar\chi$ is simple and projective, and it is the only simple module of the block.
:::

::: proof
Let $n = \chi(1)$ and $e = e_\chi$ of @thm:chor-central-idempotents. By @thm:bpq-degree-divides, $n/|G| = 1/b$ with $b \mid m$, so $p \nmid b$. The values $\overline{\chi(g)} = \chi(g^{-1})$ are in $\mathbb{Z}[\zeta]$, so $e \in R[G]$. Let $\rho$ have its matrices in $\mathrm{GL}_n(R)$. For $X \in M_n(R)$ put
$$ a_X = \frac{n}{|G|}\sum_{g \in G}\operatorname{tr}\bigl(\rho(g^{-1})X\bigr)\,g \in R[G] . $$
By @thm:chor-fourier-inversion, $\rho(a_X) = X$, and $a_X$ acts as $0$ on the other irreducible representations, so $a_Xe = a_X$. So $\rho$ maps $R[G]e$ onto $M_n(R)$, and it is injective since it is injective on $\mathbb{C}[G]e$. Since $e$ is a central idempotent, $R[G] = R[G]e \times R[G](1 - e)$. Apply $\theta$ to the coefficients. Its kernel on $R[G]e$ is $\mathfrak{p}R[G]e$, so $F[G]\bar e \cong M_n(F)$. Then $k[G] = k[G]\bar e \times k[G](1 - \bar e)$, with $k[G]\bar e \cong M_n(k)$. Its center is $k\bar e$, so $\bar e$ is primitive. So $k[G]\bar e$ is a block with one simple module, of dimension $n$, and this module is projective since it is a summand of $k[G]$. On $\bar\chi$, $\bar e$ acts as $\theta(\rho(e)) = I$, so $\bar\chi$ is this module. For $\psi \ne \chi$, $e$ acts as $0$ on $\psi$, so $\bar e$ acts as $0$ on $\bar\psi$.
:::

We say that such a block has defect zero. Examples are $\chi_2$ of $S_3$ at $p = 2$ and $\chi_3$, $\chi_3'$ of $S_4$ at $p = 3$. For $S_5$, of order $2^3 \cdot 3 \cdot 5$, @fig:modr-defect shows the degrees: none is divisible by $8$, the degree $6$ is divisible by $3$, and the two degrees $5$ are divisible by $5$.

::: figure fig:modr-defect {fig=a8-modr-defect width=0.9}
The seven degrees $1, 1, 4, 4, 5, 5, 6$ of $S_5$, with the full powers $8$, $3$ and $5$ of the primes. A degree is marked for $p$ when the full power divides it.
:::

## Where the theory goes

Each block has a defect group, a $p$-subgroup that measures how far it is from defect zero. Green's correspondence matches the indecomposable modules of $G$ with a vertex $Q$, a $p$-subgroup, with those of $N_G(Q)$. Brauer's main theorems match the blocks of $G$ with a given defect group $Q$ with the blocks of $N_G(Q)$ [@alperin1986]. These tools lead to A26 Representations of Finite Groups of Lie Type (@fig:modr-map).

::: figure fig:modr-map {fig=a8-modr-map width=0.9}
From this chapter to Green's correspondence and Brauer's main theorems, and on to A26 Representations of Finite Groups of Lie Type.
:::

::: check chk:modr-blocks
1. How many blocks does $k[C_p]$ have?
2. Which characters of $A_4$ have defect zero at $p = 3$?
3. Why can the trivial character never have defect zero when $p$ divides $|G|$?
:::
