---
title: The classical groups as groups of Lie type
---

Six letters have 15 pairs, for example $\{1, 2\}$. They can be divided into three pairs in 15 ways, for example $\{1,2\}, \{3,4\}, \{5,6\}$. Now take the 15 nonzero vectors of $\mathbb{F}_2^4$ and the form $B(x, y) = x_1y_2 + x_2y_1 + x_3y_4 + x_4y_3$. There are 15 planes on which $B$ is 0. The two pictures are the same, and it is @fig:liet-opening. Its symmetry group has $720 = 6!$ elements. Why does a group of matrices know about six letters?

::: figure fig:liet-opening {fig=a15-liet-opening width=0.72}
The 15 nonzero vectors of $\mathbb{F}_2^4$ as points, and the 15 planes on which the form $B$ is 0 as lines: five edges, five segments through a corner and five arcs. Each line has three points, and each point lies on three lines. The marked line consists of $1000$, $0010$ and $1010$.
:::

The matrices behind the picture keep a form. This idea gives almost all finite simple groups that we can write down. An alternating form gives the symplectic groups, a Hermitian form gives the unitary groups, and a quadratic form gives the orthogonal groups. Together with $\mathrm{PSL}_n(q)$ these are the classical groups. One method handles them all: count the vectors on which the form is 0, move them around, and generate the group by the simplest elements that keep the form.

Section 9.1 computes with the 15 points. Section 9.2 finds all nondegenerate forms over finite fields. Section 9.3 proves the extension theorem of Witt, which says that the groups move subspaces as freely as the form allows. The orders of the groups follow in Section 9.4. Sections 9.5 and 9.6 prove that the symplectic and the unitary groups give simple groups, with a few exceptions. Section 9.7 treats the orthogonal groups and explains the number $6!$ above. Section 9.8 looks for the common pattern and gives the list of the simple groups of Lie type. Section 9.9 chooses random elements of these groups with a computer.

## Goals

After this chapter you can:

- recognize a form over a finite field from a few numbers, and count its isotropic vectors;
- extend an isometry between subspaces to the whole space, step by step;
- compute the orders of the symplectic, unitary and orthogonal groups;
- prove that $\mathrm{PSp}_{2m}(q)$ and $\mathrm{PSU}_n(q)$ are simple, and say what fails in the exceptions;
- explain the isomorphisms $\mathrm{SL}_4(2) \cong A_8$ and $\mathrm{Sp}_4(2) \cong S_6$;
- find a finite simple group of Lie type in the list of families, with its order.

## Prerequisites

From A2 you need bilinear, alternating and quadratic forms over a field (@def:form-nondegenerate, @def:form-alternating, @def:form-quadratic-field, @thm:form-orthogonal-basis, @thm:form-symplectic-basis). Section 9.7 uses the exterior square of a space of dimension 4 (@thm:wedge-basis, @prop:wedge-induced, @thm:wedge-det-top, @prop:wedge-subspace, @thm:wedge-decomposable). From A3 you need the orbit-stabilizer theorem (@thm:act-orbit-stabilizer), the Sylow theorems (@thm:syl-second), the simple groups $A_n$ (@thm:alt-an-simple) and the normal subgroups of $S_n$ (@cor:alt-normal-sn).

From Chapter 1 you need blocks and primitive actions (@def:prim-block, @def:prim-primitive, @prop:prim-two-transitive). From Chapter 8 you need finite fields (@prop:pslq-finite-field), the groups $\mathrm{SL}_n(q)$ with their transvections (@def:pslq-transvection, @thm:pslq-generate, @thm:pslq-perfect), Iwasawa's lemma (@lem:pslq-iwasawa) and flags (@def:pslq-flag).
