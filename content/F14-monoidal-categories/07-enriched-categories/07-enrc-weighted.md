---
title: Weighted limits
---

On the one-way line the cotensor $r \pitchfork b$ is the point $b - r$ (@ex:enrc-cotensors). It has a universal property, so it should be a limit. But a limit of which diagram? The only point in sight is $b$, and a limit of copies of $b$ is $b$ again. A cone needs the number $r$ as a *weight*.

## The definition

An ordinary cone over $G$ with the vertex $b$ is one morphism $b \to G(i)$ for each $i$. That is a natural transformation from the constant functor $1$ to $\operatorname{Hom}(b, G(-))$. We replace the constant functor by any functor to $\mathcal{V}$.

*In this section $\mathcal{V}$ is closed and symmetric and has all small limits.* Let $\mathcal{D}$ be a small and $\mathcal{B}$ any $\mathcal{V}$-category. For a $\mathcal{V}$-functor $G \colon \mathcal{D} \to \mathcal{B}$ and an object $b$, the morphisms $G_{i, j} \cdot 1 \colon \mathcal{D}(i, j) \otimes \mathcal{B}(b, G(i)) \to \mathcal{B}(b, G(j))$ make $\mathcal{B}(b, G(-))$ a $\mathcal{V}$-functor $\mathcal{D} \to \mathcal{V}$.

::: definition def:enrc-weighted (Weighted limit)
Let $\phi \colon \mathcal{D} \to \mathcal{V}$ and $G \colon \mathcal{D} \to \mathcal{B}$ be $\mathcal{V}$-functors. A *$\phi$-cone* with the vertex $L$ is a family $\gamma_i \colon \phi(i) \to \mathcal{B}(L, G(i))$ with
$$ \gamma_j \circ (1_{\mathcal{D}(i, j)} \cdot 1_{\phi(i)}) = G_{i, j} \cdot \gamma_i \colon \mathcal{D}(i, j) \otimes \phi(i) \to \mathcal{B}(L, G(j)) . $$ {#eq:enrc-cone}
For each $b$ the morphisms $(\gamma_i \cdot 1_{\mathcal{B}(b, L)}) \circ \sigma \colon \mathcal{B}(b, L) \otimes \phi(i) \to \mathcal{B}(b, G(i))$ give
$$ \mathcal{B}(b, L) \to [\mathcal{D}, \mathcal{V}] \bigl( \phi, \mathcal{B}(b, G(-)) \bigr) . $$ {#eq:enrc-weighted}
The object $L$ with $\gamma$ is a **weighted limit** of $G$ with the *weight* $\phi$, written $\{\phi, G\}$, if @eq:enrc-weighted is an isomorphism of $\mathcal{V}$ for each $b$.
:::

This family is a transformation of shape $X = \mathcal{B}(b, L)$: in @eq:enrc-equivariant-shape, with $\phi$ in place of $\mathcal{A}(a, -)$, the two sides are $G_{i, j} \cdot \gamma_i \cdot 1_X$ after $\sigma_{X, \mathcal{D}(i, j) \otimes \phi(i)}$ and after $(1 \otimes \sigma_{X, \phi(i)}) \circ (\sigma_{X, \mathcal{D}(i, j)} \otimes 1)$, and these agree by the first hexagon. By @cor:yon-iso, applied to the points of @eq:enrc-weighted, two weighted limits are isomorphic in $\mathcal{B}_0$.

If $\mathcal{D}$ has one object $\ast$ with $\mathcal{D}(\ast, \ast) = I$, then $\phi$ is an object $X$, $G$ is an object $b$, and $\{\phi, G\} = X \pitchfork b$. So cotensors are weighted limits.

## Conical limits

An ordinary diagram gets the constant weight $I$. This is a special case if $\mathcal{V}$ has small coproducts [@kelly1982, Section 3.8]. We define the limit directly. Let $J$ be a small category, $G \colon J \to \mathcal{B}_0$ a functor and $\pi_i \colon I \to \mathcal{B}(L, G(i))$ a cone in $\mathcal{B}_0$. We call $L$ a *conical limit* of $G$ if for each $b$ the morphism with the components $\pi_i \cdot 1$,
$$ \mathcal{B}(b, L) \to \lim_{i \in J} \mathcal{B}(b, G(i)) , $$ {#eq:enrc-conical}
is an isomorphism of $\mathcal{V}$. Conical products and conical equalizers are defined in this way. The points of @eq:enrc-conical give the usual universal property, so a conical limit is a limit in $\mathcal{B}_0$. But we ask for more. For distances the points say when a distance is $0$, and the isomorphism says $d(b, L) = \sup_i d(b, G(i))$ for all $b$.

::: theorem thm:enrc-weighted (Construction of weighted limits)
Let $\mathcal{V}$ be a closed symmetric monoidal category with all small limits, and let $\phi \colon \mathcal{D} \to \mathcal{V}$ and $G \colon \mathcal{D} \to \mathcal{B}$ be $\mathcal{V}$-functors with $\mathcal{D}$ small. If $\mathcal{B}$ has cotensors, conical small products and conical equalizers, then $\{\phi, G\}$ exists. It is a conical equalizer
$$ \{\phi, G\} \to \prod_i \phi(i) \pitchfork G(i) \rightrightarrows \prod_{i, j} \bigl( \mathcal{D}(i, j) \otimes \phi(i) \bigr) \pitchfork G(j) . $$ {#eq:enrc-weighted-equalizer}
:::

::: proof
Let $P$ and $Q$ be the two products. The projection of $P$ to $\phi(i) \pitchfork G(i)$ and the morphism $\varepsilon$ of this cotensor give $p_i \colon \phi(i) \to \mathcal{B}(P, G(i))$, and $Q$ has in the same way $q_{i, j} \colon \mathcal{D}(i, j) \otimes \phi(i) \to \mathcal{B}(Q, G(j))$. By @eq:enrc-conical and @eq:enrc-cotensor, for all $b$ and $X$ the map $x \mapsto ((p_i \cdot x) \circ \sigma_{X, \phi(i)})_i$ is a bijection from the morphisms $x \colon X \to \mathcal{B}(b, P)$ to the families of morphisms $X \otimes \phi(i) \to \mathcal{B}(b, G(i))$. The same holds for $Q$ and the $q_{i, j}$. Here we use that the products are conical. A product in $\mathcal{B}_0$ gives the bijection only for $X = I$, and this is not enough below.

For $b = P$ and $X = I$, the statement for $Q$ gives two morphisms $s, t \colon P \to Q$ of $\mathcal{B}_0$ with $q_{i, j} \cdot s = p_j \circ (1 \cdot 1)$, as in @eq:enrc-cone, and $q_{i, j} \cdot t = G_{i, j} \cdot p_i$. Let $e \colon I \to \mathcal{B}(L, P)$ be their conical equalizer and $\gamma_i = p_i \cdot e$. From $s \cdot e = t \cdot e$ follows @eq:enrc-cone, so $\gamma$ is a $\phi$-cone.

Let $b$ and $X$ be any objects. By @eq:enrc-conical for the equalizer, $y \mapsto e \cdot y$ is a bijection from the morphisms $X \to \mathcal{B}(b, L)$ to the morphisms $x \colon X \to \mathcal{B}(b, P)$ with $s \cdot x = t \cdot x$. Put $\theta_i^\flat = (p_i \cdot x) \circ \sigma_{X, \phi(i)}$. By the statement for $Q$, the equation $s \cdot x = t \cdot x$ holds exactly if for all $i$ and $j$
$$ \bigl( p_j \circ (1 \cdot 1) \bigr) \cdot x = G_{i, j} \cdot p_i \cdot x \colon \mathcal{D}(i, j) \otimes \phi(i) \otimes X \to \mathcal{B}(b, G(j)) . $$
Compose both sides with the isomorphism $\sigma_{X, \mathcal{D}(i, j) \otimes \phi(i)}$. By its naturality the left side becomes $\theta_j^\flat \circ (1_X \otimes (1 \cdot 1))$. By the first hexagon the right side becomes $(G_{i, j} \cdot \theta_i^\flat) \circ (\sigma_{X, \mathcal{D}(i, j)} \otimes 1)$. So the equation is @eq:enrc-equivariant-shape for $\phi$ and $\mathcal{B}(b, G(-))$. It says that $\theta$ is a transformation of shape $X$.

Hence $y \mapsto ((\gamma_i \cdot y) \circ \sigma)_i$ is a bijection from the morphisms $X \to \mathcal{B}(b, L)$ to the transformations of shape $X$, natural in $X$. By part 1 of @prop:enrc-functor-category these are the morphisms from $X$ to the right side of @eq:enrc-weighted. The bijection is composition with the morphism of @eq:enrc-weighted. By @cor:yon-iso this morphism is an isomorphism.
:::

For $\mathcal{V} = \mathsf{Set}$ the cotensor $S \pitchfork b$ is a product of copies of $b$, so a category with products and equalizers has all weighted limits, and this contains @thm:lim-products-equalizers.

## Weights as allowances

::: example ex:enrc-weighted-metric (Weights in a Lawvere metric space)
Let $\phi \colon D \to [0, \infty]$ and $G \colon D \to X$ be non-expanding, with $\phi(j) \le \phi(i) + d(i, j)$. The right side of @eq:enrc-weighted is a supremum by @eq:enrc-sup. So a point $L$ is a weighted limit exactly if
$$ d(x, L) = \sup_i \bigl( d(x, G(i)) - \phi(i) \bigr)^+ \quad \text{for all } x \in X . $$ {#eq:enrc-weighted-metric}
Think of $\phi(i)$ as an allowance, the part of the trip to $G(i)$ that costs nothing. For $\phi = 0$ we have the conical limit: the distance to $L$ is the largest of the distances to the points $G(i)$.

On the one-way line let $\phi$ be finite and $D$ not empty. The right side is $(\sup_i (G(i) - \phi(i)) - x)^+$, so $\{\phi, G\} = \sup_i (G(i) - \phi(i))$ if this is finite. Let $D$ have three points, with the distance $\infty$ between different ones, and let $G$ have the heights $2$, $5$, $3$. The conical limit is the largest height $5$. With the weights $1$, $4$, $0$ the limit is $\max(1, 1, 3) = 3$ (@fig:enrc-weights).
:::

::: figure fig:enrc-weights {fig=f14-enrc-weights width=0.95}
A conical limit and a weighted limit on the one-way line. The thin lines are the costs of a trip from $x$ up to the three points, at the left without and at the right with the allowances $1$, $4$, $0$. The thick line is their maximum, the cost of a trip to the limit. At the right two of the thin lines agree.
:::

Could we get rid of the weights by a larger diagram? For $\mathcal{V} = \mathsf{Set}$ this works, with one copy of $G(i)$ for each element of $\phi(i)$. In general it does not.

::: proposition prop:enrc-graded-weight (A weight that is not constant)
Let $G$ be an abelian group, $a \neq 1$ an element of $G$, and let $\mathcal{V} = \mathsf{Vect}_K(G)$ (@def:mnct-graded) have the swap as symmetry. Then $K_a \pitchfork I \cong K_{a^{-1}}$ in $\mathcal{V}$. No conical limit of a functor $J \to \mathcal{V}$ with the value $I$ on all objects is isomorphic to $K_{a^{-1}}$.
:::

::: proof
The swap keeps degrees because $G$ is abelian. A morphism $U \otimes V \to W$ is a family of linear maps $U_g \otimes V_b \to W_{g b}$, so $\mathcal{V}$ is closed with $[V, W]_g = \prod_b \operatorname{Hom}(V_b, W_{g b})$. For $V = K_a$ and $W = I$ only $b = a$ and $g = a^{-1}$ give a space that is not $0$. So $K_a \pitchfork I = [K_a, I] \cong K_{a^{-1}}$.

Let $L$ be a conical limit of a functor with all values $I$. We compare the degree $1$ of the two sides of @eq:enrc-conical for $b = K_g$. On the left it is $[K_g, L]_1 = \operatorname{Hom}(K, L_g) \cong L_g$. On the right it is the limit of the spaces $[K_g, I]_1 \cong I_g$, because the functor $V \mapsto V_1 \cong \operatorname{Hom}(I, V)$ preserves limits (@thm:lim-hom-preserves). For $g \neq 1$ we have $I_g = 0$, so $L_g = 0$. But $K_{a^{-1}}$ is not $0$ in the degree $a^{-1} \neq 1$.
:::

::: check chk:enrc-weighted
1. Three points of the one-way line at the heights $2$, $5$, $3$ have the weights $0$, $2$, $4$. Find the weighted limit.
2. In a metric space let $L$ be the conical product of $x$ and $y$. Show that $x = y$.
:::
