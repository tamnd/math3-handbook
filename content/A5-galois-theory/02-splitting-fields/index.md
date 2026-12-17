---
title: Algebraic extensions and splitting fields
---

The polynomial $x^3 - 2$ has three complex roots: the real number $\theta = \sqrt[3]{2}$ and the two numbers $\omega\theta$ and $\omega^2\theta$, with $\omega = e^{2\pi i/3}$ (@fig:splf-opening). Each root generates a field of degree 3 over $\mathbb{Q}$. The three fields are isomorphic, since each is a copy of $\mathbb{Q}[x]/(x^3 - 2)$. Yet each contains one root and misses the other two. How big is the smallest field that contains all three roots?

::: figure fig:splf-opening {fig=a5-splf-opening width=0.95}
The three roots of $x^3 - 2$ in the complex plane, with $\theta = \sqrt[3]{2}$. Each root generates a field of degree 3 over $\mathbb{Q}$: $\mathbb{Q}(\theta)$ lies in $\mathbb{R}$, and $\mathbb{Q}(\omega\theta)$ and $\mathbb{Q}(\omega^2\theta)$ do not. Each of the three fields contains one root. The smallest field with all three is $\mathbb{Q}(\theta, \omega)$, of degree 6.
:::

The answer is $\mathbb{Q}(\theta, \omega)$, of degree 6, and this chapter builds such fields for every polynomial. A splitting field of $f$ over $K$ is a field generated over $K$ by all the roots of $f$. Kronecker's construction of Chapter 1, repeated once for each root, shows that a splitting field exists. A theorem on extending isomorphisms shows that it is unique up to isomorphism. The same theorem counts the automorphisms of the splitting field that fix $K$. They permute the roots, and for $x^3 - 2$ they are all six permutations of the three cube roots. These groups of automorphisms are the subject of the rest of the volume.

The last section turns to the oldest tool of the theory. An expression in the roots that does not change when the roots are permuted is a polynomial in the coefficients. This is the fundamental theorem on symmetric polynomials. With it we compute power sums of roots by Newton's identities, and we find a polynomial over $\mathbb{Q}$ with the root $\sqrt 2 + \sqrt[3]{3}$ as a resultant, without any linear algebra in $\mathbb{Q}(\sqrt 2, \sqrt[3]{3})$. A Go package writes symmetric polynomials in the elementary ones and computes resultants with exact rationals.

## Goals

After this chapter you can:

- find the splitting field of a polynomial over $\mathbb{Q}$ or over a finite field, and compute its degree;
- extend an isomorphism of fields to a simple extension and to a splitting field, and count the extensions;
- list the automorphisms of a small splitting field as permutations of the roots, as for $\mathbb{Q}(\sqrt 2, \sqrt 3)$ and $\mathbb{Q}(\sqrt[3]{2}, \omega)$;
- write a symmetric polynomial in the elementary symmetric polynomials, and compute power sums of roots with Newton's identities;
- compute a resultant, and use it to find a polynomial with the root $\alpha + \beta$.

## Prerequisites

From Chapter 1 you need [[field-extension|field extensions]], the [[algebraic-degree|degree]] and the [[element-minimal-polynomial|minimal polynomial]] of an algebraic element, and the structure $K(\alpha) \cong K[x]/(m_\alpha)$. From A4 you need the [[adjoined-root|adjoined root]] (Chapter 2), [[ring-isomorphism|ring isomorphisms]], and [[multivariate-polynomial-ring|polynomials in several variables]] (Chapter 5). From A3 you need the [[symmetric-group|symmetric group]], the [[klein-four-group|Klein four-group]] and [[automorphism|automorphisms]]. From A1 you need [[determinant|determinants]]. From S15 you need [[vieta-formulas|Vieta's formulas]] and [[symmetric-expression|symmetric expressions]] in the two roots of a quadratic.
