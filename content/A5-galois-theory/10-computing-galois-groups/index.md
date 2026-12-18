---
title: Computing Galois groups
---

The fundamental theorem turns questions about fields into questions about a group. To use it, we must know the group. For $x^3 - 2$ and $x^4 - 2$ Chapter 6 found it by hand, from explicit roots. For most polynomials the roots have no such formula, and we need other tools. This chapter gives three of them.

The first tool is the discriminant. It is the square of the product of the differences of the roots, and it lies in the ground field. It is a square there exactly when the group contains only even permutations. For a cubic this decides everything. For a quartic it needs a partner, the resolvent cubic, whose roots are the three values of $\alpha_1\alpha_2 + \alpha_3\alpha_4$.

The second tool is reduction modulo primes. Factor $x^5 - 4x + 2$ modulo the first 200 primes and count how often each pattern of degrees appears (@fig:cgal-opening). The shares come close to the shares of the cycle types in $S_5$. Dedekind's theorem explains why each pattern is the cycle type of an element of the group, and Chebotarev's theorem explains the shares.

::: figure fig:cgal-opening {fig=a5-cgal-opening width=0.95}
The degrees of the factors of $x^5 - 4x + 2$ modulo the first 200 primes, without $p = 2$, which divides the discriminant. Solid bars: the share of the 199 primes with each pattern, from $1^5$ (five linear factors) to $5$ (irreducible). Dashed bars: the share of the permutations in $S_5$ with that cycle type.
:::

The third tool is the general resolvent. A polynomial in the roots that a subgroup $H$ of $S_n$ fixes gives a resolvent polynomial, and a simple rational root of it tells that the group lies in a conjugate of $H$. For quintics the resolvent of degree 6 separates the solvable groups from $A_5$ and $S_5$.

The chapter ends with the opposite question. Given a finite group $G$, is there a polynomial over $\mathbb{Q}$ with group $G$? This is the inverse Galois problem. We prove the answer is yes for every abelian group, with the cyclotomic fields of Chapter 7, and we survey what is known beyond that.

Throughout the chapter the ground field has characteristic 0, and mostly it is $\mathbb{Q}$. A polynomial $f$ of degree $n$ has the roots $\alpha_1, \dots, \alpha_n$ in a splitting field $L$, and $G = \operatorname{Gal}(f)$ acts on them as a subgroup of $S_n$ (@def:ftgt-poly-group). We write $C_n$ for a cyclic group of order $n$.

## Goals

After this chapter you can:

- compute the discriminant of a polynomial from its roots, from the resultant of $f$ and $f'$, or by the formula for a cubic;
- decide whether the group of an irreducible cubic is $A_3$ or $S_3$;
- decide the group of an irreducible quartic among $S_4$, $A_4$, $D_4$, $C_4$ and $V_4$ with the resolvent cubic and the discriminant;
- read elements of the group from the factors of $f$ modulo primes, and prove $G = S_n$ this way;
- guess the group from the statistics of the factor patterns, and say why a guess is not a proof;
- build a resolvent for a subgroup of $S_n$ and use the sextic resolvent of a quintic;
- realize every finite abelian group as a Galois group over $\mathbb{Q}$.

## Prerequisites

From Chapter 6 you need the [[galois-group-of-polynomial|Galois group of a polynomial]], the fact that an irreducible polynomial has a transitive group (@prop:ftgt-transitive), and the fundamental theorem (@thm:ftgt-fundamental). From Chapter 2 you need [[symmetric-polynomial|symmetric polynomials]] (@cor:splf-symmetric-roots) and the [[resultant]] (@def:splf-resultant). From Chapter 5 you need the [[frobenius-automorphism|Frobenius automorphism]] and its orbits on the roots of a polynomial (@prop:ffld-conjugates), and from Chapter 7 the cyclotomic fields (@thm:cycl-galois-group). From A3 you need the [[cycle-type|cycle type]] of a permutation (@def:alt-cycle-type), the [[alternating-group|alternating group]] (@def:alt-alternating-group), the [[dihedral-group|dihedral group]] and the [[klein-four-group|Klein four-group]]. From Chapter 8 you need the solution of the cubic (@thm:kumm-cubic), Galois's criterion (@thm:kumm-criterion) and the group of $x^5 - 2$ (@prop:kumm-x5-minus-2). From A3 you also need Sylow's third theorem (@thm:syl-third), the structure of finite abelian groups (@thm:fab-structure) and the conjugacy classes of $S_n$ (@thm:alt-conjugacy). From A4 you need [[reduction-mod-p|reduction modulo a prime]] (@def:irrt-reduction), Gauss's lemma (@thm:pring-gauss-lemma) and @cor:rcrt-f1.
