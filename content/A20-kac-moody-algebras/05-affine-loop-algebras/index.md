---
title: Affine algebras as central extensions of loop algebras
---

Chapter 2 defines the affine Kac-Moody algebras by generators and relations. This chapter builds the untwisted ones from a simple Lie algebra of finite dimension: take Laurent polynomials with values in it, add one central element and one derivation. A twist by an automorphism gives a twisted type.

::: figure fig:afla-opening {fig=a20-afla-opening width=0.9}
The basis vectors $t^n e$, $t^n h$, $t^n f$ of the loops in $\mathfrak{sl}_2$ for $|n| \le 3$. The column is the power $n$ of $t$, and the row is the eigenvalue of $\tfrac12 \operatorname{ad} h$. The filled dots are $e_1 = e$, $f_1 = f$, $e_0 = tf$ and $f_0 = t^{-1}e$.
:::

## Goals

After this chapter you can:

- describe the central extensions of a Lie algebra by 2-cocycles, and find all 2-cocycles of a loop algebra;
- build the affine algebra $\hat{\mathfrak{g}}$ of type $X^{(1)}$ from a simple algebra of type $X$, and prove that it is a Kac-Moody algebra;
- find the roots, the multiplicities, the normalized form, the fundamental weights and $\rho$ of $\hat{\mathfrak{g}}$;
- build the algebra of type $A_2^{(2)}$ from a twist of $\mathfrak{sl}_3$;
- prove that a tensor product of evaluation modules at distinct points is irreducible.

## Prerequisites

From Chapter 1: marks and comarks (@def:gcmx-marks) and the untwisted matrices (@prop:gcmx-highest-root). From Chapter 2: realizations (@def:kmal-realization), the centre (@prop:kmal-centre) and the recognition of $\mathfrak{g}(A)$ (@prop:kmal-recognition). From Chapter 3: the standard form (@thm:ivbf-form), the normalized form (@def:ivbf-normalized) and the Weyl vector (@def:ivbf-weyl-vector). From A9: [[simple-lie-algebra|simple Lie algebras]], [[invariant-bilinear-form|invariant forms]], the [[highest-root|highest root]] (@def:dynk-highest-root), Whitehead's first lemma (@prop:ssla-whitehead) and [[fundamental-weight|fundamental weights]]. From A6: [[schur-lemma|Schur's lemma]] (@prop:ssm-schur-closed).
