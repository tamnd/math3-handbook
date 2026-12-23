---
title: New categories from old
---

Groups have subgroups, products and quotients, and each construction makes new groups from old ones. Categories have constructions too. This section gives four of them: the opposite category, the product of two categories, the slice category over an object, and subcategories. The first one also gives a rule that halves the work of the rest of the book.

## The opposite category

::: definition def:cat-opposite (Opposite category)
Let $\mathcal{C}$ be a category. The **opposite category** $\mathcal{C}^{\mathrm{op}}$ has the same objects as $\mathcal{C}$ and the hom-sets $\mathcal{C}^{\mathrm{op}}(X, Y) = \mathcal{C}(Y, X)$. Write $f^{\mathrm{op}} \colon Y \to X$ for the morphism of $\mathcal{C}^{\mathrm{op}}$ given by $f \colon X \to Y$. The composite is $f^{\mathrm{op}} \circ g^{\mathrm{op}} = (g \circ f)^{\mathrm{op}}$, and the identity of $X$ is $1_X^{\mathrm{op}}$.
:::

::: lean def:cat-opposite
:::

The axioms of $\mathcal{C}^{\mathrm{op}}$ are the axioms of $\mathcal{C}$ read backwards. For example, associativity in $\mathcal{C}^{\mathrm{op}}$ is
$$ f^{\mathrm{op}} \circ (g^{\mathrm{op}} \circ h^{\mathrm{op}}) = (h \circ g \circ f)^{\mathrm{op}} = (f^{\mathrm{op}} \circ g^{\mathrm{op}}) \circ h^{\mathrm{op}} . $$
Taking the opposite twice gives $\mathcal{C}$ back: $(\mathcal{C}^{\mathrm{op}})^{\mathrm{op}} = \mathcal{C}$.

::: example ex:cat-opposite (Opposite categories)
1. The opposite of the category of a preorder $\le$ is the category of the reverse order $\ge$. @fig:cat-opposite draws $\mathsf{3}$ and $\mathsf{3}^{\mathrm{op}}$.
2. The opposite of $\mathsf{B}M$ is $\mathsf{B}$ of the opposite monoid $M^{\mathrm{op}}$, which has the product $a * b = ba$. For a group $G$, the map $g \mapsto g^{-1}$ matches $G^{\mathrm{op}}$ with $G$, since $(gh)^{-1} = h^{-1} g^{-1}$.
3. The opposite of $\mathrm{Mat}_K$ sends a matrix $A \colon m \to n$ to $A^{\mathrm{op}} \colon n \to m$. The transpose $A \mapsto A^{T}$ also goes from $n$ to $m$, and $(BA)^T = A^T B^T$. So $\mathrm{Mat}_K^{\mathrm{op}}$ has the same shape as $\mathrm{Mat}_K$.
4. A morphism $X \to Y$ of $\mathsf{Set}^{\mathrm{op}}$ is a function $Y \to X$. This category does not have the same shape as $\mathsf{Set}$. Chapter 3 shows that $\mathsf{FinSet}^{\mathrm{op}}$ has the shape of the category of finite Boolean algebras, by sending $X$ to its power set.
:::

::: figure fig:cat-opposite {fig=f6-cat-opposite width=0.85}
The category $\mathsf{3}$ and its opposite. Left: $a \colon 0 \to 1$, $b \colon 1 \to 2$ and $b \circ a$. Right: the same objects with every arrow reversed; the composite of $b^{\mathrm{op}}$ and then $a^{\mathrm{op}}$ is $a^{\mathrm{op}} \circ b^{\mathrm{op}} = (b \circ a)^{\mathrm{op}}$. The program checks that reversing every arrow of $\mathsf{3}$ gives the category of the order $2 < 1 < 0$.
:::

## Duality

A statement about categories is a statement built from objects, morphisms, sources, targets, composites and identities. Its *dual statement* is the statement that we get when we reverse every arrow: we swap sources with targets and replace each composite $g \circ f$ by $f \circ g$. For example:

| Statement | Dual statement |
| --- | --- |
| $f$ is a monomorphism | $f$ is an epimorphism |
| $f$ is a split monomorphism | $f$ is a split epimorphism |
| $f$ is an isomorphism | $f$ is an isomorphism |
| $r$ is a retraction of $m$ | $s$ is a section of $e$ |
| the triangle $h = g \circ f$ commutes | the triangle $h = f \circ g$ commutes |

A statement $S$ is true of a morphism $f^{\mathrm{op}}$ in $\mathcal{C}^{\mathrm{op}}$ exactly when its dual is true of $f$ in $\mathcal{C}$. For example, $f^{\mathrm{op}}$ is a monomorphism of $\mathcal{C}^{\mathrm{op}}$ exactly when $f$ is an epimorphism of $\mathcal{C}$, since $f^{\mathrm{op}} \circ g^{\mathrm{op}} = f^{\mathrm{op}} \circ h^{\mathrm{op}}$ says $g \circ f = h \circ f$.

::: theorem thm:cat-duality (The duality principle) {lean="none: the principle speaks about all statements in the language of categories, and Lean has no object for such statements, only the opposite category itself"}
If a statement about categories holds in every category, then its dual statement holds in every category.
:::

::: proof
Let $S$ hold in every category, and let $\mathcal{C}$ be a category. Then $S$ holds in $\mathcal{C}^{\mathrm{op}}$. A statement in $\mathcal{C}^{\mathrm{op}}$ is the dual statement in $\mathcal{C}$. So the dual of $S$ holds in $\mathcal{C}$.
:::

This rule is the **duality principle**. Each proof that uses only the axioms of a category therefore proves two theorems. @thm:cat-split-iso used it in its last line. The facts of @sec:cat-mono-epi that a split monomorphism is a monomorphism, and that $m$ is a monomorphism when $m' \circ m$ is one, have duals about epimorphisms with no new proof. In Chapter 5 the dual of a limit is a colimit, and in Chapter 6 the dual of a left adjoint is a right adjoint.

The principle applies only to statements true in all categories. The statement "every epimorphism of $\mathsf{Set}$ splits" is about one category, and its dual "every monomorphism of $\mathsf{Set}$ splits" is false, by the map $\varnothing \to \{0\}$.

## The product of two categories

::: definition def:cat-product-category (Product category)
Let $\mathcal{C}$ and $\mathcal{D}$ be categories. The **product category** $\mathcal{C} \times \mathcal{D}$ has the pairs $(X, Y)$ with $X$ in $\mathcal{C}$ and $Y$ in $\mathcal{D}$ as objects, and the pairs $(f, g)$ with $f \colon X \to X'$ in $\mathcal{C}$ and $g \colon Y \to Y'$ in $\mathcal{D}$ as morphisms $(X, Y) \to (X', Y')$. Composition and identities are taken in each coordinate: $(f', g') \circ (f, g) = (f' \circ f, g' \circ g)$ and $1_{(X, Y)} = (1_X, 1_Y)$.
:::

::: lean def:cat-product-category
:::

::: example ex:cat-product-category (Product categories)
1. For preorders $P$ and $Q$, the product $P \times Q$ is the category of the preorder with $(p, q) \le (p', q')$ when $p \le p'$ and $q \le q'$.
2. $\mathsf{2} \times \mathsf{2}$ has four objects, $(0, 0)$, $(0, 1)$, $(1, 0)$ and $(1, 1)$, and $9$ morphisms. It is a commutative square: the two paths from $(0, 0)$ to $(1, 1)$ give one morphism. So a commutative square in a category $\mathcal{C}$ is a picture of $\mathsf{2} \times \mathsf{2}$ in $\mathcal{C}$.
3. For groups $G$ and $H$, $\mathsf{B}G \times \mathsf{B}H$ is $\mathsf{B}(G \times H)$.
4. A morphism of $\mathsf{Grp} \times \mathsf{Set}$ is a pair of a homomorphism and a function. Chapter 2 uses such products for maps of two variables, such as $(G, S) \mapsto$ the set of maps $S \to G$.
:::

## Slice categories

A family of sets indexed by $X$ is a set $A$ with a map $p \colon A \to X$: the member with index $x$ is the fibre $p^{-1}(x)$. A map of families must respect the indices. The slice category puts this into arrows.

::: definition def:cat-slice (Slice category)
Let $X$ be an object of a category $\mathcal{C}$. The **slice category** $\mathcal{C}/X$ has the morphisms $p \colon A \to X$ of $\mathcal{C}$ as objects. A morphism from $p \colon A \to X$ to $q \colon B \to X$ is a morphism $f \colon A \to B$ of $\mathcal{C}$ with $q \circ f = p$. Composition and identities are those of $\mathcal{C}$.
:::

::: lean def:cat-slice
:::

The condition $q \circ f = p$ says that a triangle commutes (@fig:cat-slice, panel (a)). If $f$ and $f'$ are morphisms of $\mathcal{C}/X$ from $p$ to $q$ and from $q$ to $r$, then $r \circ (f' \circ f) = (r \circ f') \circ f = q \circ f = p$, so the composite is again a morphism of $\mathcal{C}/X$.

::: example ex:cat-slice (Slice categories)
1. $\mathsf{Set}/X$ is the category of families of sets indexed by $X$. A morphism $f$ from $p$ to $q$ sends the fibre $p^{-1}(x)$ into the fibre $q^{-1}(x)$, for each $x$.
2. $\mathsf{Top}/X$ is the category of spaces over $X$. @fig:cat-slice shows $\mathbb{R}$ over the circle $S^1$ by $t \mapsto e^{2\pi i t}$, and $S^1$ over itself by $z \mapsto z^2$. The map $t \mapsto e^{\pi i t}$ is a morphism between them, since $(e^{\pi i t})^2 = e^{2 \pi i t}$. Covering spaces live in this category.
3. For a poset $P$ and an element $x$, the slice $P/x$ is the category of the elements $y \le x$, with the order of $P$. There is at most one arrow $y \to x$, so an object of $P/x$ is an element below $x$.
4. For a field $K$, the slice $\mathsf{CRing}/K$ has as objects the rings with a homomorphism to $K$. A homomorphism $\mathbb{Z}[t] \to K$ is a choice of an element of $K$, by (A4, @prop:pring-universal).
:::

::: figure fig:cat-slice {fig=f6-cat-slice width=1}
The slice category. (a) A morphism $f$ from $p \colon A \to X$ to $q \colon B \to X$ is an arrow with $q \circ f = p$. (b) The line as a space over the circle, by $t \mapsto e^{2 \pi i t}$, drawn as a helix over the circle. (c) The circle over itself by $z \mapsto z^2$. The map $f(t) = e^{\pi i t}$ is a morphism from (b) to (c). The program checks $(e^{\pi i t})^2 = e^{2 \pi i t}$ at many points.
:::

The slice category has the object $1_X \colon X \to X$, and each object $p \colon A \to X$ has exactly one morphism to it, namely $p$ itself. Chapter 5 calls such an object terminal.

## Subcategories

::: definition def:cat-subcategory (Subcategory and full subcategory)
A **subcategory** $\mathcal{D}$ of a category $\mathcal{C}$ is a class of objects of $\mathcal{C}$ and, for each two of them, a subset $\mathcal{D}(X, Y) \subseteq \mathcal{C}(X, Y)$. These must satisfy one condition: $\mathcal{D}$ contains the identities of its objects and the composites of its composable morphisms. It is a **full subcategory** when $\mathcal{D}(X, Y) = \mathcal{C}(X, Y)$ for all objects $X$ and $Y$ of $\mathcal{D}$.
:::

::: lean def:cat-subcategory
:::

A subcategory is a category with the composition of $\mathcal{C}$. A full subcategory is fixed by its objects only.

::: example ex:cat-subcategories (Subcategories)
1. $\mathsf{Ab}$ is a full subcategory of $\mathsf{Grp}$, since a homomorphism of abelian groups is a homomorphism of groups. $\mathsf{CRing}$ is a full subcategory of $\mathsf{Ring}$, and $\mathsf{Grp}$ is a full subcategory of $\mathsf{Mon}$.
2. $\mathsf{Haus}$ is a full subcategory of $\mathsf{Top}$, and $\mathsf{FinSet}$, the finite sets and all functions between them, is a full subcategory of $\mathsf{Set}$.
3. The sets and the injective functions form a subcategory of $\mathsf{Set}$ that is not full.
4. The core of a category, its objects and its isomorphisms, is a subcategory that is not full, unless the category is a groupoid.
5. $\mathsf{Grp}$ is not a subcategory of $\mathsf{Set}$. A group is a set with a product, not a set. Chapter 2 relates them by a functor that forgets the product.
:::

::: pitfall pit:cat-mono-in-subcategory (The answer depends on the category)
A morphism of a subcategory $\mathcal{D}$ can be an epimorphism of $\mathcal{D}$ and not of $\mathcal{C}$, since $\mathcal{D}$ has fewer pairs $g$, $h$ to test. The inclusion $\mathbb{Q} \to \mathbb{R}$ is an epimorphism of $\mathsf{Haus}$ and not of $\mathsf{Top}$. In the same way an isomorphism of $\mathcal{C}$ between objects of $\mathcal{D}$ need not lie in $\mathcal{D}$, unless $\mathcal{D}$ is full. Always name the category when you call a morphism mono, epi or iso.
:::

::: check chk:cat-constructions
1. What is the dual of the statement "$g \circ f$ is a monomorphism, so $f$ is a monomorphism"?
2. How many morphisms does $\mathsf{2} \times \mathsf{3}$ have?
3. In the category of the divisors of $12$, list the objects of the slice over $6$.
:::
