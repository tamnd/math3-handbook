---
title: Algebraic closure and transcendence bases
---

Every polynomial over $\mathbb{C}$ has a root in $\mathbb{C}$. This chapter asks for the same property over any field $K$. It builds a field $\overline{K}$ that is algebraic over $K$ and in which every polynomial has a root. Then it shows that $\overline{K}$ is unique up to an isomorphism over $K$. For $\mathbb{Q}$ the answer is the field $\overline{\mathbb{Q}}$ of algebraic numbers, and for $\mathbb{F}_p$ it is the union of the finite fields $\mathbb{F}_{p^{n!}}$.

The field $\overline{\mathbb{Q}}$ is countable, while $\mathbb{R}$ is not. So most real numbers are not algebraic. @fig:aclo-opening shows the real algebraic numbers of degree at most 3 whose polynomials have coefficients at most 2 in absolute value. There are 187 of them. The number $\sum_k 10^{-k!} = 0.110001000\dots$ is close to fractions with small denominators, closer than any algebraic number can be. Liouville used this in 1844 to give the first numbers proved to be transcendental.

::: figure fig:aclo-opening {fig=a5-aclo-opening width=0.95}
The 187 real roots of the integer polynomials of degree at most 3 with every coefficient in $\{-2, \dots, 2\}$. All of them lie between $-3$ and $3$. The height of each mark is the degree of the root over $\mathbb{Q}$. Liouville's number $\sum_k 10^{-k!}$, $e$ and $\pi$ are marked; all three are transcendental.
:::

The second half of the chapter measures how far an extension is from algebraic. Elements $t_1, \dots, t_n$ are algebraically independent when they satisfy no polynomial equation, as the variables of $K(x_1, \dots, x_n)$ do. A maximal set of them is a transcendence basis, and all transcendence bases have the same size, the transcendence degree. The proofs follow the linear algebra of A1, with "algebraic over" in place of "in the span of". The chapter ends with Lüroth's theorem: every field strictly between $K$ and $K(t)$ is again of the form $K(u)$. The circle $x^2 + y^2 = 1$ gives an example, with the parameter $t = y/(1 + x)$.

## Goals

After this chapter you can:

- decide whether a field is algebraically closed, and prove that $\overline{\mathbb{Q}}$ is;
- build an algebraic closure of any field by Artin's construction, and extend an embedding to it with Zorn's lemma;
- describe the algebraic closure of $\mathbb{F}_p$ as a union of finite fields;
- prove that the algebraic numbers are countable, and conclude that transcendental numbers exist;
- prove Liouville's theorem, and show that $\sum_k 10^{-k!}$ is transcendental;
- test elements for algebraic independence, and find a transcendence basis and the transcendence degree of a field such as $\mathbb{Q}(x, y, \sqrt{x^2 + y^2})$;
- compute a transcendence degree from the rank of a Jacobian matrix;
- find a generator of a subfield of $K(t)$, and parametrize the circle by rational functions.

## Prerequisites

From Chapter 1 you need [[algebraic-element|algebraic]] and [[transcendental-element|transcendental elements]] (@def:fext-algebraic), the field $K(t)$ of rational functions (@prop:fext-transcendental), the [[algebraic-number|algebraic numbers]] (@ex:fext-algebraic-numbers) and the two theorems on algebraic elements (@thm:fext-algebraic-subfield, @thm:fext-algebraic-tower). From Chapter 2 you need [[splitting-field|splitting fields]] and the extension of an isomorphism to $K(\alpha)$ (@thm:splf-extension). From Chapter 5 you need the subfields of a [[finite-field|finite field]] (@thm:ffld-subfields). From Chapter 6 you need the fundamental theorem of algebra (@thm:ftgt-fta). From A4 you need [[maximal-ideal|maximal ideals]] (@prop:rquo-maximal-exists), [[multivariate-polynomial-ring|polynomial rings in several variables]] and [[gauss-lemma|Gauss's lemma]] (@thm:pring-gauss-lemma). From A2 you need [[zorns-lemma|Zorn's lemma]] (@thm:fld-zorn), and from A1 the [[linear-independence|linear independence]] and the exchange lemma (@thm:exchange). From F1 you need [[countable-set|countable]] and [[uncountable-set|uncountable sets]] (@prop:card-countable-union, @thm:cantor-diagonal).
