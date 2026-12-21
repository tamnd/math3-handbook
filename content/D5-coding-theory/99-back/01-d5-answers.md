---
title: Answers to the test
---

## Are you ready?

These are the answers to @sec:d5-are-you-ready at the start of the book. After each answer, the brackets name the section of A1, A2, A4, A5, D1 or D2 that teaches the skill. If you missed a question, read that section, and then do the question again.

1. The sum of the first two rows is 1011100, which is the third row. The first two rows are different and not zero, so over $\mathbb{F}_2$ they are linearly independent. The rank is 2. (A1, Section 2.3.)
2. The matrix has 7 columns and rank 2, so its null space has dimension $7 - 2 = 5$. A space of dimension 5 over $\mathbb{F}_2$ has $2^5 = 32$ vectors. (A1, Sections 6.3 and 4.7.)
3. Both words have a 1 in positions 2, 4 and 7. So the sum of the products is 3, which is 1 modulo 2. (A1, Section 4.7.)
4. The functionals that are zero on $U$ form the annihilator of $U$, which has dimension $7 - 3 = 4$. So there are $2^4 = 16$ of them. (A2, Section 3.4.)
5. The quotient is $x^4 + x^2 + x + 1$ and the remainder is 0. Check: $(x^3 + x + 1)(x^4 + x^2 + x + 1) = x^7 + 1$, since every other power of $x$ appears twice. Over $\mathbb{F}_2$, $x^7 + 1 = x^7 - 1$. (A4, Section 5.2.)
6. The first division is $a = (x + 1)b + (x^2 + x)$. The second is $b = (x + 1)(x^2 + x) + (x + 1)$. The third is $x^2 + x = x(x + 1)$ with remainder 0. So the greatest common divisor is $x + 1$. Going back, $x + 1 = b + (x + 1)(x^2 + x)$ and $x^2 + x = a + (x + 1)b$. So $x + 1 = (x + 1)a + (1 + (x + 1)^2)b = (x + 1)a + x^2 b$. (A4, Section 4.3.)
7. Over $\mathbb{F}_2$, $x^3 - 1 = (x + 1)(x^2 + x + 1)$, and the two factors are irreducible and different. So the ring is isomorphic to $\mathbb{F}_2 \times \mathbb{F}_4$. In a field, $e^2 = e$ holds only for 0 and 1, so there are $2 \cdot 2 = 4$ such elements in the product. In the ring they are $0$, $1$, $x^2 + x$ and $x^2 + x + 1$. A pair is a unit when both entries are nonzero, so there are $1 \cdot 3 = 3$ units: $1$, $x$ and $x^2$. (A4, Section 7.2.)
8. A polynomial of degree 3 that is a product of two polynomials of smaller degree has a factor of degree 1, and so a root. The values of $x^3 + x + 1$ at 0 and 1 are both 1, so it has no root and is irreducible. In degree 4 this test is not enough: $x^4 + x^2 + 1 = (x^2 + x + 1)^2$ has no root but is not irreducible. (A4, Section 6.1.)
9. The group $\mathbb{F}_{16}^\times$ is cyclic with 15 elements, so $g$ has order 15. The powers $g^k$ with $k$ coprime to 15 are the generators, and there are $\varphi(15) = 8$ of them. The order of $g^6$ is $15/\gcd(15, 6) = 5$. (A5, Section 5.3.)
10. The field $\mathbb{F}_{64}$ has $2^6$ elements, and it has one subfield with $2^d$ elements for each divisor $d$ of 6. The subfields are $\mathbb{F}_2$, $\mathbb{F}_4$, $\mathbb{F}_8$ and $\mathbb{F}_{64}$. Note that $\mathbb{F}_{16}$ and $\mathbb{F}_{32}$ are not among them. (A5, Section 5.4.)
11. In characteristic 3, $(a + bi)^3 = a^3 + b^3 i^3 = a + b i^3$, since $a^3 = a$ and $b^3 = b$ in $\mathbb{F}_3$. Here $i^3 = -i$, so $a + bi$ goes to $a - bi$. The map fixes $a + bi$ when $b = -b$, that is, when $b = 0$. The fixed elements are those of $\mathbb{F}_3$. (A5, Section 5.5.)
12. The two words differ in two positions, and each edge changes one position, so the distance is 2. The first step changes position 1 or position 2, so there are 2 shortest paths, through 100 and through 010. The largest distance is 3, for example from 000 to 111. (D1, Sections 9.4 and 10.3.)
13. Each edge has one left end, so there are $12 \cdot 3 = 36$ edges. Each edge also has one right end, so there are $36/4 = 9$ right vertices. (D1, Section 9.4.)
14. Choose two linearly independent vectors in order: $15$ choices for the first and $16 - 2 = 14$ for the second. Each subspace of dimension 2 has $3 \cdot 2 = 6$ such ordered bases. So there are $15 \cdot 14/6 = 35$ subspaces. This is the Gaussian binomial $\binom{4}{2}_q$ at $q = 2$. (D2, Section 4.4.)
15. There are $(2^4 - 2^2)/4 = 3$ of them: $x^4 + x + 1$, $x^4 + x^3 + 1$ and $x^4 + x^3 + x^2 + x + 1$. To check the list, note that a polynomial with no root has constant term 1 and an odd number of terms. Four polynomials of degree 4 have both properties, and the fourth is $(x^2 + x + 1)^2 = x^4 + x^2 + 1$. (D2, Section 9.6, and A4, Section 6.4.)
