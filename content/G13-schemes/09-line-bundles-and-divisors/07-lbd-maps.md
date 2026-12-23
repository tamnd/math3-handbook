---
title: Maps to projective space
---

## Coordinates with values in a line bundle

Let $A$ be a ring and $X$ a scheme over $A$. A vector of functions $(a_0, \dots, a_n)$ without a common zero gives a morphism to $\mathbb{P}^n_A$ (@lem:schm-vector-map). The homogeneous coordinates of a morphism need not be functions. They are sections of a line bundle, and quotients of two of them are functions.

Let $\mathcal{L}$ be invertible on $X$ with sections $s_0, \dots, s_n$ that generate it. As in Chapter 8, $X_{s_i}$ is the open set of the points where $s_i$ generates the stalk. So the sets $X_{s_i}$ cover $X$. Two families $(\mathcal{L}, s_0, \dots, s_n)$ and $(\mathcal{L}', s_0', \dots, s_n')$ are *isomorphic* if there is an isomorphism $\mathcal{L} \to \mathcal{L}'$ with $s_i \mapsto s_i'$ for all $i$. On $X_{s_i}$ we write $s_j/s_i$ for the function $a$ with $s_j = as_i$.

::: theorem thm:lbd-maps (Morphisms to projective space) {lean="none: the statement uses projective space over a ring as a scheme, which Mathlib does not have"}
Let $X$ be a scheme over a ring $A$ and $n \geq 0$. The rule
$$ \varphi \mapsto (\varphi^\ast\mathcal{O}(1), \varphi^\ast x_0, \dots, \varphi^\ast x_n) $$ {#eq:lbd-maps}
is a bijection from the $A$-morphisms $\varphi : X \to \mathbb{P}^n_A$ to the isomorphism classes of families $(\mathcal{L}, s_0, \dots, s_n)$ of an invertible sheaf on $X$ and $n + 1$ sections that generate it. For $s_i = \varphi^\ast x_i$ we have $\varphi^{-1}(U_i) = X_{s_i}$, and there $\varphi$ is given by $x_j/x_i \mapsto s_j/s_i$.
:::

::: proof
*From a morphism to a family.* The section $x_i$ of $\mathcal{O}(1)$ is a basis on $U_i$. So the $x_i$ generate $\mathcal{O}(1)$, and their pullbacks generate $\varphi^\ast\mathcal{O}(1)$. On $\varphi^{-1}(U_i)$ the section $s_i$ is a basis. Let $x \in X$ be a point with $\varphi(x) \in U_j$ and $\varphi(x) \notin U_i$. The function $x_i/x_j$ is not a unit at $\varphi(x)$, so $s_i/s_j$ is not a unit at $x$. Hence $x \notin X_{s_i}$, and $\varphi^{-1}(U_i) = X_{s_i}$. From $x_j = (x_j/x_i)x_i$ we get $\varphi^\sharp(x_j/x_i) = s_j/s_i$.

*The family determines the morphism.* By the last formula it determines the open sets $X_{s_i}$ and the morphisms $X_{s_i} \to U_i = \operatorname{Spec} A[x_0/x_i, \dots, x_n/x_i]$. An isomorphic family has the same sets and the same quotients.

*Each family occurs.* Let $(\mathcal{L}, s_0, \dots, s_n)$ be given. By @thm:aff-adjunction there is a morphism $\varphi_i : X_{s_i} \to U_i$ over $A$ with $x_j/x_i \mapsto s_j/s_i$. On $X_{s_i} \cap X_{s_j}$ the function $s_j/s_i$ is a unit, so $\varphi_i$ and $\varphi_j$ map this set into $U_i \cap U_j$. They agree there, because $s_l/s_i = (s_l/s_j)(s_j/s_i)$ for all $l$. By @prop:lrs-glue-morphisms they glue to $\varphi : X \to \mathbb{P}^n_A$. The bases $\varphi^\ast x_i$ and $s_i$ on $X_{s_i}$ give isomorphisms $\varphi^\ast\mathcal{O}(1) \to \mathcal{L}$ over $X_{s_i}$ with $\varphi^\ast x_i \mapsto s_i$. They send $\varphi^\ast x_j = (s_j/s_i)\varphi^\ast x_i$ to $s_j$. So they agree on the overlaps, and they are one isomorphism of families.
:::

We write $\varphi = (s_0 : \dots : s_n)$. For $\mathcal{L} = \mathcal{O}_X$ this is the morphism $[a]$ of Chapter 3.

::: example ex:lbd-not-vector (The repair of Chapter 3)
Over a local ring each morphism to $\mathbb{P}^n$ is given by a vector (@thm:schm-local-points), since each line bundle is free there. Over $B = \mathbb{Z}[\sqrt{-5}]$ this fails. The sections $2$ and $w = 1 + \sqrt{-5}$ of $\widetilde{P}$ generate it and give a morphism $\operatorname{Spec} B \to \mathbb{P}^1_{\mathbb{Z}}$. On $D(2)$ and $D(3)$ it is the one of @exr:schm-class-group. If it were $[a]$ for a vector $a$, then $\widetilde{P} \cong \mathcal{O}$ by the theorem, which is false. So the points of $\mathbb{P}^n$ with values in $B$ are the unimodular vectors modulo units, and also the families with $\mathcal{L} = \widetilde{P}$.
:::

::: example ex:lbd-twisted-cubic (The twisted cubic)
The sections $x_0^3, x_0^2x_1, x_0x_1^2, x_1^3$ of $\mathcal{O}(3)$ on $\mathbb{P}^1_A$ generate it, since $x_0^3$ is a basis on $U_0$ and $x_1^3$ on $U_1$. They give a morphism $\varphi : \mathbb{P}^1_A \to \mathbb{P}^3_A$ with $\varphi^\ast\mathcal{O}(1) = \mathcal{O}(3)$. On $U_0$ with $t = x_1/x_0$ it is $t \mapsto (t, t^2, t^3)$, and the homomorphism $A[y_1, y_2, y_3] \to A[t]$ is onto. The same holds on $U_1$. Over the set $y_1 \neq 0$ of $\mathbb{P}^3_A$ the preimage is $U_0 \cap U_1$. The homomorphism to $A[t, t^{-1}]$ is onto, because $y_0/y_1 \mapsto t^{-1}$ and $y_2/y_1 \mapsto t$. For $y_2 \neq 0$ use $y_1/y_2$ and $y_3/y_2$ in the same way. So $\varphi$ is a closed immersion, the twisted cubic over the base $A$.

The same method with degree $2$ gives a conic (@fig:lbd-sections).

If we omit $x_0x_1^2$, the other three sections still generate $\mathcal{O}(3)$. The morphism to $\mathbb{P}^2_A$ is $t \mapsto (t, t^3)$ near $x_1 = 0$, and $s \mapsto (s^3, s^2)$ near $x_0 = 0$ with $s = x_0/x_1$. Its image has a cusp. If we omit $x_0^3$ instead, the three sections vanish at $x_1 = 0$, and we get no morphism from this family.
:::

::: figure fig:lbd-sections {fig=g13-lbd-sections width=0.95}
Three sections $s_0, s_1, s_2$ of $\mathcal{O}(2)$ on the line and the morphism $(s_0 : s_1 : s_2)$ to the plane. On the left are the zeros of the sections, two for each. On the right is the image, a conic. It meets the line $y_i = 0$ in the two images of the zeros of $s_i$. No point of the line is a zero of all three sections, as no point of the plane is on all three lines.
:::

## Automorphisms

::: corollary cor:lbd-automorphisms (Automorphisms of projective space) {lean="none: the statement uses projective space over a ring as a scheme, which Mathlib does not have"}
Let $k$ be a field and $n \geq 1$. Each automorphism of $\mathbb{P}^n_k$ over $k$ is $(x_0 : \dots : x_n) \mapsto (\sum_j g_{0j}x_j : \dots : \sum_j g_{nj}x_j)$ for an invertible matrix $g$ over $k$, and $g$ is unique up to a factor in $k^\times$. So the group of the automorphisms is $\operatorname{GL}_{n + 1}(k)/k^\times = \mathrm{PGL}_{n + 1}(k)$.
:::

::: proof
Let $\varphi$ be an automorphism. Then $\varphi^\ast$ is an automorphism of $\operatorname{Pic}(\mathbb{P}^n_k) = \mathbb{Z}$. So $\varphi^\ast\mathcal{O}(1)$ is $\mathcal{O}(1)$ or $\mathcal{O}(-1)$. The pullback by an isomorphism keeps the dimension of the space of global sections. It is $n + 1 > 0$ for $\mathcal{O}(1)$ and $0$ for $\mathcal{O}(-1)$ (@thm:qcoh-sections). Hence $\varphi^\ast\mathcal{O}(1) \cong \mathcal{O}(1)$. Fix an isomorphism. The images of the $\varphi^\ast x_i$ are linear forms $\sum_j g_{ij}x_j$, and they are a basis of the space of linear forms. So $g$ is invertible. Another isomorphism differs by an automorphism of $\mathcal{O}(1)$. This is a global unit, an element of $k^\times$. By the theorem $\varphi$ is given by $g$, and it determines $g$ up to a factor.

Conversely, for an invertible $g$ the forms $\sum_j g_{ij}x_j$ generate $\mathcal{O}(1)$, since the $x_j$ are linear combinations of them. The morphism of $g^{-1}$ is the inverse of the morphism of $g$. The composite of the morphisms of $g$ and $h$ is that of the matrix product.
:::

## Linear systems

::: definition def:lbd-linear-system (Linear system) {lean="none: the definition uses invertible sheaves, which this library has not stated yet"}
Let $X$ be a scheme over a field $k$. A **linear system on a scheme** $X$ is a pair $(\mathcal{L}, V)$ of an invertible sheaf and a $k$-subspace $V \subseteq \Gamma(X, \mathcal{L})$ of finite dimension. A point $x$ is a *base point* if no $s \in V$ generates $\mathcal{L}_x$.
:::

If $V \ne 0$ has no base points, a basis $s_0, \dots, s_n$ of $V$ gives a morphism $X \to \mathbb{P}^n_k$. Another basis changes it by an automorphism of $\mathbb{P}^n_k$. If there are base points, we get a morphism on the complement of the closed set of the base points.

Let $X$ be an integral, proper, geometrically connected and geometrically reduced scheme over $k$. Then $\Gamma(X, \mathcal{O}_X) = k$ (@prop:vlc-constants). Let $D$ be a Cartier divisor on $X$. For $g \in \Gamma(X, \mathcal{O}_X(D))$, $g \neq 0$, the divisor $D + \operatorname{div} g$ is effective, and it is the zero scheme of $g$ as a section. Two sections give the same divisor if and only if they differ by a constant. So the effective divisors that are linearly equivalent to $D$ correspond to the lines in the vector space $\Gamma(X, \mathcal{O}_X(D))$. For $dH$ on $\mathbb{P}^n_k$ these are the hypersurfaces of degree $d$, where factors of the form count with multiplicity.

::: example ex:lbd-projection (Projection from a point)
On $\mathbb{P}^2_k$ take $\mathcal{L} = \mathcal{O}(1)$ and the space $V$ with the basis $x_1, x_2$. The only base point is $(1 : 0 : 0)$. Outside it we get the morphism $(x_1 : x_2)$ to $\mathbb{P}^1_k$, the projection from the base point. Its fibres are the lines through this point, without the point itself. It does not extend to the plane: the lines through $(1 : 0 : 0)$ have different images. In @sec:lbd-blow-up we replace the point by a line, and then it extends.
:::

::: check chk:lbd-maps
1. Which morphism $\mathbb{P}^1_k \to \mathbb{P}^2_k$ do the sections $x_0^2, x_0x_1, x_1^2$ of $\mathcal{O}(2)$ give? Find the pullback of the line $y_0 = y_2$ as a divisor.
2. Find a family $(\mathcal{L}, s_0, \dots, s_n)$ for the identity of $\mathbb{P}^n_A$, and one for a constant morphism with the value $(1 : 0 : \dots : 0)$.
3. Two sections $f, g$ of $\mathcal{O}$ on $\operatorname{Spec}\mathbb{Z}$ give a morphism to $\mathbb{P}^1_{\mathbb{Z}}$. What is the condition on the integers $f$ and $g$? When do $(f, g)$ and $(f', g')$ give the same morphism?
4. Find the base points of the linear system of the conics through $(1 : 0 : 0)$, $(0 : 1 : 0)$ and $(0 : 0 : 1)$, and a basis of it.
:::
