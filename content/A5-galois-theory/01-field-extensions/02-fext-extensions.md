---
title: Extensions and degree
---

In each field of @sec:fext-examples a smaller field sits inside a larger one, and the larger one is a vector space over the smaller one. This section names the pair and the fields between its two ends.

## Field extensions

::: definition def:fext-extension (Field extension)
A **subfield** of a field $L$ is a subset $K$ that contains $0$ and $1$ and is closed under sums, negatives, products and inverses of nonzero elements. A **field extension** $L/K$ is a field $L$ together with a subfield $K$. We read $L/K$ as "$L$ over $K$", and we call $L$ an extension of $K$.
:::

::: lean def:fext-extension
:::

The slash is not a quotient. A subfield is a field with the operations of $L$, and every subfield of $L$ contains the prime field of $L$, a copy of $\mathbb{Q}$ or of $\mathbb{F}_p$ (A2, @sec:fld-fields). So every field is an extension of its prime field.

::: example ex:fext-extension-examples (Extensions)
1. $\mathbb{C}/\mathbb{R}$, $\mathbb{R}/\mathbb{Q}$ and $\mathbb{C}/\mathbb{Q}$.
2. $\mathbb{Q}(\sqrt 2)/\mathbb{Q}$, $\mathbb{Q}(\sqrt 2, \sqrt 3)/\mathbb{Q}(\sqrt 2)$ and $\mathbb{Q}(\sqrt[3]{2})/\mathbb{Q}$ of @sec:fext-examples.
3. $\mathbb{F}_4/\mathbb{F}_2$, where $\mathbb{F}_2$ is the subfield $\{0, 1\}$ of $\mathbb{F}_4$.
4. The field $K(x)$ of rational functions $f/g$ with $f, g \in K[x]$ and $g \neq 0$, the field of fractions of $K[x]$ (A4, @def:idom-field-of-fractions), is an extension of $K$, which sits inside it as the constant functions.
5. Not an extension: $\mathbb{Z} \subset \mathbb{Q}$, since $\mathbb{Z}$ is not a field.
:::

Often the smaller field is not a subset of the larger one but is sent into it. In $\mathbb{F}_2[x]/(x^2 + x + 1)$ the elements of $\mathbb{F}_2$ are the classes of the constants, not the constants themselves. The next proposition shows that nothing is lost when we identify $K$ with its image.

::: proposition prop:fext-hom-injective (Homomorphisms of fields are one to one)
Let $K$ and $L$ be fields. Every ring homomorphism $\sigma \colon K \to L$ is one to one, and its image $\sigma(K)$ is a subfield of $L$ isomorphic to $K$.
:::

::: proof
The kernel of $\sigma$ is an ideal of $K$. A field has only the ideals $(0)$ and $K$ (A4, @sec:rng-ideals). The kernel is not $K$, since $\sigma(1) = 1 \neq 0$. So it is $(0)$, and $\sigma$ is one to one. The image is closed under sums, products and negatives. It is closed under inverses because $\sigma(a)\sigma(a^{-1}) = \sigma(1) = 1$.
:::

::: lean prop:fext-hom-injective
:::

So a homomorphism $K \to L$ makes $L$ an extension of a copy of $K$, and we treat it as an extension of $K$. The construction of A4, @thm:rquo-adjoin-root, is the main example: for an irreducible $f \in K[x]$, the field $K[x]/(f)$ is an extension of $K$ in which $f$ has a root.

## The degree

An extension $L/K$ makes $L$ a vector space over $K$: add elements of $L$, and multiply them by elements of $K$. A2 defined the [[extension-degree|degree of the extension]] as the dimension $[L : K] = \dim_K L$ (A2, @def:fld-extension-degree).

::: definition def:fext-finite (Finite extension)
An extension $L/K$ is a **finite extension** when $[L : K]$ is finite. Otherwise we write $[L : K] = \infty$, and the extension is infinite.
:::

::: lean def:fext-finite
:::

The word "finite" refers to the dimension, not to the number of elements: $\mathbb{Q}(\sqrt 2)/\mathbb{Q}$ is a finite extension of infinite fields.

::: example ex:fext-degrees (Degrees)
1. $[\mathbb{C} : \mathbb{R}] = 2$, with the basis $1$, $i$.
2. $[\mathbb{Q}(\sqrt 2) : \mathbb{Q}] = 2$, $[\mathbb{Q}(\sqrt 2, \sqrt 3) : \mathbb{Q}] = 4$ and $[\mathbb{Q}(\sqrt[3]{2}) : \mathbb{Q}] = 3$, with the bases of @sec:fext-examples.
3. $[\mathbb{F}_4 : \mathbb{F}_2] = 2$, with the basis $1$, $\alpha$.
4. $[\mathbb{R} : \mathbb{Q}] = \infty$. A2 proved more: every basis of $\mathbb{R}$ over $\mathbb{Q}$ is uncountable (A2, @prop:fld-r-over-q).
5. $[K(x) : K] = \infty$, since the powers $1, x, x^2, \dots$ are linearly independent over $K$.
:::

::: proposition prop:fext-degree-one (Degree one)
$[L : K] = 1$ exactly when $L = K$.
:::

::: proof
If $L = K$, then $\{1\}$ is a basis. If $[L : K] = 1$, then $\{1\}$ is a basis, since $1 \neq 0$ and the dimension is 1. So every element of $L$ is $c \cdot 1 = c$ with $c \in K$.
:::

::: lean prop:fext-degree-one
:::

A2 used the degree to count elements: a finite field $F$ of characteristic $p$ has $p^n$ elements, where $n = [F : \mathbb{F}_p]$ (A2, @prop:fld-finite-field-size). Chapter 5 shows that a field with $p^n$ elements exists for each prime $p$ and each $n \geq 1$.

## Intermediate fields

::: definition def:fext-intermediate (Intermediate field)
Let $L/K$ be an extension. An **intermediate field** of $L/K$ is a subfield $E$ of $L$ with $K \subseteq E \subseteq L$. The intermediate fields, ordered by inclusion, form the **lattice of intermediate fields** of $L/K$.
:::

::: lean def:fext-intermediate
:::

The two ends $K$ and $L$ are intermediate fields. The intersection of any set of intermediate fields is again one, since each condition of @def:fext-intermediate holds in each of them. So two intermediate fields $E$ and $F$ have a largest intermediate field below both, $E \cap F$. They also have a smallest one above both, the intersection of all subfields that contain $E$ and $F$. @sec:fext-tower calls it the compositum $EF$. These two operations make the set of intermediate fields a lattice, in the sense of the [[subgroup-lattice|lattice of subgroups]] of A3 (A3, @sec:cos-lattice).

::: example ex:fext-sqrt23-lattice (Five intermediate fields)
The extension $\mathbb{Q}(\sqrt 2, \sqrt 3)/\mathbb{Q}$ has at least five intermediate fields: $\mathbb{Q}$, $\mathbb{Q}(\sqrt 2)$, $\mathbb{Q}(\sqrt 3)$, $\mathbb{Q}(\sqrt 6)$ and $\mathbb{Q}(\sqrt 2, \sqrt 3)$ (@fig:fext-sqrt2-sqrt3-lattice). The three in the middle differ. For example $\sqrt 3 \notin \mathbb{Q}(\sqrt 2)$ by A2, @ex:fld-tower-sqrt2-sqrt3, and $\sqrt 6 \notin \mathbb{Q}(\sqrt 2)$, since otherwise $\sqrt 3 = \sqrt 6/\sqrt 2$ would be in it. @exr:fext-sqrt6-sqrt3 does the third pair. Each of the three has degree 2 over $\mathbb{Q}$, and @sec:fext-tower shows that every intermediate field other than the two ends has degree 2. Chapter 6 proves that there are no others.
:::

::: figure fig:fext-sqrt2-sqrt3-lattice {fig=a5-fext-sqrt2-sqrt3-lattice width=0.6}
The five intermediate fields of $\mathbb{Q}(\sqrt 2, \sqrt 3)/\mathbb{Q}$ as a diamond, with the larger field on top. Each edge is an inclusion of degree 2, written on the edge. The three fields of the middle row meet in $\mathbb{Q}$, and any two of them generate the whole field.
:::

Not every lattice of intermediate fields is this small. The extension $\mathbb{R}/\mathbb{Q}$ has uncountably many intermediate fields, for example the fields $\mathbb{Q}(t)$ for the transcendental numbers $t$ of @sec:fext-algebraic. Chapter 4 proves that a finite extension in characteristic 0 has only finitely many intermediate fields. Galois theory computes the lattice for many finite extensions, as the mirror image of a lattice of subgroups.

::: pitfall pit:fext-quotient-slash (The slash is not a quotient)
The notation $L/K$ looks like the quotient $G/H$ of A3 or $R/I$ of A4, but it is only a name for the pair. A field has no ideals except $(0)$ and itself, so "$L$ divided by $K$" has no meaning. The degree $[L : K]$ is a dimension, and it is not the number of elements of a quotient.
:::

::: check chk:fext-extensions
1. Is $\mathbb{Q}(i)$ a subfield of $\mathbb{R}$? Of $\mathbb{C}$?
2. What is $[\mathbb{C} : \mathbb{C}]$? What is $[\mathbb{Q}(\sqrt 2) : \mathbb{Q}(\sqrt 2)]$?
3. Name a field extension of degree 2 in which both fields are finite.
4. Why is $\mathbb{Q}(\sqrt 2) \cap \mathbb{Q}(\sqrt 3) = \mathbb{Q}$?
:::
