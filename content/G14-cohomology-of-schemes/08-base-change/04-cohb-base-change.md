---
title: The base change theorem
---

## The map at one point

Grauert's theorem needs a reduced base and the numbers $h^i(y)$ at all points. The theorem of this section needs neither. It looks at one point $y$ and at one map.

::: definition def:cohb-map (The base change map at a point) {lean="none: the definition uses higher direct images of coherent sheaves, which this library has not stated yet"}
Let $f : X \to Y$ be a proper morphism, $Y$ locally Noetherian, and $\mathcal{F}$ a coherent sheaf on $X$. For $y \in Y$ and $i \in \mathbb{Z}$ let
$$ \varphi^i(y) : R^if_\ast\mathcal{F} \otimes \kappa(y) \to H^i(X_y, \mathcal{F}_y) $$ {#eq:cohb-map}
be the base change map @eq:cech-base-change for $\operatorname{Spec}\kappa(y) \to Y$. For $i < 0$ both sides are $0$.
:::

Let $\mathcal{F}$ be flat over $Y = \operatorname{Spec} A$, and let $K^\bullet$ be as in @thm:cohb-complex. Then $\varphi^i(y)$ is the natural map $H^i(K^\bullet) \otimes_A \kappa(y) \to H^i(K^\bullet \otimes_A \kappa(y))$. Cocycles modulo $y$ need not come from cocycles, and this is why the map can fail to be onto. @fig:cohb-ranks shows the reason: a rank drops at $y$, and the kernel at $y$ becomes too large.

We say that $R^if_\ast\mathcal{F}$ *commutes with base change* on an open set $V \subseteq Y$ if for each morphism $g : Y' \to V$ the map $g^\ast R^if_\ast\mathcal{F} \to R^if'_\ast\mathcal{F}'$ is an isomorphism. The morphism $g$ is arbitrary here. For flat $g$ this always holds (@thm:cech-flat-base-change).

::: theorem thm:cohb-base-change (Cohomology and base change) {lean="none: the statement uses higher direct images of coherent sheaves, which this library has not stated yet"}
Let $Y$ be a locally Noetherian scheme, $f : X \to Y$ a proper morphism and $\mathcal{F}$ a coherent sheaf on $X$ that is flat over $Y$. Let $y \in Y$ and $i \in \mathbb{Z}$, and suppose that $\varphi^i(y)$ is onto.

1. There is an open neighbourhood $V$ of $y$ such that $R^if_\ast\mathcal{F}$ commutes with base change on $V$. In particular $\varphi^i(y')$ is an isomorphism for all $y' \in V$.
2. The map $\varphi^{i-1}(y)$ is onto if and only if $R^if_\ast\mathcal{F}$ is locally free in a neighbourhood of $y$.
:::

This is the theorem on **cohomology and base change**. The plan of the proof has four steps.

1. Near $y$ choose bases such that $d^i$ is an identity matrix and a block $D$ that vanishes at $y$.
2. Show that $\varphi^i(y)$ is onto exactly if $D = 0$ near $y$.
3. If $D = 0$, then the cocycles form a direct summand, and the claim 1 is linear algebra.
4. Apply the steps 1 and 2 to $d^{i-1}$, and read freeness of $H^i$ from its block.

::: proof
The claims are local on $Y$. So let $Y = \operatorname{Spec} A$, and let $K^\bullet$ be as in @thm:cohb-complex with all $K^j$ free. Let $\mathfrak{p}$ be the prime ideal of $y$ and $\kappa = \kappa(y)$. During the proof we make $Y$ smaller finitely many times. For $i < 0$ all groups are $0$. We put $K^j = 0$ for $j < 0$.

*Step 1.* Let $r$ be the rank of $d^i \otimes \kappa$. The matrix of $d^i$ has a minor of size $r$ that does not vanish at $y$. We make $Y$ smaller so that it is a unit in $A$. By row and column operations there are bases of $K^i$ and $K^{i+1}$ with
$$ d^i = \begin{pmatrix} I_r & 0 \\ 0 & D \end{pmatrix} , $$ {#eq:cohb-block}
where $I_r$ is the identity matrix. All entries of $D$ vanish at $y$, since $d^i \otimes \kappa$ has only the rank $r$. Let $s = k_i - r$ be the number of columns of $D$. Then $\ker(d^i \otimes \kappa) = 0 \oplus \kappa^s$, and the kernel $Z^i$ of $d^i$ is $0 \oplus \ker D$.

*Step 2.* The group $H^i(K^\bullet \otimes \kappa)$ is the quotient of $\ker(d^i \otimes \kappa)$ by the image of $d^{i-1} \otimes \kappa$. Each element of this image is a combination of values of elements of $Z^i$. So $\varphi^i(y)$ is onto exactly if the values of $Z^i$ at $y$ span $\ker(d^i \otimes \kappa) = \kappa^s$. If $D = 0$ in a neighbourhood of $y$, this is true. Conversely, suppose that it is true. Then there are $v_1, \dots, v_s \in \ker D$ whose values at $y$ are a basis of $\kappa^s$. By Nakayama's lemma (@thm:jrad-nakayama) they generate the module $A_\mathfrak{p}^s$. So $D = 0$ over $A_\mathfrak{p}$, and then also over a neighbourhood of $y$.

*Step 3.* Let $\varphi^i(y)$ be onto. We make $Y$ smaller so that $D = 0$. Then $K^i = P \oplus Z^i$, where $P$ and $Z^i$ are free of the ranks $r$ and $s$, and $d^i$ maps $P$ isomorphically to a direct summand of $K^{i+1}$. So for every $A$-module $M$ the kernel of $d^i \otimes M$ is $Z^i \otimes_A M$. The functor $- \otimes_A M$ is right exact. Hence the cokernel of $K^{i-1} \otimes M \to Z^i \otimes M$ is
$$ H^i(K^\bullet \otimes_A M) = H^i(K^\bullet) \otimes_A M . $$ {#eq:cohb-right-exact}
We take $M = B$ for homomorphisms $A \to B$. By @thm:cohb-complex and @thm:cech-direct-image this is the claim 1, as in the proof of @thm:cohb-grauert. The last sentence is the case $M = \kappa(y')$.

*Step 4.* We keep $Y$ from Step 3. The differential $d^{i-1}$ is a map $K^{i-1} \to Z^i$ of free modules. Since $Z^i$ is a direct summand of $K^i$, the rank of $d^{i-1} \otimes \kappa$ is the same for both targets. So we can apply Step 1 to $d^{i-1} : K^{i-1} \to Z^i$. We get a block $D'$ with $s'$ rows, whose entries vanish at $y$, and
$$ H^i(K^\bullet) = \operatorname{coker}(d^{i-1} : K^{i-1} \to Z^i) \cong \operatorname{coker} D' . $$ {#eq:cohb-coker}
By Step 2 the map $\varphi^{i-1}(y)$ is onto exactly if $D' = 0$ near $y$. If $D' = 0$, then $H^i(K^\bullet)$ is free of rank $s'$. Conversely, let $H^i(K^\bullet)$ be locally free near $y$. Its rank at $y$ is $s'$, because $D'$ vanishes at $y$. So $A_\mathfrak{p}^{s'} \to H^i(K^\bullet)_\mathfrak{p}$ is a map from a free module onto a free module of the same rank. It splits, and its kernel $N$ is finitely generated with $N \otimes \kappa = 0$. By Nakayama's lemma $N = 0$. So $D' = 0$ over $A_\mathfrak{p}$, and also near $y$.
:::

The opening family illustrates claim 2. In @ex:cohb-line-complex let $y = 0$. The map $\varphi^1(0)$ is an isomorphism $k \to k$, and $\varphi^0(0) : 0 \to k$ is not onto. So $R^1f_\ast\mathcal{E}$ cannot be locally free near $0$. In fact it is $k[t]/(t)$.

## Two consequences

The hypothesis is easy to check in two cases: if the target of $\varphi^i(y)$ is $0$, or if it is generated by the constant function $1$.

::: corollary cor:cohb-vanishing (Vanishing on one fibre) {lean="none: the statement uses higher direct images of coherent sheaves, which this library has not stated yet"}
In the situation of the theorem let $H^{i+1}(X_y, \mathcal{F}_y) = 0$ for a point $y$ and an $i \geq 0$. Then there is an open neighbourhood $V$ of $y$ such that $R^{i+1}f_\ast\mathcal{F}|_V = 0$ and $R^if_\ast\mathcal{F}$ commutes with base change on $V$. If $i = 0$, then moreover $f_\ast\mathcal{F}|_V$ is locally free.
:::

::: proof
The map $\varphi^{i+1}(y)$ is onto, so by the theorem it is an isomorphism, and $R^{i+1}f_\ast\mathcal{F} \otimes \kappa(y) = 0$. The sheaf $R^{i+1}f_\ast\mathcal{F}$ is coherent (@thm:sfin-proper), so it is $0$ near $y$ (@prop:qcoh-nakayama). In particular it is locally free there. By claim 2 the map $\varphi^i(y)$ is onto, and claim 1 applies to $i$. For $i = 0$ the map $\varphi^{-1}(y)$ between zero spaces is onto. So by claim 2 the sheaf $f_\ast\mathcal{F}$ is locally free near $y$.
:::

::: corollary cor:cohb-constants (Only constants on the fibres) {lean="none: the statement uses coherent cohomology in a flat proper family, which this library has not stated yet"}
Let $Y$ be a locally Noetherian scheme and $f : X \to Y$ a flat proper morphism such that $\kappa(y) \to H^0(X_y, \mathcal{O}_{X_y})$ is an isomorphism for all $y \in Y$. Then $\mathcal{O}_Y \to f_\ast\mathcal{O}_X$ is an isomorphism. For each morphism $Y' \to Y$ also $\mathcal{O}_{Y'} \to f'_\ast\mathcal{O}_{X'}$ is an isomorphism, with $X' = X \times_Y Y'$.
:::

::: proof
For each $y$ the space $H^0(X_y, \mathcal{O}_{X_y})$ is generated by the image of $1$, so $\varphi^0(y)$ is onto. Hence $f_\ast\mathcal{O}_X$ commutes with base change on $Y$, and $\varphi^0(y)$ is an isomorphism. As before $\varphi^{-1}(y)$ is onto, so $f_\ast\mathcal{O}_X$ is locally free. Its rank is $1$, and the section $1$ generates each fibre. By @prop:qcoh-nakayama the map $\mathcal{O}_Y \to f_\ast\mathcal{O}_X$ is onto. A map of an invertible sheaf onto an invertible sheaf is an isomorphism. The pullback of this isomorphism to $Y'$ is $\mathcal{O}_{Y'} \to f'_\ast\mathcal{O}_{X'}$.
:::

By @prop:vlc-constants the hypothesis holds if all fibres are nonempty, geometrically connected and geometrically reduced. It is not enough that the fibres are connected and reduced: the morphism $\operatorname{Spec}\mathbb{C} \to \operatorname{Spec}\mathbb{R}$ is flat and proper, and its fibre is connected and reduced.

::: example ex:cohb-all-cubics (All plane cubics)
Let $Y$ be a locally Noetherian scheme and $X \subset \mathbb{P}^2_Y$ a closed subscheme that is flat over $Y$, such that each fibre $X_y$ is a plane cubic over $\kappa(y)$. The cubics can be singular, reducible or nonreduced. Always $H^0(X_y, \mathcal{O}_{X_y}) = \kappa(y)$, $h^1(\mathcal{O}_{X_y}) = 1$ and $H^2(X_y, \mathcal{O}_{X_y}) = 0$ (@prop:cpsp-hypersurface). So $f_\ast\mathcal{O}_X = \mathcal{O}_Y$ by @cor:cohb-constants. By @cor:cohb-vanishing with $i = 1$ the sheaf $R^1f_\ast\mathcal{O}_X$ commutes with base change. Since $\varphi^0(y)$ is onto, it is also locally free, so it is a line bundle. Here $Y$ need not be reduced. For the smooth cubics of @ex:cohb-cubics we now have two line bundles on $Y$, namely $f_\ast\omega$ and $R^1f_\ast\mathcal{O}_X$. By the duality of Chapter 5 their fibres at each point are dual to each other (@cor:sdua-smooth).
:::

How do the two theorems compare? Grauert's theorem starts from numbers at all points and needs a reduced base. @thm:cohb-base-change starts from one map at one point and works over every locally Noetherian base. On a reduced base a constant $h^i$ implies that all $\varphi^i(y)$ are isomorphisms. The converse is false: in the opening example $\varphi^1(y)$ is an isomorphism for all $y$, but $h^1$ jumps.

::: check chk:cohb-base-change

1. Let all fibres of the proper morphism $f$ have $H^2(X_y, \mathcal{F}_y) = 0$, with $\mathcal{F}$ flat over $Y$. For which $i$ does $R^if_\ast\mathcal{F}$ commute with base change?
2. Find $\varphi^0(O)$ and $\varphi^1(O)$ for the family $\mathcal{L}$ of @ex:cohb-elliptic-complex.
3. Let $K^\bullet$ be $k[t]^2 \to k[t]$ with $(a, b) \mapsto ta + t^2b$, in the degrees $0$ and $1$. For which points $t = c$ is $H^0(K^\bullet) \otimes \kappa(c) \to H^0(K^\bullet \otimes \kappa(c))$ onto?
:::
