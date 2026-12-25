---
title: The group algebra over the complex numbers
---

A6 found the shape of $\mathbb{C}[G]$ from the theory of semisimple rings: $\mathbb{C}[G] \cong M_{n_1}(\mathbb{C}) \times \dots \times M_{n_r}(\mathbb{C})$, with $|G| = n_1^2 + \dots + n_r^2$ and $r$ the number of conjugacy classes (A6, @thm:artw-sum-of-squares). So $G$ has exactly $r$ irreducible representations over $\mathbb{C}$, of degrees $n_1, \dots, n_r$. We now see the same facts inside the regular representation, where $G$ acts on $\mathbb{C}[G]$ by left multiplication (@def:rgal-regular).

::: theorem thm:msk-regular (The regular representation) {lean="none: the proof needs the decomposition of the regular representation into irreducible ones with their multiplicities, which is long and left to a later pass"}
Let $W$ be an irreducible representation of $G$ over $\mathbb{C}$. Then $\operatorname{Hom}_G(\mathbb{C}[G], W) \cong W$, so $W$ occurs in $\mathbb{C}[G]$ exactly $\dim W$ times. Hence $G$ has finitely many irreducible representations $W_1, \dots, W_r$ up to equivalence, and
$$ \mathbb{C}[G] \cong W_1^{\dim W_1} \oplus \dots \oplus W_r^{\dim W_r}, \qquad |G| = (\dim W_1)^2 + \dots + (\dim W_r)^2 . $$
:::

::: proof
Send an intertwining map $f$ to $f(1) \in W$. Since $f(a) = f(a \cdot 1) = af(1)$, the map $f$ is determined by $f(1)$. For each $w \in W$, the map $a \mapsto aw$ is $G$-linear and sends $1$ to $w$. So $f \mapsto f(1)$ is an isomorphism onto $W$, and $m_W(\mathbb{C}[G]) = \dim W$ by @prop:msk-multiplicity-hom. Each irreducible $W$ thus occurs in $\mathbb{C}[G]$, which has finite dimension $|G|$, so there are finitely many. Counting dimensions gives the sum of squares.
:::

For $S_4$ the degrees are $1, 1, 2, 3, 3$, and $24 = 1 + 1 + 4 + 9 + 9$, as in @fig:msk-isotypic. For $S_3$ the degrees are $1, 1, 2$, and $6 = 1 + 1 + 4$. The map $a \mapsto (\varepsilon(a), \operatorname{sgn}(a), \rho(a))$ is the isomorphism $\mathbb{C}[S_3] \cong \mathbb{C} \times \mathbb{C} \times M_2(\mathbb{C})$ of A6, @prop:artw-cs3. @fig:msk-regular shows it as a block matrix.

::: figure fig:msk-regular {fig=a8-msk-regular width=0.95}
$\mathbb{C}[S_3] \cong \mathbb{C} \times \mathbb{C} \times M_2(\mathbb{C})$. The images of $r$, of $s_3$ and of a general element as block diagonal matrices with blocks of sizes $1$, $1$ and $2$.
:::

For the cyclic group $C_N$ with generator $g$, all $N$ irreducible representations have degree $1$: $g \mapsto \omega^k$ with $\omega = e^{2\pi i/N}$. In the regular representation $g$ is the shift $Se_j = e_{j+1}$, indices mod $N$. The Fourier basis $f_k$ of A2 satisfies $Sf_k = \omega^{-k}f_k$, so it splits $\mathbb{C}[C_N]$ into $N$ invariant lines. The change of basis is the unitary matrix $U$ with $U_{jk} = \omega^{jk}/\sqrt{N}$ (A2, @prop:cip-dft-unitary), shown for $N = 8$ in @fig:msk-dft.

::: figure fig:msk-dft {fig=a8-msk-dft width=0.95}
The matrix $U$ of the Fourier basis of $\mathbb{C}[C_8]$. The needle in row $j$ and column $k$ points in the direction of $\omega^{jk}$, with $\omega = e^{2\pi i/8}$.
:::

## The Fourier transform

::: definition def:msk-fourier (Fourier transform on a finite group)
Let $f : G \to \mathbb{C}$. The **Fourier transform on a finite group** $G$ sends $f$ to the matrix $\hat{f}(\rho) = \sum_{g \in G} f(g)\rho(g)$ at each representation $\rho$ of $G$. The Fourier transform of $f$ is the list $\hat{f}(\rho_1), \dots, \hat{f}(\rho_r)$ over the irreducible representations $\rho_i$ on $W_i$.
:::

::: lean def:msk-fourier
:::

With $f$ seen as $a = \sum_g f(g)g$ in $\mathbb{C}[G]$, $\hat{f}(\rho) = \rho(a)$. The product in $\mathbb{C}[G]$ is the convolution $(f * h)(g) = \sum_{xy = g} f(x)h(y)$, so $\widehat{f * h}(\rho) = \hat{f}(\rho)\hat{h}(\rho)$. The Fourier transform is an isomorphism of algebras $\mathbb{C}[G] \to \prod_i \operatorname{End}(W_i)$. It is injective: if $\rho_i(a) = 0$ for all $i$, then $a$ acts as $0$ on $\mathbb{C}[G]$ by @thm:msk-regular, so $a = a \cdot 1 = 0$. Both sides have dimension $|G|$. For $C_N$ and the representation $g \mapsto \omega^{-k}$, $\hat{f}$ is $\sqrt{N}X_k$ with $X$ the discrete Fourier transform of A2, @def:cip-dft. Section 3.5 inverts the Fourier transform by a formula.

::: check chk:msk-group-algebra
1. Why has no group of order $6$ an irreducible representation of degree $3$?
2. A group of order $8$ has exactly $4$ representations of degree $1$. What are the other degrees?
3. Let $f(1) = 1$ and $f(g) = 0$ for $g \neq 1$. Find $\hat{f}(\rho)$.
:::
