---
title: The theorem and its form for expansions
---

The theorem of Łoś speaks about formulas. This section moves it to sets and functions. For this we add symbols to the language, and we check that the ultraproduct does not change.

## The theorem, in the letters of this volume

Let $I$ be a nonempty set, $U$ an ultrafilter on $I$, and $(\mathfrak{M}_i)_{i \in I}$ a family of $\mathcal{L}$-structures. The language can have any size. The structures $\mathfrak{M}_i$ are the *factors*, and $i$ is an *index*. The universe of the ultraproduct $\prod_{i \in I} \mathfrak{M}_i / U$ is the set of the classes $[a]$ of functions $a \in \prod_{i \in I} M_i$ (@def:lsk-ultraproduct). For a tuple $a = (a_1, \dots, a_n)$ of such functions, let $a(i) = (a_1(i), \dots, a_n(i))$ and $[a] = ([a_1], \dots, [a_n])$. With
$$ \lVert \varphi(a) \rVert = \{i \in I : \mathfrak{M}_i \models \varphi(a(i))\} $$
the theorem of Łoś says
$$ \prod_{i \in I} \mathfrak{M}_i / U \models \varphi([a]) \iff \lVert \varphi(a) \rVert \in U . $$

If $U$ is the principal ultrafilter of $i_0$, then $[a] = [b]$ means $a(i_0) = b(i_0)$, and $[a] \mapsto a(i_0)$ is an isomorphism from the ultraproduct to $\mathfrak{M}_{i_0}$. So a principal ultrafilter gives back one factor, and nothing new. @exr:ulpr-principal asks for the details.

::: definition def:ulpr-ultrapower (Ultrapower)
Let $\mathfrak{M}$ be an $\mathcal{L}$-structure and $U$ an ultrafilter on $I$. The **ultrapower** $\mathfrak{M}^I / U$ is the ultraproduct of the family with $\mathfrak{M}_i = \mathfrak{M}$ for each $i \in I$. The *diagonal map* $d \colon M \to M^I / U$ sends $m$ to the class of the constant function with the value $m$.
:::

::: lean def:ulpr-ultrapower
:::

The diagonal map is an elementary embedding (@prop:lsk-diagonal), so $\mathfrak{M} \equiv \mathfrak{M}^I / U$. We often write $m$ for $d(m)$, and then $\mathfrak{M} \preccurlyeq \mathfrak{M}^I / U$. For example, an ultrapower of $(\mathbb{Q}, <)$ is again a dense linear order without endpoints, and an ultrapower of a vector space $V \neq 0$ over $K$ is a vector space over $K$ that contains $V$. If $M$ is finite, then the diagonal map is onto (@exr:lsk-finite-ultrapower).

## Forgetting symbols

Let $\mathcal{L} \subseteq \mathcal{L}'$ be languages. Recall that the reduct $\mathfrak{M}' \restriction \mathcal{L}$ of an $\mathcal{L}'$-structure has the same universe and forgets the symbols outside $\mathcal{L}$ (@def:mstr-expansion). @fig:ulpr-reduct shows two ways from a family of $\mathcal{L}'$-structures to one $\mathcal{L}$-structure.

::: proposition prop:ulpr-reduct (Reducts and ultraproducts)
Let $(\mathfrak{M}'_i)_{i \in I}$ be a family of $\mathcal{L}'$-structures, and let $\mathfrak{M}_i = \mathfrak{M}'_i \restriction \mathcal{L}$. Then
$$ \Bigl( \prod_{i \in I} \mathfrak{M}'_i / U \Bigr) \restriction \mathcal{L} = \prod_{i \in I} \mathfrak{M}_i / U . $$
:::

::: lean prop:ulpr-reduct
:::

::: figure fig:ulpr-reduct {fig=f8-ulpr-reduct width=0.85}
Both ways around the square give the same structure. The arrows to the right take the ultraproduct, and the arrows down forget the symbols of $\mathcal{L}'$ that are not in $\mathcal{L}$. The picture leaves out the elements. They are the same in both results.
:::

::: proof
The structures $\mathfrak{M}'_i$ and $\mathfrak{M}_i$ have the same universe $M_i$. The relation $a(i) = b(i)$ for $U$-almost all $i$ mentions no symbol of a language, so both sides have the same universe. By @def:lsk-ultraproduct, the meaning of a symbol of $\mathcal{L}$ in an ultraproduct depends only on the meanings of this one symbol in the factors, and these are the same in $\mathfrak{M}'_i$ and in $\mathfrak{M}_i$.
:::

So we can give new names to sets, functions or elements of the factors, take the ultraproduct, and then use the names there. The structure from which we started does not change.

## Sets and functions

Let $D_i \subseteq M_i^k$ for each $i \in I$. We write
$$ \prod_{i \in I} D_i / U = \{ [b] : b(i) \in D_i \text{ for } U\text{-almost all } i \} . $$
This is a set of $k$-tuples of the ultraproduct. It is the meaning of a new relation symbol $R$ in the ultraproduct if $R$ means $D_i$ in $\mathfrak{M}_i$, by part 3 of @def:lsk-ultraproduct. A set of this form is called *internal*.

::: proposition prop:ulpr-definable-sets (Definable sets have ultraproducts)
Let $\mathfrak{M} = \prod_{i \in I} \mathfrak{M}_i / U$, let $\varphi(x, y)$ be an $\mathcal{L}$-formula, and let $a$ be a tuple of functions in $\prod_{i \in I} M_i$ of the length of $y$.

1. If $D_i = \varphi(\mathfrak{M}_i, a(i))$ for $U$-almost all $i$, then $\prod_{i \in I} D_i / U = \varphi(\mathfrak{M}, [a])$.
2. For each $i$ let $f_i \colon D_i \to E_i$ be a function, with $D_i \subseteq M_i^k$ and $E_i \subseteq M_i^l$. Then $[b] \mapsto [i \mapsto f_i(b(i))]$, with any values at the indices $i$ with $b(i) \notin D_i$, is a function $f$ from $\prod_{i \in I} D_i / U$ to $\prod_{i \in I} E_i / U$. It is injective if $f_i$ is injective for $U$-almost all $i$, and onto if $f_i$ is onto for $U$-almost all $i$.
:::

::: proof
1. The statement $b(i) \in D_i$ is the same as $\mathfrak{M}_i \models \varphi(b(i), a(i))$, for $U$-almost all $i$. By the theorem of Łoś, the second one holds for $U$-almost all $i$ if and only if $\mathfrak{M} \models \varphi([b], [a])$.
2. Expand $\mathfrak{M}_i$ by relation symbols for $D_i$, for $E_i$ and for the graph of $f_i$. A sentence $\sigma$ says that the third relation is the graph of a function from the first set to the second one, and further sentences say that this function is injective, or onto. In the ultraproduct the third symbol means the set of the pairs $([b], [c])$ with $f_i(b(i)) = c(i)$ for $U$-almost all $i$. The theorem of Łoś for the larger language gives the claim, and @prop:ulpr-reduct says that $\mathfrak{M}$ has not changed.
:::

::: lean prop:ulpr-definable-sets
:::

For example, let $f_i$ be an automorphism of $\mathfrak{M}_i$ for each $i$. Then $f$ is an automorphism of the ultraproduct, because sentences with a symbol for $f$ say that $f$ respects each symbol of $\mathcal{L}$.

The formula in part 1 is the same for all $i$. A family of sets without a common formula also has an ultraproduct, and the next example shows that this set can be new.

::: example ex:ulpr-internal (An internal set that no formula defines)
Let $I = \mathbb{N}$, let $U$ be nonprincipal, and let $\mathfrak{M}$ be the ultrapower of $(\mathbb{Q}, <)$ over $U$. Let $D_i = \{0, 1, \dots, i\} \subseteq \mathbb{Q}$ and $D = \prod_i D_i / U$. For each $n$ the set $D_i$ has at least $n$ elements for $U$-almost all $i$, so $D$ is infinite. Each element of $D$ except the largest one has a next element in $D$, because this is true for each $D_i$.

Suppose that a formula with parameters defines $D$ in $\mathfrak{M}$. By quantifier elimination for $\operatorname{DLO}$ (@thm:dfn-dlo-qe), $D$ is a finite union of points and open intervals whose endpoints are parameters or $\pm \infty$. Since $D$ is infinite, one of the intervals is not empty. Take $u < v$ in the interval. The next element of $D$ after $u$ is at most $v$, so it lies in the interval. But the order is dense, so there is a further point of the interval between $u$ and this element. The point lies in $D$, a contradiction.
:::

::: check chk:ulpr-los
1. Let $\mathfrak{M} = (\mathbb{N}, <)$ and let $D = \prod_i D_i / U \subseteq \mathbb{N}^{\mathbb{N}} / U$ with $D_i = \{n \in \mathbb{N} : n > i\}$. Is $D$ definable with parameters?
2. Let $U$ be nonprincipal. Show that $\mathbb{N}$, as a subset of the ultrapower of $(\mathbb{N}, <)$, has an upper bound and no greatest element. Why is it not internal?
3. Let $f_p(x) = x^2$ on $\mathbb{F}_p$. For which nonprincipal $U$ on the primes is the ultraproduct of these functions onto?
:::
