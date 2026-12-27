---
title: Affine group schemes over a field
---

The units $R^\times$, the additive group of $R$ and the group $\operatorname{SL}_2(R)$ are three rules that give a group for each algebra. In each case a homomorphism from one fixed algebra is the same as an element of the group. For the units the fixed algebra is $K[x, x^{-1}]$. This is all that we ask.

::: definition def:tnag-group-scheme (Affine group scheme)
An **affine group scheme** over $K$ is a functor $G \colon \mathsf{CAlg}_K \to \mathsf{Grp}$ for which there are a commutative algebra $\mathcal{O}(G)$ and bijections $G(R) \cong \operatorname{Hom}(\mathcal{O}(G), R)$ that are natural in $R$. The elements of $G(R)$ are the *points* of $G$ over $R$. A homomorphism $G \to G'$ is a natural transformation whose maps $G(R) \to G'(R)$ are homomorphisms of groups.
:::

We identify $g \in G(R)$ with its homomorphism $\mathcal{O}(G) \to R$, and we write $f(g) \in R$ for its value at $f$. So $\mathcal{O}(G)$ is the *algebra of functions* on $G$. By the Yoneda lemma it is unique up to a unique isomorphism. For homomorphisms $g, h \colon A \to R$ of commutative algebras let $[g, h] \colon A \otimes A \to R$ be the homomorphism $f \otimes f' \mapsto f(g) f'(h)$.

::: theorem thm:tnag-hopf (Affine group schemes are commutative Hopf algebras)
Let $K$ be any field.

1. If $H$ is a commutative Hopf algebra, then $R \mapsto \operatorname{Hom}(H, R)$ is an affine group scheme with the product, the neutral element and the inverse
$$ gh = [g, h] \circ \Delta , \qquad 1 = \eta_R \circ \varepsilon , \qquad g^{-1} = g \circ S . $$ {#eq:tnag-group-law}
2. If $G$ is an affine group scheme, then $\mathcal{O}(G)$ has exactly one structure of a Hopf algebra for which @eq:tnag-group-law is the group law of $G$.
3. Homomorphisms $G \to G'$ correspond to homomorphisms of Hopf algebras $\mathcal{O}(G') \to \mathcal{O}(G)$, by $g \mapsto g \circ \varphi$. So the category of affine group schemes over $K$ is equivalent to the opposite of the category of commutative Hopf algebras.
:::

::: proof
*Part 1.* The product $gh$ is the [[convolution-of-linear-maps|convolution]] of $g$ and $h$. It is a homomorphism of algebras because $R$ is commutative. By @prop:hpfm-convolution it is associative with the unit $\eta_R \circ \varepsilon$. Since $H$ is commutative, $S$ is a homomorphism of algebras by @thm:hpfm-antipode, and so is $g \circ S$. By part 2 of @prop:hpfm-convolution, $g^{-1} g = g \circ (S * 1_H) = g \circ \eta \circ \varepsilon = 1$, and in the same way $g g^{-1} = 1$. For a homomorphism $u \colon R \to R'$ that proposition gives $u \circ (gh) = (u \circ g)(u \circ h)$. So we have a functor to groups.

*Part 2.* Put $A = \mathcal{O}(G)$. The group $G(A \otimes A)$ has the two elements $i_1(f) = f \otimes 1$ and $i_2(f) = 1 \otimes f$. Let $\Delta \in G(A \otimes A)$ be their product $i_1 i_2$. Let $g, h \in G(R)$. The homomorphism $[g, h] \colon A \otimes A \to R$ satisfies $[g, h] \circ i_1 = g$ and $[g, h] \circ i_2 = h$. Since $G$ is a functor to groups, $G([g, h])$ sends the product $i_1 i_2$ to $gh$. So $gh = [g, h] \circ \Delta$ for all $R$, $g$, $h$. Let $\varepsilon$ be the neutral element of $G(K)$. Then $\eta_R \circ \varepsilon$ is the neutral element of $G(R)$. Let $S$ be the inverse of $1_A$ in the group $G(A)$.

Now each law of the group gives a law of the Hopf algebra. In $G(A \otimes A \otimes A)$ let $j_1, j_2, j_3$ be the three inclusions of $A$. By the formula for products $(j_1 j_2) j_3 = (\Delta \otimes 1) \circ \Delta$ and $j_1 (j_2 j_3) = (1 \otimes \Delta) \circ \Delta$, so $\Delta$ is coassociative. In $G(A)$ the equation $1_A \cdot 1 = 1_A$ is $(1 \otimes \varepsilon) \circ \Delta = 1_A$, and $1 \cdot 1_A = 1_A$ is the other counit law. The equations $S \cdot 1_A = 1 = 1_A \cdot S$ in $G(A)$ are the two equations @eq:hpfm-antipode. So $A$ is a Hopf algebra. The structure is unique, since @eq:tnag-group-law forces $\Delta = i_1 i_2$, and then $\varepsilon$ and $S$ are determined.

*Part 3.* By the Yoneda lemma (@thm:yon-lemma) the natural transformations of functors to sets $G \to G'$ are the maps $g \mapsto g \circ \varphi$ for homomorphisms of algebras $\varphi \colon \mathcal{O}(G') \to \mathcal{O}(G)$. If $\varphi$ respects $\Delta$ and $\varepsilon$, then $g \mapsto g \circ \varphi$ respects products by @prop:hpfm-convolution. Conversely, let it respect products. We apply this to $i_1 i_2 = \Delta$ and get $\Delta \circ \varphi = (i_1 \circ \varphi)(i_2 \circ \varphi) = (\varphi \otimes \varphi) \circ \Delta'$. Neutral elements go to neutral elements, so $\varepsilon \circ \varphi = \varepsilon'$. By @thm:hpfm-antipode such a $\varphi$ respects the antipodes. With parts 1 and 2 this is the equivalence.
:::

@fig:tnag-hopf-dictionary shows the two sides. Each picture of the group is read in the other direction in the algebra.

::: figure fig:tnag-hopf-dictionary {fig=f14-tnag-hopf-dictionary width=0.95}
Left: the maps of a group. Right: the maps of its algebra of functions, with all arrows reversed. The formula in the middle connects them, and the last row is the associative law.
:::

## Examples

::: example ex:tnag-groups (Six affine group schemes)
In each case the coproduct comes from the group law, as in @ex:tnag-sl2.

1. The *additive group* $\mathbb{G}_a$ has $\mathbb{G}_a(R) = R$ with addition. Here $\mathcal{O}(\mathbb{G}_a) = K[x]$ and $\Delta(x) = x \otimes 1 + 1 \otimes x$.
2. The *multiplicative group* $\mathbb{G}_m$ has $\mathbb{G}_m(R) = R^\times$. Here $\mathcal{O}(\mathbb{G}_m) = K[x, x^{-1}]$ and $\Delta(x) = x \otimes x$.
3. The *roots of unity* $\mu_n(R) = \{ r \in R : r^n = 1 \}$ have $\mathcal{O}(\mu_n) = K[x]/(x^n - 1)$ with $\Delta(x) = x \otimes x$.
4. The group $\operatorname{GL}_n(R)$ has $\mathcal{O}(\operatorname{GL}_n) = K[x_{ij}, 1/\det]$ with $\Delta(x_{ij}) = \sum_k x_{ik} \otimes x_{kj}$. For a space $V$ of finite dimension $\operatorname{GL}_V(R)$ is the group of the automorphisms of the $R$-module $V \otimes R$. A basis of $V$ makes it $\operatorname{GL}_n$.
5. Let $K$ have the characteristic $p > 0$. Then $\alpha_p(R) = \{ r \in R : r^p = 0 \}$ is a group under addition, since $(r + s)^p = r^p + s^p$. Here $\mathcal{O}(\alpha_p) = K[x]/(x^p)$ with $\Delta(x) = x \otimes 1 + 1 \otimes x$.
6. A finite group $\Gamma$ gives the *constant group* with $\mathcal{O} = K^\Gamma$, the algebra of functions on $\Gamma$. A homomorphism $K^\Gamma \to R$ is a choice of elements $e_g \in R$ with $e_g^2 = e_g$, $e_g e_h = 0$ for $g \neq h$ and $\sum_g e_g = 1$. If $0$ and $1$ are the only idempotents of $R \neq 0$, then exactly one $e_g$ is $1$, and the group of points is $\Gamma$.
:::

::: example ex:tnag-mu-three (Points that you do not see)
The algebra $\mathcal{O}(\mu_3) = K[x]/(x^3 - 1)$ has dimension 3 over each field. The number of points over $K$ varies. Over $\mathbb{Q}$ the only root is $1$, so $\mu_3(\mathbb{Q})$ has one element. Over $\mathbb{C}$ there are three. Over $\mathbb{F}_3$ we have $x^3 - 1 = (x - 1)^3$, so there is one point over $\mathbb{F}_3$ and over each field of characteristic 3. But over $\mathbb{F}_3[e]$ with $e^2 = 0$ there are three: $1$, $1 + e$ and $1 - e$.

In the same way $\alpha_p$ has the single point $0$ over each field, and its algebra has dimension $p$. So the points over fields do not determine the group. The functor on all algebras does.
:::

Items 2 and 3 have a common form. The algebras are the group algebras $K[\mathbb{Z}]$ and $K[\mathbb{Z}/n]$.

::: definition def:tnag-diagonalizable (Diagonalizable group scheme)
Let $\Gamma$ be an abelian group, written with multiplication. The affine group scheme $D(\Gamma)$ with $\mathcal{O}(D(\Gamma)) = K[\Gamma]$ and $\Delta(\gamma) = \gamma \otimes \gamma$ has the points $D(\Gamma)(R) = \operatorname{Hom}(\Gamma, R^\times)$. An affine group scheme that is isomorphic to some $D(\Gamma)$ is a **diagonalizable group scheme**.
:::

So $\mathbb{G}_m = D(\mathbb{Z})$ and $\mu_n = D(\mathbb{Z}/n)$. The group $\mathbb{G}_a$ is not diagonalizable: the group-like elements of $K[\Gamma]$ span it, and in $K[x]$ the only group-like element is $1$ (@exr:tnag-ga-gm).

## Algebraic groups and closed subgroups

::: definition def:tnag-algebraic (Algebraic and finite)
An affine group scheme $G$ is *algebraic* if $\mathcal{O}(G)$ is a finitely generated algebra. It is *finite* if $\mathcal{O}(G)$ has finite dimension. A homomorphism $f \colon N \to G$ is a *closed embedding* if $\mathcal{O}(G) \to \mathcal{O}(N)$ is surjective.
:::

The groups in @ex:tnag-groups are algebraic, and items 3, 5 and 6 are finite. The group $D(\Gamma)$ is algebraic exactly if $\Gamma$ is finitely generated. If $\Gamma$ has finitely many generators, then they and their inverses generate $K[\Gamma]$. Conversely, finitely many elements of $K[\Gamma]$ involve finitely many $\gamma$, and the algebra that they generate lies in $K[\Gamma']$ for a finitely generated subgroup $\Gamma'$.

A *Hopf ideal* of a commutative Hopf algebra $A$ is an ideal $J$ with
$$ \Delta(J) \subseteq J \otimes A + A \otimes J , \qquad \varepsilon(J) = 0 , \qquad S(J) \subseteq J . $$

::: proposition prop:tnag-closed (Closed subgroups are Hopf ideals)
Let $G$ be an affine group scheme and $A = \mathcal{O}(G)$. If $J$ is a Hopf ideal of $A$, then $N(R) = \{ g \in G(R) : f(g) = 0 \text{ for all } f \in J \}$ is a subgroup of $G(R)$, and $N$ is an affine group scheme with $\mathcal{O}(N) = A/J$. The kernel of a surjective homomorphism of Hopf algebras $A \to B$ is a Hopf ideal. So each closed embedding is an isomorphism onto one of these $N$.
:::

::: proof
The kernel of $A \otimes A \to A/J \otimes A/J$ is $J \otimes A + A \otimes J$. So for a Hopf ideal the maps $\Delta$, $\varepsilon$ and $S$ induce maps on $A/J$, and $A/J$ is a Hopf algebra. Its points are the homomorphisms $A \to R$ that vanish on $J$, with the product of $G(R)$. Conversely let $\pi \colon A \to B$ be surjective with the kernel $J$. Then $(\pi \otimes \pi) \Delta(J) = \Delta \pi(J) = 0$, so $\Delta(J)$ lies in the kernel $J \otimes A + A \otimes J$ of $\pi \otimes \pi$. Also $\varepsilon(J) = \varepsilon \pi(J) = 0$ and $\pi S(J) = S \pi(J) = 0$. The last claim is $B \cong A/J$.
:::

For example $\operatorname{SL}_n$ is the closed subgroup of $\operatorname{GL}_n$ of the ideal $(\det - 1)$, and $\mu_n$ is the one of $\mathbb{G}_m$ of the ideal $(x^n - 1)$. The ideal $(x^2)$ of $K[x]$ is no Hopf ideal in characteristic 0. We have $\Delta(x^2) = x^2 \otimes 1 + 2 x \otimes x + 1 \otimes x^2$, and $2 x \otimes x$ is not $0$ in $K[x]/(x^2) \otimes K[x]/(x^2)$. In terms of points: $r^2 = 0$ and $s^2 = 0$ do not give $(r + s)^2 = 0$.

::: check chk:tnag-group-schemes
1. Which homomorphism of groups belongs to the map $K[x, x^{-1}] \to K[x, x^{-1}]$ with $x \mapsto x^2$? Is it a closed embedding?
2. Let $f \colon G \to G'$ be a homomorphism. Why is $R \mapsto \ker(G(R) \to G'(R))$ a closed subgroup of $G$?
3. For which $n$ and which $K$ is $\mu_n$ over $K$ isomorphic to the constant group $\mathbb{Z}/n$?
:::
