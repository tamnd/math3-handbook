---
title: The points of a fibre product
---

## Points over a pair of points

A point $z$ of $X \times_S Y$ gives the pair $(p(z), q(z))$. Both points have the same image in $S$. Is $z$ determined by the pair? For points with values in a fixed ring the answer is yes, by the definition. For points of the space it is no. The next proposition says how many points lie over a pair.

::: proposition prop:fpr-points (The points over a pair) {lean="none: the proof is long and is left to a later pass"}
Let $f : X \to S$ and $g : Y \to S$ be morphisms, and let $x \in X$ and $y \in Y$ with $f(x) = g(y) = s$. The morphisms $i_x : \operatorname{Spec}\kappa(x) \to X$ and $i_y : \operatorname{Spec}\kappa(y) \to Y$ of @prop:schm-points give a morphism
$$ \operatorname{Spec}\big( \kappa(x) \otimes_{\kappa(s)} \kappa(y) \big) \to X \times_S Y . $$ {#eq:fpr-points}

1. It is a homeomorphism onto the set of the points $z$ with $p(z) = x$ and $q(z) = y$, with the topology of a subset. A point on the left side and its image have the same residue field.
2. The ring $\kappa(x) \otimes_{\kappa(s)} \kappa(y)$ is not zero. So at least one point lies over each pair $(x, y)$ with $f(x) = g(y)$.
:::

::: proof
1. By part 2 of @thm:fpr-existence all points over $(x, y)$ lie in one affine open set $\operatorname{Spec}(A \otimes_R B)$, where $\operatorname{Spec} R$, $\operatorname{Spec} A$ and $\operatorname{Spec} B$ are neighbourhoods of $s$, $x$ and $y$. So we can assume $S = \operatorname{Spec} R$, $X = \operatorname{Spec} A$ and $Y = \operatorname{Spec} B$.

   *The points over $x$.* We use @prop:aff-fibre for $p : \operatorname{Spec}(A \otimes_R B) \to \operatorname{Spec} A$. The spectrum of $(A \otimes_R B) \otimes_A \kappa(x) = \kappa(x) \otimes_R B$ is homeomorphic to the set $p^{-1}(x)$, and the residue fields are the same (@sec:aff-fibres).

   *The points over $x$ and $y$.* We use the same proposition for $\operatorname{Spec}(\kappa(x) \otimes_R B) \to \operatorname{Spec} B$ and the point $y$. The spectrum of $\kappa(x) \otimes_R \kappa(y)$ is homeomorphic to the set of the points over $x$ and $y$, again with the same residue fields, as in @sec:aff-fibres.

   *The base field.* A homomorphism from $\kappa(s)$ to a ring is determined by its composite with $R \to \kappa(s)$, since the elements of $\kappa(s)$ are fractions of images of elements of $R$. So two homomorphisms from $\kappa(x)$ and $\kappa(y)$ to a ring agree on $R$ exactly when they agree on $\kappa(s)$. By part 3 of @thm:tnsm-algebra the rings $\kappa(x) \otimes_R \kappa(y)$ and $\kappa(x) \otimes_{\kappa(s)} \kappa(y)$ have the same universal property. So they are equal.
2. Both factors are nonzero vector spaces over $\kappa(s)$. By @thm:tnsm-free the tensors of the elements of two bases are a basis of the tensor product.
:::

So the points of $X \times_S Y$ over $(x, y)$ are the prime ideals of a tensor product of two fields. This ring can have one prime ideal, several or infinitely many. It can have nilpotent elements, although both factors are fields. But it is never zero.

::: example ex:fpr-fields (Products of spectra of fields)
1. *Two points.* By @prop:tnsm-cc, $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C} = \mathbb{C} \times \mathbb{C}$. So $\operatorname{Spec}\mathbb{C} \times_{\mathbb{R}} \operatorname{Spec}\mathbb{C}$ has two points, over one pair. The set $\operatorname{Hom}_{\mathbb{R}}(\operatorname{Spec}\mathbb{C}, \operatorname{Spec}\mathbb{C})$ has two elements, the identity and the conjugation $c$. The two points are the images of the morphisms $(\mathrm{id}, \mathrm{id})$ and $(\mathrm{id}, c)$.
2. *A nilpotent function.* Let $k = \mathbb{F}_p(t)$ and $K = k(u)$ with $u^p = t$, so $K = \mathbb{F}_p(t^{1/p})$. By @ex:tnsm-inseparable, $K \otimes_k K = K[\varepsilon]/(\varepsilon^p)$ with $\varepsilon = u \otimes 1 - 1 \otimes u$. So $\operatorname{Spec} K \times_k \operatorname{Spec} K$ has one point, and it is not reduced.
3. *Infinitely many points.* Let $n \ge 1$ and $K_n = \mathbb{Q}(\sqrt[n]{2}) = \mathbb{Q}[x]/(x^n - 2)$. The polynomial $x^n - 2$ is irreducible over $\mathbb{Q}$ and has $n$ roots in $\mathbb{C}$. So $K_n \otimes_{\mathbb{Q}} \mathbb{C} = \mathbb{C}^n$ by @thm:tnsm-fields. Hence $\mathbb{C} \otimes_{\mathbb{Q}} \mathbb{C} = \mathbb{C} \otimes_{K_n} (K_n \otimes_{\mathbb{Q}} \mathbb{C})$ is a product of $n$ rings $\mathbb{C} \otimes_{K_n} \mathbb{C}$, and none of them is $0$. This holds for each $n$, so $\operatorname{Spec}\mathbb{C} \times_{\mathbb{Q}} \operatorname{Spec}\mathbb{C}$ has infinitely many points.
4. *No point.* For different prime numbers $p$ and $q$ we have $\mathbb{F}_p \otimes_{\mathbb{Z}} \mathbb{F}_q = 0$, since $p$ and $q$ are $0$ in it. So $\operatorname{Spec}\mathbb{F}_p \times_{\mathbb{Z}} \operatorname{Spec}\mathbb{F}_q = \varnothing$. The two points have different images in $\operatorname{Spec}\mathbb{Z}$, so there is no pair. In the same way $X \times_{\mathbb{Z}} Y = \varnothing$ for any scheme $X$ over $\mathbb{F}_p$ and any scheme $Y$ over $\mathbb{F}_q$.
:::

## The product of two lines

::: example ex:fpr-plane (More points than pairs)
Let $k$ be an algebraically closed field. The plane is $\mathbb{A}^2_k = \mathbb{A}^1_k \times_k \mathbb{A}^1_k$, and the projections are the coordinates $x$ and $y$. Let $\eta$ be the generic point of the line. We sort the points of the plane by their pairs.

1. *Over a pair $(a, b)$ of closed points.* Here $k \otimes_k k = k$, so there is one point, $(x - a, y - b)$.
2. *Over $(a, \eta)$.* Here $k \otimes_k k(y) = k(y)$. The one point is the generic point of the vertical line $x = a$. Over $(\eta, b)$ we find the generic point of a horizontal line.
3. *Over $(\eta, \eta)$.* The ring $k(x) \otimes_k k(y)$ is the localization of $k[x, y]$ at the products $g(x)h(y)$ of nonzero polynomials. Its prime ideals are the primes of $k[x, y]$ that contain no such product. They are $(0)$ and the ideals $(F)$ of all irreducible curves $F = 0$ that are neither vertical nor horizontal lines.

So the generic points of the diagonal $x = y$, of the parabola $y = x^2$ and of the whole plane all lie over the pair $(\eta, \eta)$ (@fig:fpr-product-points). The topology is not the product topology either. The diagonal is closed in the plane. In the product of the two spaces each open set around a pair $(a, b)$ with $a \neq b$ contains pairs $(c, c)$, since each two nonempty open sets of the line meet. So the diagonal is not closed there.
:::

::: figure fig:fpr-product-points {fig=g13-fpr-product-points width=0.72}
The points of the plane over the pairs of points of two lines, for an algebraically closed field $k$. The generic points of the lines are drawn as open dots at the ends. Over $(\eta, \eta)$ lie the generic point of the plane and the generic points of all curves that are not vertical or horizontal lines, such as the diagonal. The box shows three of the points over $(\eta, \eta)$.
:::

A morphism from the spectrum of a field explains the third case. For a field $K$ over $k$ a $k$-morphism from $\operatorname{Spec} K$ to the plane is a pair $(a, b) \in K^2$. If $a$ and $b$ are both transcendental over $k$, then both go to $\eta$. The point of the plane still remembers whether $a$ and $b$ satisfy an equation $F(a, b) = 0$.

## The fibre over a point

::: definition def:fpr-fibre (Fibre of a morphism)
Let $f : X \to S$ be a morphism and $s \in S$. The **fibre of a morphism** $f$ over $s$ is the $\kappa(s)$-scheme
$$ X_s = X \times_S \operatorname{Spec}\kappa(s) . $$ {#eq:fpr-fibre}
:::

::: lean def:fpr-fibre
:::

By @prop:fpr-points, applied to the only point of $\operatorname{Spec}\kappa(s)$, the points of $X_s$ are the points $x \in X$ with $f(x) = s$, one for each $x$, with the same residue fields. The projection $X_s \to X$ is a homeomorphism onto $f^{-1}(s)$. To check this for the topology, take affine open sets $\operatorname{Spec} R \ni s$ and $\operatorname{Spec} B \subseteq f^{-1}(\operatorname{Spec} R)$. The open piece of $X_s$ over $\operatorname{Spec} B$ is $\operatorname{Spec}(B \otimes_R \kappa(s))$, and @prop:aff-fibre applies to it. So the new fibre is the fibre of @sec:aff-fibres on affine pieces. In particular $X_s = \varnothing$ exactly when $s$ is not in the image of $f$.

A morphism $f : X \to S$ is a family of schemes $X_s$, one over each point $s$. Even for a map between two lines the members can be different.

::: example ex:fpr-square-map (The fibres of the square map)
Let $f : \mathbb{A}^1_{\mathbb{R}} \to \mathbb{A}^1_{\mathbb{R}}$ be the morphism $x \mapsto x^2$, that is, $\mathbb{R}[t] \to \mathbb{R}[x]$ with $t \mapsto x^2$. The fibre over the point $t = a$ is $\operatorname{Spec}\mathbb{R}[x]/(x^2 - a)$ (@fig:fpr-square-map).

1. For $a = 1$ the ring is $\mathbb{R} \times \mathbb{R}$, two points with the residue field $\mathbb{R}$.
2. For $a = 0$ it is $\mathbb{R}[x]/(x^2)$. The fibre is one point with multiplicity $2$.
3. For $a = -1$ it is $\mathbb{C}$. The fibre is one point with a residue field of degree $2$.
4. Over the generic point the ring is $\mathbb{R}(t)[x]/(x^2 - t) = \mathbb{R}(x)$, a field of degree $2$ over $\mathbb{R}(t)$.

Real analysis sees two points, one point and no point. The rings of the fibres have dimension $2$ over the residue field in all cases, as @prop:aff-fibre-degree says.
:::

::: figure fig:fpr-square-map {fig=g13-fpr-square-map width=0.95}
The fibres of $x \mapsto x^2$ over $a = -1$, $0$ and $1$. The graph of the map is turned so that a fibre is the set of the points above $a$. Over $-1$ lies one point with the residue field $\mathbb{C}$, over $0$ a double point, and over $1$ two points.
:::

::: example ex:fpr-hyperbolas (A family of hyperbolas)
Let $k$ be a field, and let $f : \mathbb{A}^2_k \to \mathbb{A}^1_k$ be the morphism $(x, y) \mapsto xy$. The fibre over $t = c$ is the curve $xy = c$ (@fig:fpr-hyperbolas).

1. For $c \in k^\times$ the ring is $k[x, y]/(xy - c) = k[x, x^{-1}]$, since $y = cx^{-1}$. So all these fibres are isomorphic to the line without a point.
2. For $c = 0$ the ring is $k[x, y]/(xy)$, and the fibre is the union of the two axes. It is connected and reducible.
3. Over the generic point the ring is $k(t)[x, x^{-1}]$. Here $k[x, y] \otimes_{k[t]} k(t)$ is the localization of $k[x, y]$ at the nonzero polynomials in $xy$.

The generic fibre looks like the fibres in part 1. The special fibre over $0$ is different: a hyperbola becomes two lines that cross.
:::

::: figure fig:fpr-hyperbolas {fig=g13-fpr-hyperbolas width=0.95}
The real points of the fibres of $(x, y) \mapsto xy$ over $t = -1$, $-1/4$, $0$, $1/4$ and $1$. For $t \to 0$ the hyperbolas approach the two axes.
:::

::: check chk:fpr-points
1. How many points has $\operatorname{Spec}\mathbb{Q}(\sqrt[3]{2}) \times_{\mathbb{Q}} \operatorname{Spec}\mathbb{Q}(\sqrt[3]{2})$? Which degrees have the residue fields over $\mathbb{Q}$?
2. Let $k$ be algebraically closed. Which points of $\mathbb{A}^2_k$ lie over the same pair as the generic point of $xy = 1$?
3. Find the fibres of $\mathbb{A}^1_k \to \mathbb{A}^1_k$, $x \mapsto x^3 - x^2$, over $0$, where $k$ is a field.
4. Which points of $\mathbb{A}^1_{\mathbb{R}} \times_{\mathbb{R}} \mathbb{A}^1_{\mathbb{R}}$ lie over the pair of the points $(x^2 + 1)$ and $(y^2 + 1)$?
:::
