---
title: How large it is
---

The field $\mathbb{K}$ of Section 3.1 contains $\mathbb{Q}$. It has many more elements. This section counts the elements of ultraproducts, first over a countable index set and then over any infinite one.

## Countable factors over a countable set

If the factors have at most $n$ elements for $U$-almost all $i$, then so has the ultraproduct, because a sentence says this (@prop:fol-at-least-n). The next theorem treats the other case.

::: theorem thm:ulpr-size-countable (The size of an ultraproduct of countable structures)
Let $U$ be a nonprincipal ultrafilter on a countably infinite set $I$. Suppose that $\lvert M_i \rvert \leq \aleph_0$ for $U$-almost all $i$, and that for each $n \in \mathbb{N}$, $\lvert M_i \rvert \geq n$ for $U$-almost all $i$. Then $\prod_{i \in I} \mathfrak{M}_i / U$ has exactly $2^{\aleph_0}$ elements.
:::

The upper bound counts functions. For the lower bound we need many functions of which no two agree on a set of $U$. The branches of a tree give them, as in @fig:ulpr-tree: two different branches part at some level and never meet again.

::: figure fig:ulpr-tree {fig=f8-ulpr-tree width=0.9}
The first levels of the binary tree. Level $k$ has $2^k$ points, and they are $2^k$ different elements of a factor with at least $2^k$ elements. A branch picks one point in each level, so it is an element of the product. The two marked branches agree in the levels 0 and 1 and differ in all later levels. The picture stops at level 4, and the branches do not.
:::

::: proof
A bijection from $I$ to $\mathbb{N}$ carries $U$ to an ultrafilter on $\mathbb{N}$, so let $I = \mathbb{N}$.

*Upper bound.* Let $X \in U$ be the set of the $i$ with $\lvert M_i \rvert \leq \aleph_0$. The class $[a]$ depends only on the values of $a$ on $X$. So there are at most as many classes as functions in $\prod_{i \in X} M_i$, and there are at most $\aleph_0^{\aleph_0} = 2^{\aleph_0}$ of these (@prop:crd-continuum).

*Lower bound.* For $i \in \mathbb{N}$ let $k(i)$ be the largest $k \leq i$ with $2^k \leq \lvert M_i \rvert$. It exists, since $M_i$ is not empty. For each $m$ we have $k(i) \geq m$ if $i \geq m$ and $\lvert M_i \rvert \geq 2^m$, so $k(i) \geq m$ for $U$-almost all $i$. Choose an injective map $e_i$ from the set $\{0, 1\}^{k(i)}$ of the sequences of length $k(i)$ into $M_i$. For a sequence $\beta \colon \mathbb{N} \to \{0, 1\}$ let
$$ a_\beta(i) = e_i\bigl( \beta(0), \beta(1), \dots, \beta(k(i) - 1) \bigr) . $$
Let $\beta \neq \gamma$, and let $\beta(m) \neq \gamma(m)$. If $k(i) \geq m + 1$, then $a_\beta(i) \neq a_\gamma(i)$. This holds for $U$-almost all $i$, so $[a_\beta] \neq [a_\gamma]$. There are $2^{\aleph_0}$ sequences $\beta$, so there are at least $2^{\aleph_0}$ classes.
:::

So $\mathbb{K}$ has $2^{\aleph_0}$ elements, and so has each ultrapower of $(\mathbb{Z}, +)$ or $(\mathbb{Q}, <)$ over a nonprincipal ultrafilter on $\mathbb{N}$. Under the hypotheses on $I$ and $U$ and with countable factors, an ultraproduct is finite or has $2^{\aleph_0}$ elements. It is never countably infinite. With a principal ultrafilter the theorem is false, because then the ultraproduct has the size of one factor.

::: example ex:ulpr-complex (The complex numbers from finite fields)
Let $\overline{\mathbb{F}_p}$ be an algebraic closure of $\mathbb{F}_p$, and let $L = \prod_p \overline{\mathbb{F}_p} / U$ with a nonprincipal $U$ on the primes. For each $n \geq 1$ a sentence says that each monic polynomial of degree $n$ has a root. It is true in all factors, so $L$ is algebraically closed. As in @ex:ulpr-characteristic, $L$ has characteristic 0. Each $\overline{\mathbb{F}_p}$ is countably infinite, as a union of a strictly growing chain of finite fields (@prop:aclo-fpbar). So $\lvert L \rvert = 2^{\aleph_0} = \lvert \mathbb{C} \rvert$. Two algebraically closed fields of characteristic 0 with the same uncountable size are isomorphic (@prop:mstr-spectra). Hence
$$ \prod_p \overline{\mathbb{F}_p} / U \cong \mathbb{C} . $$
The isomorphism comes from two transcendence bases and a bijection between them. The axiom of choice gives these, and we have no rule for the isomorphism. But the consequence is concrete: a sentence of the language of rings that is true in $\overline{\mathbb{F}_p}$ for all but finitely many $p$ is true in $\mathbb{C}$. Chapter 5 starts from this fact.
:::

## Regular ultrafilters

Let $\kappa = \lvert I \rvert$ be any infinite cardinal. An ultrapower of $\mathfrak{M}$ over $I$ has at most $\lvert M \rvert^{\kappa}$ elements, because there are only so many functions. The next notion makes sure that this number is reached.

::: definition def:ulpr-regular (Regular ultrafilter)
A **regular ultrafilter** on an infinite set $I$ is an ultrafilter $U$ on $I$ for which there is a set $E \subseteq U$ with $\lvert E \rvert = \lvert I \rvert$ such that each $i \in I$ lies in only finitely many members of $E$.
:::

On $\mathbb{N}$ each nonprincipal ultrafilter is regular. Take for $E$ the sets $\{n, n + 1, n + 2, \dots\}$ for $n \in \mathbb{N}$. They lie in $U$, because they have finite complements, and $i$ lies in $i + 1$ of them. A principal ultrafilter is not regular: each of its members contains the same point $i_0$.

::: proposition prop:ulpr-regular-exists (Regular ultrafilters exist)
On each infinite set $I$ there is a regular ultrafilter.
:::

::: proof
Let $J$ be the set of the finite subsets of $I$. Then $\lvert J \rvert = \lvert I \rvert$, because there are $\lvert I \rvert^n = \lvert I \rvert$ sequences of length $n \geq 1$ in $I$ (@thm:crd-hessenberg). So it is enough to find a regular ultrafilter on $J$, and a bijection from $J$ to $I$ carries it over.

For $i \in I$ let $X_i = \{\Delta \in J : i \in \Delta\}$. The set $\{i_1, \dots, i_n\}$ lies in $X_{i_1} \cap \dots \cap X_{i_n}$, so by @lem:lsk-fip there is an ultrafilter $U$ on $J$ that contains each $X_i$. Let $E = \{X_i : i \in I\}$. If $i \neq j$, then $\{i\}$ lies in $X_i$ and not in $X_j$. So $\lvert E \rvert = \lvert I \rvert = \lvert J \rvert$. An element $\Delta \in J$ lies in $X_i$ only for the finitely many $i \in \Delta$.
:::

::: theorem thm:ulpr-size-regular (Ultrapowers over a regular ultrafilter)
Let $U$ be a regular ultrafilter on $I$, and let $\mathfrak{M}$ be an infinite structure. Then $\lvert M^I / U \rvert = \lvert M \rvert^{\lvert I \rvert}$.
:::

::: proof
The number of classes is at most the number $\lvert M \rvert^{\lvert I \rvert}$ of functions from $I$ to $M$. For the other direction let $E$ be as in @def:ulpr-regular. There are $\lvert M \rvert^{\lvert E \rvert} = \lvert M \rvert^{\lvert I \rvert}$ functions $g \colon E \to M$, and we assign to each of them a function $a_g \colon I \to M$.

Choose a linear order on $E$. Since $M$ is infinite, there are only $\lvert M \rvert$ finite sequences of elements of $M$. So there is an injective map $c$ from the set of these sequences into $M$. For $i \in I$ let $X_1 < \dots < X_n$ be the members of $E$ that contain $i$, and let
$$ a_g(i) = c\bigl( g(X_1), \dots, g(X_n) \bigr) . $$
Let $g \neq h$, and let $g(X) \neq h(X)$ for some $X \in E$. For each $i \in X$ the set $X$ is one of the $X_1, \dots, X_n$, so the two sequences differ at its place, and $a_g(i) \neq a_h(i)$. Since $X \in U$, we get $[a_g] \neq [a_h]$. So there are at least $\lvert M \rvert^{\lvert I \rvert}$ classes.
:::

One value $a_g(i)$ codes the values of $g$ at all members of $E$ that contain $i$. This is the idea of the tree again: a value codes a finite piece of $\beta$, and each larger piece is coded at almost all indices. By the theorem, a countably infinite structure has an elementary extension of size $\aleph_0^\kappa = 2^\kappa$ for each infinite $\kappa$, and we can write down what its elements are.

::: check chk:ulpr-size
1. Let $M_i = \{0, 1, \dots, i\}$ for $i \in \mathbb{N}$, and let $U$ be nonprincipal. How many elements does $\prod_i M_i / U$ have? How many are there if we replace $M_i$ by $\{0, 1, 2\}$ for each even $i$?
2. Where does the proof of @thm:ulpr-size-countable use that $U$ is not principal?
3. How many elements does an ultrapower of $(\mathbb{R}, <)$ over a nonprincipal ultrafilter on $\mathbb{N}$ have?
:::
