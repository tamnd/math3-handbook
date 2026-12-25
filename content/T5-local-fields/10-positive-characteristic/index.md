---
title: Local fields of positive characteristic
---

A whole number and a polynomial over a finite field behave alike. Both can be divided with a remainder, both have a unique factorization, and both have finite residue rings. The fraction fields $\mathbb{Q}$ and $\mathbb{F}_q(t)$ have places, and the completions at these places are the local fields. In @fig:lpos-opening the two columns stand side by side.

::: figure fig:lpos-opening {fig=t5-lpos-opening width=0.95}
The places of $\mathbb{Q}$ and of $\mathbb{F}_3(t)$ with their completions. The bar over a place shows the number of elements of the residue field. $\mathbb{Q}$ has one place for each number of the list $2, 3, 5, 7, \dots$ and one place with no residue field. $\mathbb{F}_3(t)$ has four places with $3$ elements, three with $9$, and all its places are of the same kind.
:::

Up to now the letter $K$ stood for both kinds of local fields, and most proofs did not see a difference. This chapter is about the difference. In the right column many questions become easier. The zeta function is a fraction with one pole, and the law of reciprocity follows in ten lines from a product over the roots. The Riemann hypothesis is a theorem there. But there is also something new. A field such as $\mathbb{F}_2((t))$ has infinitely many quadratic extensions, and one of them is not separable.

@sec:lpos-c2 and @sec:lpos-terjanian ask a question on equations with many unknowns. Over $\mathbb{F}_q((t))$ each form of degree $d$ in more than $d^2$ variables has a nontrivial zero. Emil Artin expected the same for $\mathbb{Q}_p$. For $d = 2$ he was right, and for $d = 4$ he was not. We show a form that proves it.

## Goals

After this chapter you can:

- find the places of $\mathbb{F}_q(t)$ that split or ramify in a quadratic extension;
- bring an equation $y^p - y = a$ over $\mathbb{F}_q((t))$ into its reduced form and read off the ramification;
- prove the reciprocity law for polynomials, and compute symbols with it;
- compute the L-function of a quadratic extension of $\mathbb{F}_q(t)$;
- build extensions of $\mathbb{F}_q(t)$ from the zeros of the polynomials of Carlitz;
- decide with a count of variables if a form over a finite field or over $\mathbb{F}_q((t))$ must have a nontrivial zero.

## Prerequisites

From Chapter 1 you need the places of $\mathbb{F}_q(t)$ (@thm:labs-rational-places), and from Chapter 4 the completions (@ex:lcdv-completion-function-field). From Chapter 5 you need the places of an extension (@thm:lext-tensor), and from Chapter 6 the Eisenstein polynomials (@thm:lunr-eisenstein). @sec:lpos-artin-schreier uses the ramification groups of Chapter 7 and Hilbert's formula of Chapter 8. From A5 you need the extensions $y^p - y = a$ (@prop:kumm-artin-schreier) and the resultant (@def:splf-resultant).

In this chapter $q$ is a power of a prime $p$, $A = \mathbb{F}_q[t]$ and $F = \mathbb{F}_q(t)$. For $a \in A$ with $a \neq 0$ we write $\lvert a \rvert = q^{\deg a}$. This is the number of elements of $A/(a)$. The letters $P$ and $Q$ stand for monic irreducible polynomials in $A$, and $F_P$ and $F_\infty$ are the completions of $F$.
