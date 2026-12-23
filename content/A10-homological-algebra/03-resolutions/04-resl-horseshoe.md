---
title: The horseshoe lemma
---

## From the ends to the middle

Take the exact sequence $0 \to \mathbb{Z}/2 \xrightarrow{2} \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$, and resolve both ends by $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$. Can we build a resolution of the middle from the two? The sum of the two complexes is wrong: it resolves $\mathbb{Z}/2 \oplus \mathbb{Z}/2$. The matrix needs one more entry, which goes from the right side to the left side.

::: theorem thm:resl-horseshoe (Horseshoe lemma) {lean="none: the proof is long and is left to a later pass"}
Let $0 \to A' \xrightarrow{i} A \xrightarrow{p} A'' \to 0$ be exact in an abelian category.

1. Let $\varepsilon'\colon P' \to A'$ and $\varepsilon''\colon P'' \to A''$ be projective resolutions. Then $A$ has a projective resolution $\varepsilon\colon P \to A$ with $P_n = P'_n \oplus P''_n$ and
$$ d(a, c) = (d'a + \theta c,\ d''c), \qquad \varepsilon(a, c) = i\varepsilon'a + \lambda c $$ {#eq:resl-horseshoe}
for some morphisms $\theta_n\colon P''_n \to P'_{n-1}$ and $\lambda\colon P''_0 \to A$. The inclusions and the projections form an exact sequence of complexes $0 \to P' \to P \to P'' \to 0$ over the given sequence.
2. Let $\eta'\colon A' \to I'$ and $\eta''\colon A'' \to I''$ be injective resolutions. Then $A$ has an injective resolution $\eta\colon A \to I$ with $I^n = I'^n \oplus I''^n$, such that the inclusions and the projections form an exact sequence of complexes $0 \to I' \to I \to I'' \to 0$ over the given sequence.
:::

This is the **horseshoe lemma**. The name comes from the given data in @fig:resl-horseshoe: two columns and the bottom row, open at the top. We write morphisms from a sum with letters $a$ and $c$, as for modules.

::: figure fig:resl-horseshoe {fig=a10-resl-horseshoe width=0.95}
The horseshoe. The black part is given: the exact row at the bottom and the resolutions of its ends. The colored middle column is built from below. The dashed arrows are $\lambda$ and $\theta_n$, which go from the right column to the left.
:::

::: proof
Part 2 is part 1 in $\mathcal{A}^{\mathrm{op}}$. For part 1, @eq:resl-horseshoe gives $\varepsilon d = 0$ and $d^2 = 0$ exactly when
$$ i\varepsilon'\theta_1 + \lambda d''_1 = 0, \qquad d'_{n-1}\theta_n + \theta_{n-1}d''_n = 0 \quad (n \geq 2) . $$ {#eq:resl-theta}

*The arrows $\lambda$ and $\theta_1$.* Since $p$ is epi, there is $\lambda\colon P''_0 \to A$ with $p\lambda = \varepsilon''$. Then $p\lambda d''_1 = \varepsilon''d''_1 = 0$, so $\lambda d''_1 = i\mu$ for one morphism $\mu\colon P''_1 \to A'$. Since $\varepsilon'$ is epi, there is $\theta_1$ with $\varepsilon'\theta_1 = -\mu$.

*The arrow $\theta_2$.* We have $i\mu d''_2 = \lambda d''_1d''_2 = 0$, and $i$ is mono, so $\mu d''_2 = 0$. Hence $\varepsilon'(-\theta_1d''_2) = 0$, and @lem:resl-lift gives $\theta_2$ with $d'_1\theta_2 = -\theta_1d''_2$.

*The arrows $\theta_n$ for $n \geq 3$.* We have $d'_{n-2}(-\theta_{n-1}d''_n) = \theta_{n-2}d''_{n-1}d''_n = 0$. So @lem:resl-lift gives $\theta_n$ with $d'_{n-1}\theta_n = -\theta_{n-1}d''_n$.

*The middle is a resolution.* The sequence $0 \to P' \to P \to P'' \to 0$ is an exact sequence of complexes. In its long exact cohomology sequence (@thm:lexh-long-exact) the terms $H^i(P')$ and $H^i(P'')$ are $0$ for $i \neq 0$. So $H^i(P) = 0$ for $i \neq 0$, and $0 \to H^0(P') \to H^0(P) \to H^0(P'') \to 0$ is exact. The morphisms induced by $\varepsilon'$, $\varepsilon$ and $\varepsilon''$ map this sequence to the given one, because $\varepsilon(a, 0) = i\varepsilon'a$ and $p\varepsilon(a, c) = \varepsilon''c$. The outer two are isomorphisms, so the middle one is an isomorphism by the five lemma (@thm:chcx-five).
:::

The sequence $0 \to P' \to P \to P'' \to 0$ splits in each degree. So every additive functor $F$ gives an exact sequence of complexes $0 \to F(P') \to F(P) \to F(P'') \to 0$, also when $F$ is not exact. Its long exact sequence is the main tool of Chapter 4. By @eq:resl-theta, $\theta$ is a morphism of complexes from $P''[-1]$ to $P'$, and $P$ is its cone (@def:lexh-cone) with the summands in the other order.

::: example ex:resl-horseshoe-z4 (The middle of the opening sequence)
Here $P'$ and $P''$ are both $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$, and $i(1) = 2$. The arrow $\lambda\colon \mathbb{Z} \to \mathbb{Z}/4$ must lift $\varepsilon''(1) = 1$, and we take $\lambda(1) = 1$. Then $\lambda d''(1) = 2 = i(1)$, so $\mu(1) = 1$ in $\mathbb{Z}/2$. We need an integer $\theta_1$ with $\varepsilon'\theta_1 = -\mu$, so any odd number, and we take $-1$. The result is
$$ 0 \to \mathbb{Z}^2 \xrightarrow{\ \left(\begin{smallmatrix} 2 & -1 \\ 0 & 2 \end{smallmatrix}\right)\ } \mathbb{Z}^2 \xrightarrow{\ (2 \ \ 1)\ } \mathbb{Z}/4 \to 0 . $$
Check: the composite sends $(a, c)$ to $2(2a - c) + 2c = 4a = 0$. The determinant of the matrix is $4$, so the cokernel has four elements. The second column gives $e_1 = 2e_2$, so the cokernel is cyclic, with the generator $e_2$.

With $\theta_1 = 0$, or any even number, the cokernel is $\mathbb{Z}/2 \oplus \mathbb{Z}/2$. Chapter 5 turns this into a classification of extensions.
:::

::: check chk:resl-horseshoe
1. Write the horseshoe for $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$, with $P' = \mathbb{Z}$ in degree $0$.
2. Let $A = A' \oplus A''$. Which $\lambda$ and $\theta$ can you take?
3. The middle column has the ranks $2, 2$, but $\mathbb{Z}/4$ has a resolution with the ranks $1, 1$. Which statement of @sec:resl-comparison compares the two?
:::
