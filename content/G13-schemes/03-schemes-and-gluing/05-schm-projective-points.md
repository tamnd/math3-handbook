---
title: Maps into projective space
---

## Unimodular vectors

A point of $\mathbb{P}^n$ over a field is a nonzero vector up to a factor. Over a ring, "nonzero" is too weak. The vector $(2, 0)$ over $\mathbb{Z}$ is nonzero, but over $\mathbb{F}_2$ it becomes $0$ and names no point there. The right condition asks for a nonzero vector at every prime.

A vector $a = (a_0, \dots, a_n) \in B^{n+1}$ over a ring $B$ is *unimodular* if the ideal $(a_0, \dots, a_n)$ is $B$. Equivalently, for each prime $\mathfrak{p}$ of $B$ some $a_i$ is not in $\mathfrak{p}$. So $a$ is unimodular exactly when $\operatorname{Spec} B = D(a_0) \cup \dots \cup D(a_n)$.

::: lemma lem:schm-vector-map (The morphism of a unimodular vector) {lean="none: the statement uses projective space over a ring as a scheme, which Mathlib does not have"}
Let $B$ be a ring.

1. For a unimodular vector $a \in B^{n+1}$ there is exactly one morphism $[a] : \operatorname{Spec} B \to \mathbb{P}^n_{\mathbb{Z}}$ that maps $D(a_i)$ to $U_i$ by the homomorphism $x_j/x_i \mapsto a_j/a_i$, for all $i$. The preimage of $U_i$ is $D(a_i)$.
2. $[a] = [b]$ exactly when $b = va$ for a unit $v \in B^\times$.
3. A morphism $h : \operatorname{Spec} B \to \mathbb{P}^n_{\mathbb{Z}}$ whose image lies in some $U_i$ is of the form $[a]$ with $a_i = 1$.
:::

::: proof
1. The formula gives a morphism $h_i : D(a_i) \to U_i$, since the ring of $U_i$ is a polynomial ring in the $x_j/x_i$ with $j \ne i$. On $D(a_i) \cap D(a_j) = D(a_ia_j)$ the function $x_j/x_i$ goes to the unit $a_j/a_i$. So $h_i$ maps this set to $U_{ij}$, and there $h_i$ and $h_j$ are given by the same homomorphism $x_l/x_m \mapsto a_l/a_m$. By @prop:lrs-glue-morphisms the $h_i$ glue to one morphism. A point of $D(a_j)$ goes to $U_{ji} = D(x_i/x_j)$ exactly when $a_i/a_j$ is not $0$ at it. So the preimage of $U_i$ is $D(a_i)$.
2. If $b = va$, then $D(b_i) = D(a_i)$ and $b_j/b_i = a_j/a_i$, so $[b] = [a]$. Conversely, let $[a] = [b]$. The preimages of $U_i$ are equal, so $D(a_i) = D(b_i)$, and $v_i = b_i/a_i$ is a unit on this set. On $D(a_i) \cap D(a_j)$ we have $a_j/a_i = b_j/b_i$, so $v_i = v_j$. The $D(a_i)$ cover $\operatorname{Spec} B$, so the $v_i$ glue to a unit $v \in B^\times$. For each $j$ the equation $b_j = va_j$ holds on each $D(a_i)$, since $b_j = (a_j/a_i)b_i = a_jv_i$ there. So it holds in $B$.
3. The morphism to $U_i$ is a homomorphism of rings. Let $a_j$ be the image of $x_j/x_i$, with $a_i = 1$.
:::

## Points with values in a local ring

::: theorem thm:schm-local-points (Points of projective space over a local ring) {lean="none: the statement uses projective space over a ring as a scheme, which Mathlib does not have"}
Let $R$ be a local ring. The map $a \mapsto [a]$ induces a bijection
$$ \{ \text{unimodular vectors in } R^{n+1} \} / R^\times \ \longrightarrow \ \mathbb{P}^n_{\mathbb{Z}}(R) , $$ {#eq:schm-local-points}
and a vector is unimodular exactly when at least one of its entries is a unit. If $B = R_1 \times \dots \times R_m$ is a finite product of local rings, then the map of unimodular vectors in $B^{n+1}$ up to units to $\mathbb{P}^n_{\mathbb{Z}}(B)$ is a bijection too, and
$$ \mathbb{P}^n_{\mathbb{Z}}(B) = \mathbb{P}^n_{\mathbb{Z}}(R_1) \times \dots \times \mathbb{P}^n_{\mathbb{Z}}(R_m) . $$ {#eq:schm-product-points}
:::

::: proof
The map is well defined and injective by part 2 of @lem:schm-vector-map. For surjectivity let $h : \operatorname{Spec} R \to \mathbb{P}^n_{\mathbb{Z}}$ be a morphism. The closed point of $\operatorname{Spec} R$ goes into some $U_i$. By @eq:schm-local-in-affine all of $\operatorname{Spec} R$ goes into $U_i$, and $h = [a]$ by part 3 of the lemma. If no $a_i$ is a unit, then all $a_i$ lie in the maximal ideal, and $a$ is not unimodular. If $a_i$ is a unit, then $a$ is unimodular.

For the product, $\operatorname{Spec} B$ is the disjoint union of the open sets $\operatorname{Spec} R_i$ (@exr:aff-product, part 1). So a morphism on $\operatorname{Spec} B$ is a family of morphisms on the $\operatorname{Spec} R_i$, and this is @eq:schm-product-points. A vector over $B$ is a family of vectors over the $R_i$. It is unimodular exactly when all of them are, and it is a unit multiple of another vector exactly when this holds for each $i$.
:::

Over a general ring $B$ the map is still injective, but it can fail to be surjective. A morphism $h : \operatorname{Spec} B \to \mathbb{P}^n_{\mathbb{Z}}$ gives a cover by the open sets $V_i = h^{-1}(U_i)$ and a vector $a^{(i)}$ on each. On $V_i \cap V_j$ two of these vectors differ by a unit $v_{ij}$. To get one vector on all of $\operatorname{Spec} B$ we need units $v_i$ on $V_i$ with $v_{ij} = v_j/v_i$, and there may be none. In @exr:schm-class-group you find such a morphism for $B = \mathbb{Z}[\sqrt{-5}]$. The reason is an ideal that is not principal. Chapter 9 describes all morphisms to $\mathbb{P}^n$ by line bundles.

::: example ex:schm-integer-points (Integer points and rational points)
A morphism $h : \operatorname{Spec}\mathbb{Z} \to \mathbb{P}^n_{\mathbb{Z}}$ gives a point of $\mathbb{P}^n_{\mathbb{Z}}(\mathbb{Q})$ by composition with $\operatorname{Spec}\mathbb{Q} \to \operatorname{Spec}\mathbb{Z}$. We show that
$$ \mathbb{P}^n_{\mathbb{Z}}(\mathbb{Z}) \to \mathbb{P}^n_{\mathbb{Z}}(\mathbb{Q}) $$
is a bijection. A point on the right is a nonzero rational vector up to a factor. We multiply it by a common denominator and divide by the greatest common divisor. This gives a vector $a$ of integers with greatest common divisor $1$, unique up to sign. It is unimodular over $\mathbb{Z}$, so $[a]$ is a preimage.

Let $h$ and $h'$ be two morphisms with the same rational point, and let $p$ be a prime number. Over the local ring $\mathbb{Z}_{(p)}$ they are $[b]$ and $[b']$ with $b' = vb$ and $v \in \mathbb{Q}^\times$. Both vectors have an entry that is a unit of $\mathbb{Z}_{(p)}$, so $v$ and $v^{-1}$ lie in $\mathbb{Z}_{(p)}$. So $h$ and $h'$ agree on $\operatorname{Spec}\mathbb{Z}_{(p)}$. In particular they send $(p)$ to the same point, in a piece $U_i$. On a small basic open set $D(f)$ around $(p)$ both are homomorphisms from the ring of $U_i$ to $\mathbb{Z}_f \subseteq \mathbb{Q}$. They agree in $\mathbb{Q}$, so they are equal. By @prop:lrs-glue-morphisms $h = h'$.
:::

So each rational point of $\mathbb{P}^n$ is a path over all of $\operatorname{Spec}\mathbb{Z}$, as in @fig:schm-opening. This fails for the affine line: $3/5$ is in $\mathbb{A}^1_{\mathbb{Z}}(\mathbb{Q})$ and not in $\mathbb{A}^1_{\mathbb{Z}}(\mathbb{Z})$. Chapter 6 calls this property of $\mathbb{P}^n$ *proper*.

## Counts over finite rings

::: proposition prop:schm-counts (Points over a finite ring) {lean="none: the statement uses projective space over a ring as a scheme, which Mathlib does not have"}
For a prime number $p$ and $e \ge 1$,
$$ |\mathbb{P}^n_{\mathbb{Z}}(\mathbb{Z}/p^e)| = p^{(e-1)n} (1 + p + \dots + p^n) . $$ {#eq:schm-count}
For $m \ge 1$ the number $|\mathbb{P}^n_{\mathbb{Z}}(\mathbb{Z}/m)|$ is the product of these numbers over the prime powers in $m$.
:::

::: proof
The ring $\mathbb{Z}/p^e$ is local with the maximal ideal $(p)$, which has $p^{e-1}$ elements. A vector is not unimodular exactly when all its entries are in $(p)$. So there are $p^{e(n+1)} - p^{(e-1)(n+1)} = p^{(e-1)(n+1)}(p^{n+1} - 1)$ unimodular vectors. A unit $v$ with $va = a$ is $1$, since some entry of $a$ is a unit. So each class has as many elements as there are units, namely $p^{e-1}(p - 1)$. The quotient is @eq:schm-count. The last statement follows from the Chinese remainder theorem (@thm:rcrt-crt) and @eq:schm-product-points. For $m = 1$ the product is empty, and the empty scheme has one morphism to $\mathbb{P}^n_{\mathbb{Z}}$.
:::

::: example ex:schm-counts (Six, twelve, twenty-four and ninety-one points)
1. $\mathbb{P}^1$ has $2 \cdot 3 = 6$ points over $\mathbb{Z}/4$. They are $(1 : 0)$, $(1 : 1)$, $(1 : 2)$, $(1 : 3)$, $(0 : 1)$ and $(2 : 1)$. Two of them reduce to each of the three points over $\mathbb{F}_2$.
2. Over $\mathbb{Z}/6$ it has $3 \cdot 4 = 12$ points (@fig:schm-unimodular). The vector $(2 : 3)$ is one of them, and neither entry is a unit. So over a ring that is not local a point need not lie in one piece $U_i$.
3. Over $\mathbb{Z}/12$ it has $6 \cdot 4 = 24$ points.
4. $\mathbb{P}^2$ has $7 \cdot 13 = 91$ points over $\mathbb{Z}/6$.
:::

::: figure fig:schm-unimodular {fig=g13-schm-unimodular width=0.95}
The 12 points of $\mathbb{P}^1$ over $\mathbb{Z}/6$ as a grid of the 3 points over $\mathbb{F}_2$ and the 4 points over $\mathbb{F}_3$. Each cell shows a unimodular vector. The marked cells are the points for which no entry of a vector is a unit.
:::

::: check chk:schm-projective-points
1. List the points of $\mathbb{P}^1$ over $\mathbb{Z}/6$ that reduce to $(0 : 1)$ over $\mathbb{F}_2$.
2. Which of the vectors $(6, 10, 15)$, $(2, 4)$ and $(0, -1)$ over $\mathbb{Z}$ are unimodular?
3. Let $K$ be a field and $a \in K^2$ a nonzero vector. Which point of the scheme $\mathbb{P}^1_{\mathbb{Z}}$ is the image of $[a]$ for $K = \mathbb{Q}$ and $a = (5, 3)$? Is it a closed point?
4. How many points has $\mathbb{P}^2$ over $\mathbb{Z}/4$, and how many of them reduce to a given point over $\mathbb{F}_2$?
:::
