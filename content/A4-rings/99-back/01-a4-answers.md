---
title: Answers to the test
---

## Are you ready?

These are the answers to @sec:a4-are-you-ready at the start of the book. After each answer, the brackets name the section of A3, A2 or F1 that teaches the skill. If you missed a question, read that section, and then do the question again.

1. $\varphi(m + n)$ is the class of $4m + 4n$, which is the sum of the classes of $4m$ and $4n$, so $\varphi$ is a homomorphism. The class of $4n$ is $0$ exactly when 12 divides $4n$, that is, when 3 divides $n$. So the kernel is $3\mathbb{Z}$. The image is $\{0, 4, 8\}$. (A3, Section 3.1.)
2. The cosets are $\{0, 4, 8\}$, $\{1, 5, 9\}$, $\{2, 6, 10\}$ and $\{3, 7, 11\}$. The quotient group has four elements, and the coset of $1$ generates it, so it is cyclic of order 4, isomorphic to $\mathbb{Z}/4$. (A3, Section 3.4.)
3. The determinant $\det : \mathrm{GL}_2(\mathbb{R}) \to \mathbb{R}^\times$ is a homomorphism, since $\det(AB) = \det A \det B$. It is onto: the matrix with diagonal entries $t$ and $1$ has determinant $t$. Its kernel is $\mathrm{SL}_2(\mathbb{R})$. The first isomorphism theorem gives $\mathrm{GL}_2(\mathbb{R})/\mathrm{SL}_2(\mathbb{R}) \cong \mathbb{R}^\times$. (A3, Section 3.5.)
4. $U(15) = \{1, 2, 4, 7, 8, 11, 13, 14\}$. The element 1 has order 1. The elements 4, 11 and 14 have order 2, since $4^2 = 16$, $11^2 = 121$ and $14^2 = 196$ are $1$ modulo 15. The elements 2, 7, 8 and 13 have order 4: for example $2^2 = 4$ and $2^4 = 16 \equiv 1$. (A3, Sections 1.3 and 1.6.)
5. $72 = 2^3 \cdot 3^2$. There are three abelian groups of order 8 and two of order 9, so there are six groups: $\mathbb{Z}/72$, $\mathbb{Z}/2 \times \mathbb{Z}/36$, $\mathbb{Z}/2 \times \mathbb{Z}/2 \times \mathbb{Z}/18$, $\mathbb{Z}/3 \times \mathbb{Z}/24$, $\mathbb{Z}/6 \times \mathbb{Z}/12$ and $\mathbb{Z}/2 \times \mathbb{Z}/6 \times \mathbb{Z}/6$. (A3, Sections 8.4 and 8.5.)
6. The gcd of the entries is 2, and $\det A = 16 - 24 = -8$. So the Smith form is the diagonal matrix with entries 2 and 4, since $2 \cdot 4 = 8$. The group is $\mathbb{Z}/2 \times \mathbb{Z}/4$, of order 8. (A3, Sections 8.3 and 8.4.)
7. $3 \cdot 5 = 15 = 2 \cdot 7 + 1$, so the inverse of 3 is 5. In $\mathbb{Z}/6$, $2 \cdot 3 = 0$. If $2b = 1$ for some $b$, then $3 = 3 \cdot 2b = 0 \cdot b = 0$, which is false. So 2 has no inverse, and $\mathbb{Z}/6$ is not a field. (A2, Section 1.1.)
8. The cosets are the lines parallel to $W$, the lines $y = x + c$. The map $(x, y) \mapsto y - x$ is linear and onto $\mathbb{R}$, and its kernel is $W$. The first isomorphism theorem gives $\mathbb{R}^2/W \cong \mathbb{R}$, so the quotient space has dimension 1. (A2, Sections 2.2 and 2.3.)
9. $x^4 + 1 = (x^2 - x)(x^2 + x + 1) + (x + 1)$, so the quotient is $x^2 - x$ and the remainder is $x + 1$. Next, $x^3 - 1 = x(x^2 - 1) + (x - 1)$ and $x^2 - 1 = (x + 1)(x - 1)$, so $d = x - 1$. The first step gives $x - 1 = (x^3 - 1) \cdot 1 + (x^2 - 1) \cdot (-x)$, so $u = 1$ and $v = -x$. (A2, Section 5.1.)
10. $A - xI$ is upper triangular with diagonal entries $2 - x$, so the characteristic polynomial is $(x - 2)^3$. The matrix $N = A - 2I$ is not zero, and $N^2 = 0$. So the minimal polynomial is $(x - 2)^2$. (A2, Sections 5.3 and 5.4.)
11. The invariant factors are $x - 2$ and $(x - 2)^2 = x^2 - 4x + 4$. Their product is the characteristic polynomial, and the last one is the minimal polynomial. The rational canonical form has the blocks $[2]$ and $\begin{bmatrix} 0 & -4 \\ 1 & 4 \end{bmatrix}$ on the diagonal. The Jordan form has one block of size 2 and one block of size 1, both for the eigenvalue 2. (A2, Sections 6.4, 7.4 and 7.5.)
12. $391 = 1 \cdot 299 + 92$, $299 = 3 \cdot 92 + 23$ and $92 = 4 \cdot 23$, so $d = 23$. Back substitution gives $23 = 299 - 3 \cdot 92 = 299 - 3(391 - 299) = 4 \cdot 299 - 3 \cdot 391$. So $u = -3$ and $v = 4$. (F1, Sections 8.4 and 8.5.)
13. $p$ divides $a \cdot a$, so by Euclid's lemma $p$ divides $a$ or $p$ divides $a$. In both cases $p$ divides $a$. (F1, Section 9.1.)
14. The first two congruences give $x \equiv 5 \pmod{12}$. Then $5 + 12k \equiv 3 \pmod 5$ gives $2k \equiv 3$, so $k \equiv 4 \pmod 5$ and $x = 53$. By the Chinese remainder theorem, the solutions are the integers $x \equiv 53 \pmod{60}$. (F1, Section 9.6.)
15. $ab = ba$, so $\sim$ is reflexive. If $ad = bc$, then $cb = da$, so $\sim$ is symmetric. Let $ad = bc$ and $cf = de$. Then $adf = bcf = bde$, so $d(af - be) = 0$. Since $d \ne 0$, $af = be$, and $\sim$ is transitive. (F1, Section 6.3.)
