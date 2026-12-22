---
title: The quintic and the Abel-Ruffini theorem
---

Chapter 8 proved Galois's criterion: a polynomial is solvable by radicals exactly when its Galois group is solvable. This chapter applies it to the equation of degree 5. Three quintics show the range of what can happen (@fig:quin-opening). The polynomial $x^5 - 4x + 2$ has the group $S_5$, which is not solvable, so no formula by radicals gives its roots. The polynomial $x^5 - 2$ is solved by $\sqrt[5]{2}$ and the fifth roots of unity. The minimal polynomial of $2\cos(2\pi/11)$ has five real roots, and a cyclic group of order 5.

::: figure fig:quin-opening {fig=a5-quin-opening width=0.95}
The roots of three quintics in the complex plane. Left: $x^5 - 4x + 2$, three real roots and a pair of conjugates, with group $S_5$. Middle: $x^5 - 2$, the vertices of a regular pentagon, with the group $F_{20}$ of order 20. Right: $x^5 + x^4 - 4x^3 - 3x^2 + 3x + 1$, five real roots $2\cos(2\pi k/11)$, with the cyclic group of order 5. Only the last two are solvable by radicals.
:::

The pictures do not show which quintics are solvable. The groups do. The first half of the chapter proves two statements of different kinds. The Abel-Ruffini theorem says that the general quintic, whose coefficients are independent indeterminates, has no formula by radicals. It rules out a formula like Cardano's for degree 5 and more. The second statement is about one polynomial with rational coefficients: $x^5 - 4x + 2$ is not solvable by radicals over $\mathbb{Q}$. This keeps the promise of A3 (@sec:solv-galois), which took two facts from this volume.

The second half asks which quintics are solvable. Every transitive subgroup of $S_5$ is conjugate to one of five groups, and the solvable ones are those inside $F_{20}$. Galois turned this into a test on the roots: an irreducible quintic is solvable by radicals exactly when any two of its roots generate its splitting field. The chapter ends with what lies beyond radicals: Bring's form $x^5 + x + a$, the solution of Hermite and Kronecker by modular functions, and Klein's icosahedron.

Throughout the chapter fields have characteristic 0. The roots of a polynomial over $\mathbb{Q}$ are taken in $\mathbb{C}$.

## Goals

After this chapter you can:

- compute the Galois group of the general polynomial of degree $n$, and explain why it is $S_n$;
- state the Abel-Ruffini theorem, and say what it does and does not claim about one polynomial;
- prove that $x^5 - 4x + 2$ and similar quintics have the group $S_5$, counting real roots with the intermediate value theorem, Rolle's theorem or Sturm sequences;
- build an irreducible polynomial of any prime degree $p$ with group $S_p$;
- list the transitive subgroups of $S_5$ and decide which are solvable;
- test a quintic for solvability by Galois's criterion on two roots;
- explain how Bring's form and the icosahedron enter the solution of the quintic by other means.

## Prerequisites

From Chapter 8 you need [[solvable-by-radicals|solvability by radicals]] (@def:kumm-solvable-radicals), [[galois-criterion|Galois's criterion]] (@thm:kumm-criterion) and the group $F_{20}$ of $x^5 - 2$ (@prop:kumm-x5-minus-2). From Chapter 6 you need the [[galois-group-of-polynomial|Galois group of a polynomial]], Artin's theorem (@thm:ftgt-artin), the fundamental theorem (@thm:ftgt-fundamental) and the fact that an irreducible polynomial has a transitive group (@prop:ftgt-transitive). From Chapter 2 you need the [[elementary-symmetric-polynomial|elementary symmetric polynomials]] and the fundamental theorem on [[symmetric-polynomial|symmetric polynomials]] (@thm:splf-symmetric-fundamental). From A3 you need [[transitive-action|transitive actions]] (@def:act-fixed-points), [[transposition|transpositions]] and the fact that they generate $S_n$ (@prop:alt-transpositions-generate), Cauchy's theorem (@thm:act-cauchy), the orbit-stabilizer theorem (@thm:act-orbit-stabilizer) and normalizers of subgroups. From A3 you also need the Sylow theorems (@thm:syl-second, @thm:syl-third), the [[simple-group|simplicity]] of $A_5$ (@thm:alt-a5-simple) and the solvable symmetric groups (@thm:solv-sn). From A4 you need [[eisenstein-criterion|Eisenstein's criterion]] (@thm:irrt-eisenstein). From N1 you need the intermediate value theorem (@thm:intermediate-value) and Rolle's theorem (@thm:rolle).
