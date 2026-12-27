---
title: Pseudofinite structures
---

The field $\mathbb{K}$ is infinite, and it satisfies each sentence that all finite fields satisfy. This section studies the structures with this property. A theorem about finite structures then has a meaning for infinite ones, if first-order sentences can express it.

## Infinite, and finite for each sentence

::: definition def:ulpr-pseudofinite (Pseudofinite structure)
A **pseudofinite structure** is an infinite $\mathcal{L}$-structure $\mathfrak{M}$ such that each $\mathcal{L}$-sentence that is true in $\mathfrak{M}$ has a finite model. A **pseudofinite field** is a field that is a pseudofinite structure in the language of rings.
:::

Take negations: an infinite $\mathfrak{M}$ is pseudofinite if and only if each sentence that is true in all finite $\mathcal{L}$-structures is true in $\mathfrak{M}$. For a pseudofinite field the finite models can be taken to be fields, because we may add the finitely many axioms of fields to the sentence.

::: proposition prop:ulpr-pseudofinite-ultraproduct (Pseudofinite means close to an ultraproduct)
An infinite $\mathcal{L}$-structure is pseudofinite if and only if it is elementarily equivalent to an ultraproduct of finite $\mathcal{L}$-structures.
:::

::: proof
Let $\mathfrak{M} \equiv \prod_{i \in I} \mathfrak{M}_i / U$ with finite $\mathfrak{M}_i$, and let $\sigma$ be true in $\mathfrak{M}$. Then $\{i : \mathfrak{M}_i \models \sigma\}$ lies in $U$, so it is not empty, and $\sigma$ has a finite model.

Conversely, let $\mathfrak{M}$ be pseudofinite. For each finite $\Delta \subseteq \operatorname{Th}(\mathfrak{M})$ the conjunction of $\Delta$ is true in $\mathfrak{M}$, so $\Delta$ has a finite model. As in the proof of @thm:ulpr-elementary-class, an ultraproduct $\mathfrak{N}$ of these models satisfies $\mathfrak{N} \equiv \mathfrak{M}$. The index set is the set of the finite subsets of $\operatorname{Th}(\mathfrak{M})$, and the language can have any size.
:::

So $\mathbb{K}$ is a pseudofinite field, and the graph $G$ of @ex:ulpr-cycles is a pseudofinite structure. An infinite vector space over a finite field $F$ is pseudofinite. Indeed, an ultraproduct of the spaces $F^n$ for $n \geq 1$ is an infinite vector space over $F$, and the theory of these spaces is complete (@prop:mstr-spectra). Models of $\operatorname{DLO}$ are not pseudofinite, because a finite nonempty linear order has a largest element.

::: example ex:ulpr-finite-orders (An ultraproduct of finite orders)
Let $L = \prod_{n \geq 1} L_n / U$ with $L_n = \{0 < 1 < \dots < n - 1\}$ and a nonprincipal $U$. By @prop:fol-at-least-n the order $L$ is infinite, so it is pseudofinite. It has a first and a last element. Each element except the last one has a next element, and each element except the first one has a previous one.

Call two elements of $L$ *close* if there are only finitely many elements between them. The elements close to the first one form a copy of $\mathbb{N}$. The elements close to the last one form a copy of $\mathbb{N}$ in the reversed order. Each other class of close elements is a copy of $\mathbb{Z}$. Now let $[a] < [b]$ be not close, and let $c(n) = \lfloor (a(n) + b(n)) / 2 \rfloor$. For each $k$ we have $b(n) - a(n) \geq 2k + 2$ for $U$-almost all $n$, so there are at least $k$ elements between $a(n)$ and $c(n)$, and between $c(n)$ and $b(n)$. Hence $[c]$ lies between $[a]$ and $[b]$ and is close to neither. So between two different classes there is always a third one. The copies of $\mathbb{Z}$ are densely ordered, without a first or a last copy.
:::

## Injective maps are onto

A map from a finite set into itself is injective if and only if it is onto. A sentence can say this for definable maps.

::: proposition prop:ulpr-pigeonhole (Definable maps of a pseudofinite structure)
Let $\mathfrak{M}$ be a pseudofinite structure, let $D \subseteq M^k$ be definable with parameters, and let $f \colon D \to D$ be a map whose graph is definable with parameters. Then $f$ is injective if and only if it is onto.
:::

::: proof
Let $D = \varphi(\mathfrak{M}, a)$, and let $\psi(x, y, a)$ define the graph of $f$, with one tuple $a$ for all parameters. Let $\alpha(z)$ be the formula that says: $\psi(x, y, z)$ is the graph of a map from the set $\varphi(x, z)$ into itself, and this map is injective. Let $\beta(z)$ say that this map is onto. The sentence $\forall z \, (\alpha(z) \to \beta(z))$ is true in each finite structure, so it is true in $\mathfrak{M}$. Hence $f$ is onto if it is injective. For the other direction, exchange "injective" and "onto".
:::

::: example ex:ulpr-not-pseudofinite (The integers and the real numbers)
In $(\mathbb{Z}, +)$ the map $x \mapsto x + x$ is definable. It is injective, and its image is the set of the even integers. So $(\mathbb{Z}, +)$ is not pseudofinite. In particular no ultraproduct of the groups $\mathbb{Z}/n$ satisfies the same sentences as $\mathbb{Z}$.

In a field of characteristic different from 2, the map $x \mapsto x^2$ on the nonzero elements is not injective, since $1$ and $-1$ have the same square. So in a pseudofinite field of such a characteristic it is not onto. Hence $\mathbb{C}$ is not pseudofinite. The real field is not pseudofinite either: the map $x \mapsto x / 2$ on the interval $(0, 1)$ is injective and not onto.
:::

## Pseudofinite fields

Finite fields are perfect, and have exactly one extension of each degree up to isomorphism. Both facts can be written as sentences.

::: proposition prop:ulpr-field-extensions (Extensions of a pseudofinite field)
Let $K$ be a pseudofinite field. Then $K$ is perfect. For each $n \geq 1$, $K$ has an extension of degree $n$, and two extensions of degree $n$ are isomorphic over $K$.
:::

::: proof
*Perfect.* Fields of characteristic 0 are perfect. For a prime $p$, consider the sentence "if the sum of $p$ terms $1$ is $0$, then each element is a $p$-th power". It is true in each finite field (@thm:sepn-perfect-fields), so it is true in $K$. If $K$ has characteristic $p$, then $K$ is perfect by the same theorem.

*The sentences.* A tuple $u = (u_0, \dots, u_{n - 1})$ stands for the monic polynomial $f_u = x^n + u_{n - 1} x^{n - 1} + \dots + u_0$. For $1 \leq k < n$ a formula says that $f_u = f_v f_w$ for a $k$-tuple $v$ and an $(n - k)$-tuple $w$, by comparison of the coefficients. So there is a formula $\iota_n(u)$ that says that $f_u$ is irreducible. Write an element of $K[x] / (f_u)$ as $t_0 + t_1 x + \dots + t_{n - 1} x^{n - 1}$ with a tuple $t$. Division by the monic polynomial $f_u$ uses only addition and multiplication of coefficients. So a formula $\rho_n(u, w, t)$ says that this element is a root of $f_w$ in $K[x] / (f_u)$. Let $\alpha_n$ be the sentence $\exists u \, \iota_n(u)$, and let $\beta_n$ be
$$ \forall u \, \forall w \, \bigl( \iota_n(u) \wedge \iota_n(w) \to \exists t \, \rho_n(u, w, t) \bigr) . $$

*Finite fields.* Let $F$ have $q$ elements. There is a field with $q^n$ elements that contains $F$ (@thm:ffld-existence, @thm:ffld-subfields, @thm:ffld-uniqueness). It has degree $n$ over $F$, and a generator of its multiplicative group has a minimal polynomial of degree $n$ over $F$. So $\alpha_n$ is true in $F$. For $\beta_n$ let $f_u$ and $f_w$ be irreducible of degree $n$. The fields $E = F[x] / (f_u)$ and $F[x] / (f_w)$ have $q^n$ elements. The second one contains a root of $f_w$, and this root satisfies $x^{q^n} = x$ (@prop:ffld-roots-xq). So $f_w$ divides $x^{q^n} - x$ in $F[x]$. In $E[x]$ the polynomial $x^{q^n} - x$ is a product of linear factors, so $f_w$ has a root in $E$. This is $\beta_n$.

*Conclusion.* The sentences $\alpha_n$ and $\beta_n$ are true in $K$. By $\alpha_n$ there is an irreducible $f_u$ of degree $n$, and $K[x] / (f_u)$ is an extension of degree $n$. Let $E$ and $E'$ be extensions of degree $n$. Since $K$ is perfect, both are separable, so $E \cong K[x] / (f_u)$ and $E' \cong K[x] / (f_w)$ over $K$ for irreducible polynomials $f_u$ and $f_w$ of degree $n$ (@thm:sepn-primitive-element). By $\beta_n$ the polynomial $f_w$ has a root in $E$. This gives a homomorphism $E' \to E$ over $K$. It is injective, and both fields have degree $n$ over $K$, so it is an isomorphism.
:::

So $\mathbb{K}$ has exactly one extension of each degree, as Section 3.1 promised.

Do these two properties describe the pseudofinite fields? They do not suffice, and James Ax found the missing one. Finite fields have a third property: a polynomial in several variables has a zero if the field is large and the polynomial does not factor, not even over larger fields. The bounds of Serge Lang and André Weil make this precise [@langweil1954]. In an infinite field with the same sentences no bound is left.

::: theorem thm:ulpr-ax-pseudofinite (Ax) {lean="none: the theorem is stated without proof, and Mathlib does not have it"}
A field $K$ is pseudofinite if and only if it has these three properties.

1. $K$ is perfect.
2. For each $n \geq 1$, $K$ has exactly one extension of degree $n$, up to isomorphism over $K$.
3. If polynomials $f_1, \dots, f_m \in K[x_1, \dots, x_r]$ generate a prime ideal of $\overline{K}[x_1, \dots, x_r]$, then they have a common zero in $K^r$.
:::

We state this without proof. The theorem is due to Ax [@ax1968], and [@chatzidakis2009, Sections 3 and 4] has a proof. For $m = 1$ and $r = 2$ the third property says that a polynomial in $K[x, y]$ has a zero in $K^2$ if it is irreducible in $\overline{K}[x, y]$. A finite field $F$ with $q$ elements does not have it: the polynomial $(x^q - x) y - 1$ is irreducible over $\overline{F}$, and it has no zero in $F^2$. This does not contradict the bounds, because the degree of the polynomial is larger than $q$.

::: check chk:ulpr-pseudofinite
1. Is $(\mathbb{N}, <)$ pseudofinite? Is an infinite set without structure pseudofinite?
2. Is $(\mathbb{Q}, +)$ pseudofinite? Look at the groups $\mathbb{Z}/p$ for the primes $p$.
3. Is $\mathbb{Q}$ a pseudofinite field?
:::
