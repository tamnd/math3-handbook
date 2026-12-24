---
title: Summary
---

- A symmetry of a figure is a map of the plane that keeps distances and maps the figure onto itself. A square has 8 symmetries, an equilateral triangle 6 and a snowflake 12. Two symmetries compose to a symmetry, and the Cayley table lists all products.
- A group is a set with an associative operation that has an identity and inverses (@def:grp-group). The identity and inverses are unique, cancellation holds, $(ab)^{-1} = b^{-1}a^{-1}$, and a product of any number of factors needs no brackets. A group is abelian when $ab = ba$ for all $a$ and $b$.
- The examples include the integers under addition, $\mathbb{Z}/n$ and the group of units $U(n)$ of order $\varphi(n)$. Others are $\mathrm{GL}_n(F)$ with $\mathrm{SL}_n$ and $\mathrm{O}(n)$ inside, the circle group, the roots of unity and the Klein four-group.
- The dihedral group $D_n$ has the $2n$ elements $r^k$ and $r^k s$ (@thm:grp-dihedral-elements), with $r^n = s^2 = e$ and $srs = r^{-1}$. Its elements are matrices in $O(2)$.
- The symmetric group $S_n$ has $n!$ elements. Permutations compose from right to left and are written as products of disjoint cycles. The permutation matrices form a copy of $S_n$ inside $\mathrm{GL}_n$. A program finds all products of a few permutations by @alg:grp-closure.
- The order of $g$ is the smallest $n \geq 1$ with $g^n = e$. Then $g^k = e$ exactly when $n \mid k$, the order of $g^k$ is $n/\gcd(n, k)$, and the order of a permutation is the lcm of its cycle lengths (@alg:grp-order).
- An isomorphism is a bijection with $\varphi(ab) = \varphi(a)\varphi(b)$, a renaming of the table. Isomorphic groups have the same order, are both abelian or both not, and have the same number of elements of each order. $D_3 \cong S_3$ and $U(5) \cong \mathbb{Z}/4$, but $U(8) \not\cong \mathbb{Z}/4$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $e$ | the identity element of a group | @sec:grp-axioms |
| $\lvert G \rvert$ | the order of a group | @sec:grp-axioms |
| $\mathbb{Z}/n$ | the integers modulo $n$ under addition | @sec:grp-examples |
| $U(n)$ | the units modulo $n$ under multiplication, the group of units | @sec:grp-examples |
| $\mathrm{GL}_n(F)$ | the invertible $n$ by $n$ matrices over a field $F$, the general linear group | @sec:grp-examples |
| $\mathrm{SL}_n(F)$ | the $n$ by $n$ matrices of determinant 1 over a field $F$ | @sec:grp-examples |
| $\mathrm{O}(n)$ | the orthogonal $n$ by $n$ real matrices, the orthogonal group | @sec:grp-examples |
| $\mathbb{T}$ | the circle group of the complex numbers of modulus 1 | @sec:grp-examples |
| $V_4$ | the Klein four-group | @sec:grp-examples |
| $D_n$ | the dihedral group of order $2n$, the symmetries of a regular $n$-gon | @sec:grp-dihedral |
| $S_n$ | the symmetric group on $n$ points | @sec:grp-permutations |
| $(a_1\ a_2\ \dots\ a_k)$ | a cycle | @sec:grp-permutations |
| $\operatorname{ord}(g)$ | the order of an element | @sec:grp-order |
| $G \cong H$ | $G$ and $H$ are isomorphic | @sec:grp-isomorphic |
