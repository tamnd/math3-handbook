---
title: The groups in degrees 0 and -1
---

The kernel and the cokernel of the norm map are the first two Tate groups. We define them here by formulas, and Section 3 gives a definition in all degrees that agrees with these formulas.

::: definition def:tcoh-tate-low (Tate groups in degrees 0 and -1) {lean="none: Mathlib builds these groups inside tateCohomology from the complex tateComplex, with the map Rep.tateNorm between the degrees -1 and 0; we use the quotients here"}
Let $G$ be a finite group and $M$ a $G$-module. The **Tate groups** of degree $0$ and $-1$ are
$$ \widehat{H}^0(G, M) = M^G/N_GM , \qquad \widehat{H}^{-1}(G, M) = \ker(N_G)/I_GM , $$ {#eq:tcoh-tate-low}
where $\ker(N_G) = \{ m \in M : N_Gm = 0 \}$. They are the cokernel and the kernel of the norm map $M_G \to M^G$ of @eq:tcoh-norm-map.
:::

A homomorphism $f\colon M \to M'$ of $G$-modules commutes with $N_G$, and it maps $M^G$ into $M'^G$ and $I_GM$ into $I_GM'$. So it induces maps $f_*$ on $\widehat{H}^0$ and $\widehat{H}^{-1}$, and both groups are functors of $M$. Since $N_G$ acts as $\lvert G \rvert$ on $M^G$, the group $\widehat{H}^0(G, M)$ is killed by $\lvert G \rvert$. The same holds for $\widehat{H}^{-1}$: if $N_Gm = 0$, then $\lvert G \rvert m = \sum_g (m - gm)$ lies in $I_GM$.

::: example ex:tcoh-low-examples (Three modules)
1. Let $M = \mathbb{Z}$ with the trivial action. Then $N_G$ is multiplication by $n = \lvert G \rvert$. It is injective, and $I_G\mathbb{Z} = 0$. So $\widehat{H}^0(G, \mathbb{Z}) = \mathbb{Z}/n$ and $\widehat{H}^{-1}(G, \mathbb{Z}) = 0$.
2. Let $M = \mathbb{Z}[G]$ with $G$ acting by left multiplication. An element $x = \sum_g a_g g$ is fixed by $G$ exactly when all $a_g$ are equal, so $M^G = \mathbb{Z}N_G = N_GM$ and $\widehat{H}^0 = 0$. Also $N_Gx = \varepsilon(x)N_G$, so $\ker(N_G) = I_G = I_GM$ and $\widehat{H}^{-1} = 0$.
3. Let $G = \{1, \tau\}$ act on $M = \mathbb{C}^\times$ by complex conjugation. We write the group $M$ with multiplication, so $N_Gz = z\bar z$ and $I_GM$ is the set of the quotients $\tau(z)/z = \bar z/z$. Then $\widehat{H}^0 = \mathbb{R}^\times/\mathbb{R}_{>0}$ has order $2$. The kernel of the norm is the unit circle. Each $w$ on the circle is $\bar z/z$ for a square root $z$ of $\bar w$, since then $\lvert z \rvert = 1$ and $\bar z/z = \bar z^2 = w$. So $\widehat{H}^{-1} = 0$.
:::

In the third example $H^1(G, \mathbb{C}^\times) = 0$ by Hilbert's Theorem 90 (@thm:grco-hilbert-90). Section 6 finds all Tate groups of this module.

::: pitfall pit:tcoh-low-not-old (A new group in degree 0)
The group $\widehat{H}^0(G, M)$ is a quotient of $H^0(G, M) = M^G$, and $\widehat{H}^{-1}(G, M)$ is a subgroup of $H_0(G, M) = M_G$. They are not the old groups. For $M = \mathbb{Z}$ the old groups are both $\mathbb{Z}$, while the new ones are $\mathbb{Z}/n$ and $0$. Only the degrees $q \geq 1$ and $q \leq -2$ keep the old groups (@prop:tcoh-agree).
:::

## The exact sequence in the middle

Let
$$ 0 \to A \xrightarrow{\ \alpha\ } B \xrightarrow{\ \beta\ } C \to 0 $$ {#eq:tcoh-ses}
be an exact sequence of $G$-modules. We need two connecting maps of A10, and we write them out with cochains and chains. The cohomology sequence has $\delta\colon C^G \to H^1(G, A)$. For $c \in C^G$ choose $b \in B$ with $\beta(b) = c$. Then $\beta(gb - b) = gc - c = 0$, so $gb - b = \alpha(a_g)$ for a unique $a_g \in A$, and $\delta(c)$ is the class of the crossed homomorphism $g \mapsto a_g$ (@lem:grco-crossed).

The homology sequence has $\partial\colon H_1(G, C) \to A_G$. We compute $H_1$ with the bar resolution (@thm:grco-bar). By @eq:grco-resolution a $1$-chain is a finite sum $\sum_g [g] \otimes c_g$, and the boundary of $[g] \otimes c$ is $g^{-1}c - c$, since $[g]$ has the boundary $g[\,] - [\,]$ and $g[\,] \otimes c = [\,] \otimes g^{-1}c$. So a $1$-cycle has $\sum_g (g^{-1}c_g - c_g) = 0$. Choose $b_g \in B$ with $\beta(b_g) = c_g$. Then $\sum_g (g^{-1}b_g - b_g) = \alpha(a)$ for a unique $a \in A$, and $\partial$ maps the class of the cycle to the class of $a$ in $A_G$. This is the usual rule for a connecting map: lift, apply the differential, and pull back.

::: proposition prop:tcoh-norm-sequence (The norm sequence) {lean="none: Mathlib has the long exact sequence of tateCohomology with TateCohomology.δ, but not this sequence with the quotients of def:tcoh-tate-low"}
Let @eq:tcoh-ses be exact. Then the sequence
$$ \begin{aligned} & H_1(G, C) \xrightarrow{\ \partial\ } \widehat{H}^{-1}(G, A) \xrightarrow{\alpha_*} \widehat{H}^{-1}(G, B) \xrightarrow{\beta_*} \widehat{H}^{-1}(G, C) \xrightarrow{\ \delta\ } \\ & \qquad \widehat{H}^{0}(G, A) \xrightarrow{\alpha_*} \widehat{H}^{0}(G, B) \xrightarrow{\beta_*} \widehat{H}^{0}(G, C) \xrightarrow{\ \delta\ } H^1(G, A) \end{aligned} $$ {#eq:tcoh-norm-sequence}
is exact. Here $\partial$ and the last map $\delta$ are induced by the connecting maps of homology and cohomology. The middle map $\delta$ sends the class of $c$ with $N_Gc = 0$ to the class of $a \in A^G$ with $\alpha(a) = N_Gb$, where $b \in B$ is any element with $\beta(b) = c$.
:::

::: proof
The plan is to apply the snake lemma to the three norm maps, and then to check by hand the two ends, where the old connecting maps enter. To show all steps, we also check the exactness in the middle with elements.

*The diagram.* The rows
$$ A_G \xrightarrow{\alpha} B_G \xrightarrow{\beta} C_G \to 0 , \qquad 0 \to A^G \xrightarrow{\alpha} B^G \xrightarrow{\beta} C^G $$
are exact, by the two long exact sequences of A10. The norm maps $N_A$, $N_B$ and $N_C$ of @eq:tcoh-norm-map go from the first row to the second, and they commute with $\alpha$ and $\beta$. Their kernels are the groups $\widehat{H}^{-1}$, and their cokernels are the groups $\widehat{H}^0$. The snake lemma (@thm:chcx-snake) gives an exact sequence from $\ker N_A$ to $\operatorname{coker} N_C$, and its connecting map is the middle map $\delta$ of the statement.

*The map $\delta$ is well defined.* Let $c \in C$ with $N_Gc = 0$, and let $\beta(b) = c$. Then $\beta(N_Gb) = N_Gc = 0$, so $N_Gb = \alpha(a)$ for a unique $a \in A$. Since $\alpha(ga) = gN_Gb = N_Gb = \alpha(a)$ and $\alpha$ is injective, $a \in A^G$. Another lift of $c$ is $b + \alpha(a')$, and it changes $a$ to $a + N_Ga'$. If we replace $c$ by $c + (gc' - c')$, we can lift it to $b + (gb' - b')$ with $\beta(b') = c'$, and $N_G$ kills $gb' - b'$. So the class of $a$ in $A^G/N_GA$ depends only on the class of $c$ in $\ker(N_C)/I_GC$.

*The left end.* First, $\partial$ maps into $\widehat{H}^{-1}(G, A)$. With the notation above, $\alpha(N_Ga) = \sum_g (N_Gg^{-1}b_g - N_Gb_g) = 0$, because $N_Gg^{-1} = N_G$. Since $\alpha$ is injective, $N_Ga = 0$. Now let $x \in \widehat{H}^{-1}(G, A)$ with $\alpha_*x = 0$. Then $x$ lies in the kernel of $A_G \to B_G$, which is the image of $\partial$ by the homology sequence. Conversely $\alpha_*\partial = 0$ holds already in $B_G$. So the sequence is exact at $\widehat{H}^{-1}(G, A)$.

*Exactness at $\widehat{H}^{-1}(G, B)$.* We have $\beta\alpha = 0$. Let $b \in \ker(N_B)$ with $\beta(b) \in I_GC$, say $\beta(b) = \sum_i (g_ic_i - c_i)$. Lift each $c_i$ to $b_i$, and put $b' = b - \sum_i (g_ib_i - b_i)$. Then $\beta(b') = 0$, so $b' = \alpha(a)$. Also $\alpha(N_Ga) = N_Gb' = N_Gb = 0$, so $a \in \ker(N_A)$, and the class of $b$ is $\alpha_*$ of the class of $a$.

*Exactness at $\widehat{H}^{-1}(G, C)$.* If $b \in \ker(N_B)$, then $b$ is a lift of $\beta(b)$ with $N_Gb = 0 = \alpha(0)$, so $\delta\beta_* = 0$. Conversely, let $\delta$ of the class of $c$ be $0$. Then $N_Gb = \alpha(a)$ with $a = N_Ga''$ for some $a'' \in A$. The element $b' = b - \alpha(a'')$ is another lift of $c$, and $N_Gb' = \alpha(a) - \alpha(N_Ga'') = 0$. So the class of $c$ is $\beta_*$ of the class of $b'$.

*Exactness at $\widehat{H}^0(G, A)$.* If $\alpha(a) = N_Gb$, then $\alpha(a) \in N_GB$, so $\alpha_*\delta = 0$. Conversely, let $a \in A^G$ with $\alpha(a) = N_Gb$ for some $b \in B$. Then $c = \beta(b)$ has $N_Gc = \beta(\alpha(a)) = 0$, and by definition $\delta$ maps the class of $c$ to the class of $a$.

*Exactness at $\widehat{H}^0(G, B)$.* We have $\beta\alpha = 0$. Let $b \in B^G$ with $\beta(b) = N_Gc$. Choose $b''$ with $\beta(b'') = c$. Then $b - N_Gb''$ lies in $B^G$ and in $\ker \beta$, so it is $\alpha(a)$ with $a \in A^G$. So the class of $b$ is $\alpha_*$ of the class of $a$.

*The right end.* The connecting map $\delta\colon C^G \to H^1(G, A)$ kills $N_GC$. Indeed, if $c = N_Gc'$ and $\beta(b') = c'$, then $b = N_Gb'$ is a lift of $c$ with $gb - b = 0$ for all $g$, so the crossed homomorphism is $0$. So $\delta$ induces a map on $\widehat{H}^0(G, C)$. Its kernel is the image of $B^G$, by the exactness of the cohomology sequence at $C^G$. This image is also the image of $\beta_*$, so the sequence is exact at $\widehat{H}^0(G, C)$.
:::

The proposition is the part of the long sequence that the two old sequences cannot give. Together they make a sequence that goes on to the left with the homology groups and to the right with the cohomology groups. Section 3 makes this sequence exact at every place.

::: example ex:tcoh-norm-sequence-c2 (Back to the sign module)
For the sequence @eq:tcoh-opening-sequence the groups of @eq:tcoh-norm-sequence are $0$, $0$, $\mathbb{Z}/2$, $\mathbb{Z}/2$, $0$, $0$ in the places from $\widehat{H}^{-1}(G, A)$ to $\widehat{H}^0(G, C)$. So $\delta$ must be an isomorphism. We check it with the formula: the class of $1 \in \mathbb{Z}^-$ lifts to $b = 1 \in \mathbb{Z}[G]$, and $N_Gb = 1 + \tau$ is the image of $a = 1 \in \mathbb{Z}$. So $\delta$ maps the generator to the generator of $\mathbb{Z}/2$.
:::

::: check chk:tcoh-degrees-zero
1. Let $G$ be cyclic of order $4$ with generator $\sigma$, and let $\sigma$ act on $M = \mathbb{Z}/5$ as multiplication by $2$. Find $\widehat{H}^0(G, M)$ and $\widehat{H}^{-1}(G, M)$.
2. Show that $\widehat{H}^{-1}(G, \mathbb{Z}^-) = \mathbb{Z}/2$ for $G$ of order $2$, directly from @eq:tcoh-tate-low.
3. Apply @prop:tcoh-norm-sequence to $0 \to \mathbb{Z} \xrightarrow{\,2\,} \mathbb{Z} \to \mathbb{Z}/2 \to 0$ with the trivial action of a group of order $2$. Which maps are isomorphisms?
:::
