---
title: Notes
---

## History

The greatest common factor of Section 1 has an old ancestor. Book VII of the Elements of Euclid, about 300 BC, finds the greatest common measure of two whole numbers. Subtract the smaller number from the larger again and again, until the two numbers are equal [@heath1921v1]. This is the Euclidean algorithm. With division in the place of repeated subtraction, it is still the standard way to find the greatest common divisor of two large numbers.

The factoring of polynomials needed letters for numbers, and it came only with the algebra of Viète and Harriot around 1600, which Chapter 6 describes. Before that, al-Khwarizmi and his followers solved quadratic problems with pictures of squares and rectangles [@oconnor1999a], close to the tiles of this chapter.

The factoring of large numbers has a long history of its own. Pierre de Fermat, a lawyer in Toulouse who did mathematics in his free time [@oconnor2002f], devised a new method to factor large numbers, and he showed it on $2027651281 = 44021 \cdot 46061$ [@oconnor2018p]. The two factors are close to each other, and that is the case where the method of @exr:fac-fermat is fast. Fermat also guessed that the numbers $2^{n} + 1$ are prime whenever $n$ is a power of 2. They are prime for $n = 1, 2, 4, 8$ and $16$. But Leonhard Euler showed later that $2^{32} + 1 = 4294967297$ has the factor 641 [@oconnor2018p].

Today the difficulty of factoring is useful. In 1978 Rivest, Shamir and Adleman described a code in which a number that everybody may see is the product of two large primes [@rivest1978]. To multiply the primes is fast. The code is safe only because nobody knows a fast method to find the primes again from the product.

## Where it goes

Chapter 6 uses the factored form to solve equations: $(x + 2)(x + 3) = 0$ exactly when $x = -2$ or $x = -3$. For trinomials that do not factor with whole numbers, Chapter 7 completes the square, and Chapter 8 gives the formula for the roots and the test for factoring with the discriminant $b^2 - 4ac$.

The rule of the sum and the product returns in Chapter 11 as Vieta's formulas: the roots $r$ and $s$ of $x^2 + bx + c = 0$ have the sum $-b$ and the product $c$. In S17 polynomials of higher degree are divided by $x - r$, and the factor theorem says when $x - r$ is a factor.

## Other books

Gelfand and Shen [@gelfand1993] give many factoring problems, such as @exr:fac-hidden-square, where a term is added and subtracted to make a square. Rusczyk [@rusczyk2007] treats the sum and the product of the numbers in a trinomial in detail, with problems like @exr:fac-which-b. Jacobs [@jacobs1979] factors trinomials with rectangles of area, as in the opening. The Japanese book for grade 9 [@kodaira1992b] factors with the special products and with a new letter for a bracket, as in @exr:fac-substitution.
