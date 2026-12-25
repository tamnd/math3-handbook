---
title: The general polynomial
---

A formula like Cardano's takes the coefficients of a polynomial as letters. It works for every cubic because it works for the cubic whose coefficients are indeterminates. This section makes that cubic, and its analogue of every degree, into a field extension, and computes its Galois group.

## Roots as indeterminates

Let $K$ be a field and let $t_1, \dots, t_n$ be indeterminates. Write $F = K(t_1, \dots, t_n)$ for the field of rational functions in them. Recall the elementary symmetric polynomials of @def:splf-symmetric:
$$ e_1 = \sum_i t_i , \quad e_2 = \sum_{i < j} t_it_j , \quad \dots , \quad e_n = t_1t_2 \cdots t_n . $$
Let $E = K(e_1, \dots, e_n)$, a subfield of $F$. The polynomial
$$ f = (x - t_1)(x - t_2) \cdots (x - t_n) = x^n - e_1x^{n-1} + e_2x^{n-2} - \dots + (-1)^ne_n $$
has its coefficients in $E$ and its roots $t_1, \dots, t_n$ in $F$. @fig:quin-general shows the two fields for $n = 3$.

::: figure fig:quin-general {fig=a5-quin-general width=0.9}
The general cubic. Left: the field $F = K(t_1, t_2, t_3)$ over $E = K(e_1, e_2, e_3)$, of degree $3! = 6$. Right: the six elements of $S_3$ act on $F$ by permuting $t_1, t_2, t_3$, the vertices of the triangle. Each element fixes $e_1 = t_1 + t_2 + t_3$, $e_2 = t_1t_2 + t_1t_3 + t_2t_3$ and $e_3 = t_1t_2t_3$.
:::

Each $\pi \in S_n$ permutes the indeterminates, and so gives a ring automorphism of $K[t_1, \dots, t_n]$ over $K$. It extends to the field of fractions by $\pi(p/q) = \pi(p)/\pi(q)$. So $S_n$ acts on $F$ by automorphisms over $K$, and each of them fixes every $e_i$. The automorphism of $\pi \neq 1$ moves some $t_i$, so the action is faithful.

::: theorem thm:quin-general-group (The group of the general polynomial) {lean="none: Mathlib does not compute the Galois group of the general polynomial over the field of symmetric functions, and the computation is left to a later pass"}
Let $K$ be a field, $F = K(t_1, \dots, t_n)$ and $E = K(e_1, \dots, e_n)$. Then:

1. $F$ is a splitting field of $f = \prod_i (x - t_i)$ over $E$;
2. $E$ is the fixed field $F^{S_n}$, $[F : E] = n!$ and $\operatorname{Gal}(F/E) = S_n$, acting on the roots $t_1, \dots, t_n$ by all permutations;
3. the $e_i$ are algebraically independent over $K$: if $q \in K[y_1, \dots, y_n]$ and $q(e_1, \dots, e_n) = 0$, then $q = 0$.
:::

::: proof
1. The roots of $f$ are $t_1, \dots, t_n$, and they generate $F$ over $K$, so also over $E$. So $F$ is a splitting field of $f$ over $E$, and $[F : E] \leq n!$ by @prop:splf-degree-bound. Part 2 shows that equality holds.

2. The group $S_n$ acts faithfully on $F$, so it is a finite group of automorphisms of $F$. Let $F^{S_n}$ be its fixed field. By Artin's theorem (@thm:ftgt-artin), $[F : F^{S_n}] = n!$ and $\operatorname{Gal}(F/F^{S_n}) = S_n$. Each $e_i$ is fixed by $S_n$, so $E \subseteq F^{S_n}$. By the tower law,
$$ n! \geq [F : E] = [F : F^{S_n}]\,[F^{S_n} : E] = n!\,[F^{S_n} : E] . $$
So $[F^{S_n} : E] = 1$, that is, $E = F^{S_n}$, and $[F : E] = n!$. Then $\operatorname{Gal}(F/E) = S_n$.

3. This is the uniqueness in @thm:splf-symmetric-fundamental. The polynomial $0 \in K[t_1, \dots, t_n]$ is symmetric, and it equals both $0(e_1, \dots, e_n)$ and $q(e_1, \dots, e_n)$, so $q = 0$.
:::

Part 2 contains a statement about rational functions. A rational function in $t_1, \dots, t_n$ that is unchanged by every permutation is a rational function in $e_1, \dots, e_n$. The fundamental theorem on symmetric polynomials says the same for polynomials, and it is the source of part 3.

## The general polynomial

Part 3 says that the coefficients of $f$ behave like independent letters. So the polynomial whose coefficients are letters has the same Galois group.

::: definition def:quin-general-polynomial (General polynomial)
Let $K$ be a field and let $s_1, \dots, s_n$ be indeterminates. The **general polynomial** of degree $n$ over $K$ is
$$ g = x^n - s_1x^{n-1} + s_2x^{n-2} - \dots + (-1)^ns_n $$
in $K(s_1, \dots, s_n)[x]$.
:::

::: lean def:quin-general-polynomial
:::

By part 3 of @thm:quin-general-group, the ring map $K[s_1, \dots, s_n] \to K[e_1, \dots, e_n]$ with $s_i \mapsto e_i$ is onto and has kernel 0. It is an isomorphism, so it extends to an isomorphism of fields $K(s_1, \dots, s_n) \to E$ that sends $g$ to $f$. By the uniqueness of splitting fields (@thm:splf-uniqueness), the general polynomial $g$ has the Galois group $S_n$ over $K(s_1, \dots, s_n)$. Its roots are $n$ new elements $t_1, \dots, t_n$, and every permutation of them is an automorphism.

For $n = 2$ this is the quadratic formula. The field $E(\sqrt{\Delta})$ with $\Delta = (t_1 - t_2)^2 = e_1^2 - 4e_2$ is all of $F$, since $t_1 = (e_1 + \sqrt\Delta)/2$. For $n = 3$ the group $S_3$ is solvable with the chain $S_3 \supset A_3 \supset 1$, and @thm:kumm-cubic follows this chain.

::: pitfall pit:quin-specialize (A specialization can have a smaller group)
Replacing the letters $s_i$ by numbers can shrink the group. The general quadratic has the group $S_2$, but $x^2 - 3x + 2 = (x - 1)(x - 2)$ has the trivial group over $\mathbb{Q}$. A theorem about the general polynomial speaks about formulas in the letters $s_i$, not about each polynomial with numerical coefficients.
:::

::: check chk:quin-general
1. For $n = 3$, write $t_1^2 + t_2^2 + t_3^2$ as a polynomial in $e_1, e_2, e_3$.
2. Which subgroup of $S_3$ fixes $\delta = (t_1 - t_2)(t_1 - t_3)(t_2 - t_3)$? What is the degree of $E(\delta)$ over $E$?
3. Why does the proof of @thm:quin-general-group need Artin's theorem rather than the fundamental theorem of Galois theory?
:::
