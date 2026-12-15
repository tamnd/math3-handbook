---
title: Dividing polynomials
---

The number 91 is divisible by 7, because $91 = 7 \cdot 13$. The number 93 is not divisible by 7: $93 = 7 \cdot 13 + 2$, and 2 is left over. Polynomials behave in the same way. Is the polynomial
$$ p(x) = x^3 - 2x^2 - 5x + 6 $$
divisible by $x - 3$? In other words, is there a polynomial $q(x)$ with $p(x) = (x - 3)\,q(x)$? And if $p(x)$ is not divisible by a polynomial such as $x - 2$, what is left over?

@fig:pdiv-opening gives the answers. It divides $p(x)$ by $x - 3$ and by $x - 2$ in the same way as we divide whole numbers with pen and paper. The first division leaves nothing, and the second leaves $-4$:
$$ p(x) = (x - 3)\left(x^2 + x - 2\right), \qquad p(x) = (x - 2)\left(x^2 - 5\right) - 4. $$

::: figure fig:pdiv-opening {fig=s17-pdiv-opening width=1}
Long division of $p(x) = x^3 - 2x^2 - 5x + 6$. (a) By $x - 3$: the quotient $x^2 + x - 2$ stands on top, and the last line, the remainder, is 0. (b) By $x - 2$: the quotient is $x^2 - 5$ and the remainder is $-4$.
:::

In this chapter we learn this method, the long division of polynomials, and we prove that it always gives one quotient and one remainder. For a divisor $x - a$, a short form needs only the coefficients. Then we write a fraction of polynomials as a polynomial plus a proper fraction. At the end we find the greatest common divisor of two polynomials and their common roots.

::: note {for=teachers}
The chapter moves division with remainder from whole numbers to polynomials in one letter. The main result is the division theorem (@thm:pdiv-division): the quotient and the remainder exist and are unique. The existence comes from the long division of Section 1, and the uniqueness from the facts about degrees of S15, Chapter 3. Section 3 links synthetic division to the scheme of Horner and prepares Chapter 8. Section 4 prepares the slant asymptotes of Chapter 11. The usual errors are in @pit:pdiv-zero-terms and @pit:pdiv-synthetic-sign.
:::

## Goals

After this chapter you can:

1. divide a polynomial by another polynomial with long division, and check the result by multiplication;
2. state the division theorem, and prove that the quotient and the remainder are unique;
3. divide by $x - a$ with synthetic division, and explain why it gives the same numbers as long division;
4. write a fraction of polynomials as a polynomial plus a proper fraction, and use this form for large values of $x$;
5. find the greatest common divisor of two polynomials with the Euclidean algorithm, and use it to find their common roots.

## What you need

You need the language of S15, Chapter 3: [[polynomial|polynomials]] in standard form, the [[polynomial-degree|degree]] and the [[leading-coefficient|leading coefficient]], and the products of polynomials. Two facts from there carry the proofs of this chapter: the degree of a sum is at most the larger degree (@prop:poly-degree-sum), and the degree of a product is the sum of the degrees (@prop:poly-degree-product). Section 3 uses the scheme of Horner (@ex:poly-value). You also need the [[root-of-polynomial|roots]] of a polynomial from S15, Chapter 6, and the division with remainder and the greatest common divisor of whole numbers.
