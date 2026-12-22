---
title: The Killing form and Cartan's criteria
---

Each element $x$ of a Lie algebra $L$ acts on $L$ by the linear map $\operatorname{ad} x$. For two elements, the number $\operatorname{tr}(\operatorname{ad} x \operatorname{ad} y)$ defines a symmetric bilinear form on $L$. We can compute it from a table of brackets (@fig:kill-opening).

::: figure fig:kill-opening {fig=a9-kill-opening width=0.55}
The matrix of the form $\kappa(x, y) = \operatorname{tr}(\operatorname{ad} x \operatorname{ad} y)$ on $\mathfrak{sl}_2$ in the basis $e$, $h$, $f$. Its three nonzero entries are shaded. The determinant is $-128$.
:::

Cartan showed that this one form decides two questions in characteristic $0$. It tells whether $L$ is solvable, and whether $L$ is semisimple. The semisimple algebras then split into simple ideals, and all their derivations are inner.

## Goals

After this chapter you can:

- compute the Killing form of a Lie algebra from its brackets, and find its radical and, over $\mathbb{R}$, its signature;
- prove that a trace form is invariant, and that the orthogonal space of an ideal is an ideal;
- derive the Killing forms of $\mathfrak{gl}_n$, $\mathfrak{sl}_n$, $\mathfrak{so}_n$ and $\mathfrak{sp}_{2n}$ from the trace of $z \mapsto azb$;
- prove Cartan's criteria for solvability and for semisimplicity from the trace lemma;
- split a semisimple Lie algebra into its simple ideals, and list all its ideals;
- prove that every derivation of a semisimple Lie algebra is inner;
- use the signature to show that two real Lie algebras are not isomorphic.

## Prerequisites

From Chapter 1 you need ideals, the center $Z(L)$, the derived algebra $[L, L]$, simple Lie algebras, modules and derivations. You also need the algebras $\mathfrak{gl}_n$, $\mathfrak{sl}_n$, $\mathfrak{so}_n$ and $\mathfrak{sp}_{2n}$. From Chapter 3 you need [[solvable-lie-algebra|solvable Lie algebras]], [[engel-theorem|Engel's theorem]], [[lie-theorem-solvable|Lie's theorem]] and [[semisimple-lie-algebra|semisimple Lie algebras]]. From A2 you need [[bilinear-form|bilinear forms]], [[nondegenerate-form|nondegenerate forms]] and the [[signature|signature]] (Chapter 10), complexifications (Chapter 11), and the Jordan-Chevalley decomposition (Chapter 5).

## Conventions

Every Lie algebra and every module in this chapter has finite dimension. From Section 4.4 on, $k$ is a subfield of $\mathbb{C}$, such as $\mathbb{Q}$, $\mathbb{R}$ or $\mathbb{C}$. The same theorems hold over every field of characteristic $0$, with an algebraic closure in the place of $\mathbb{C}$. In Sections 4.1 to 4.3 we name the field each time.
