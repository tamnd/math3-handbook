---
title: Two kinds of local fields
---

Two families of fields look alike and have different characteristics. This section states a theorem of James Ax and Simon Kochen, which says that a sentence sees no difference between them for large primes. We do not prove it, and we describe its most famous use.

## Digits with and without carries

The field $\mathbb{Q}_p$ of the *$p$-adic numbers* contains $\mathbb{Q}$. Each of its elements has an expansion
$$ \sum_{k \geq m} c_k p^k , \qquad m \in \mathbb{Z}, \quad c_k \in \{0, 1, \dots, p - 1\} . $$
It is unique up to zeros at the beginning, and it can go on without end toward the high powers. One adds and multiplies with carries. For example, $-1 = (p - 1) + (p - 1) p + (p - 1) p^2 + \cdots$, because the sum of this expansion and $1$ has only digits 0. The field has characteristic 0. T2 constructs it.

The field $\mathbb{F}_p((t))$ consists of the *formal Laurent series*
$$ \sum_{k \geq m} c_k t^k , \qquad m \in \mathbb{Z}, \quad c_k \in \mathbb{F}_p . $$
One adds and multiplies them as polynomials, without carries. The field has characteristic $p$. The expansions with $m \geq 0$ form a ring in both fields, the *valuation ring*. It is $\mathbb{Z}_p$ in the first field and $\mathbb{F}_p[[t]]$ in the second one.

Let $\mathcal{L}$ be the language of rings with one more unary relation symbol, which means the valuation ring.

::: theorem thm:ulpr-ax-kochen (Ax and Kochen) {lean="none: the theorem is stated without proof, and Mathlib does not have it"}
Let $U$ be a nonprincipal ultrafilter on the set of the prime numbers. Then, as $\mathcal{L}$-structures,
$$ \prod_p \mathbb{Q}_p / U \equiv \prod_p \mathbb{F}_p((t)) / U . $$
:::

The theorem is from [@axkochen1965]. [@kruckman2013, Section 5.2] proves it under the continuum hypothesis, with two quoted lemmas, and sketches in Appendix B how to avoid it. Here is a form without ultrafilters: each $\mathcal{L}$-sentence has the same truth value in $\mathbb{Q}_p$ and in $\mathbb{F}_p((t))$ for all but finitely many $p$. Indeed, if a sentence $\sigma$ has different truth values for infinitely many $p$, then $\sigma$ or $\neg \sigma$ is true in $\mathbb{Q}_p$ and false in $\mathbb{F}_p((t))$ for all $p$ in an infinite set $S$. As in @prop:ulpr-minus-one, there is a nonprincipal $U$ with $S \in U$, and the two ultraproducts are not equivalent. The other direction is the theorem of Łoś.

The number of exceptions depends on the sentence. For a prime $q$, the sentence $\chi_q$ of @ex:ulpr-characteristic is true in $\mathbb{F}_q((t))$ and false in $\mathbb{Q}_q$, so $q$ is an exception for it.

## Forms in many variables

A *form* of degree $d$ is a polynomial in which each monomial has the total degree $d$. It has the zero $(0, \dots, 0)$, and each other zero is called *nontrivial*. Emil Artin conjectured that a form of degree $d$ in more than $d^2$ variables over $\mathbb{Q}_p$ always has a nontrivial zero.

::: corollary cor:ulpr-artin (The conjecture of Artin for large primes) {lean="none: it follows from the theorem of Ax and Kochen, which is stated without proof"}
For each $d \geq 1$ there is a finite set $P(d)$ of primes such that for each prime $p \notin P(d)$, each form of degree $d$ in more than $d^2$ variables over $\mathbb{Q}_p$ has a nontrivial zero in $\mathbb{Q}_p$.
:::

The corollary follows from two theorems that we do not prove. Serge Lang showed that a form of degree $d$ in more than $d^2$ variables over $\mathbb{F}_p((t))$ has a nontrivial zero, for each $p$ [@lang1952]. Now fix $d$. It is enough to look at forms in exactly $d^2 + 1$ variables, because we can put $0$ for the other variables. Such a form has a fixed finite number of coefficients. So a sentence $\sigma_d$ says that each of these forms has a nontrivial zero. By Lang, $\sigma_d$ is true in each $\mathbb{F}_p((t))$, and by the theorem of Ax and Kochen it is true in $\mathbb{Q}_p$ for all but finitely many $p$.

No sentence speaks about all degrees at once, so the finite set $P(d)$ depends on $d$. It cannot be left out. Guy Terjanian found a form of degree 4 in 18 variables over $\mathbb{Q}_2$ with only the trivial zero [@terjanian1966]. Since $18 > 16$, the prime 2 lies in $P(4)$, and the conjecture is false as Artin stated it. See the introduction of [@heathbrown2010].

::: check chk:ulpr-ax-kochen
1. What is the expansion of $1 + (p - 1)$ in $\mathbb{Q}_p$, and what is the sum $1 + (p - 1)$ in $\mathbb{F}_p((t))$?
2. Why does the theorem not say that $\mathbb{Q}_p \equiv \mathbb{F}_p((t))$ for large $p$?
3. Let $\sigma_d$ be true in $\mathbb{Q}_p$. Which part of the conjecture of Artin holds for this $p$?
:::
