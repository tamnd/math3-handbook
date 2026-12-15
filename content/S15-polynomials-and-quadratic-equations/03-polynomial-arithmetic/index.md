---
title: Adding and multiplying polynomials
---

Take a sheet of card 30 cm long and 20 cm wide. Cut a square of side $x$ cm from each corner, and fold up the four flaps to make an open box (@fig:poly-opening). The base of the box is $30 - 2x$ cm long and $20 - 2x$ cm wide, and the box is $x$ cm high. So its volume in cm³ is
$$ V = x(30 - 2x)(20 - 2x). $$
For $x = 1$ the volume is $1 \cdot 28 \cdot 18 = 504$ cm³, and for $x = 5$ it is $5 \cdot 20 \cdot 10 = 1000$ cm³. Which cut gives the largest box?

::: figure fig:poly-opening {fig=s15-poly-opening width=1}
(a) A sheet of 30 cm by 20 cm with a square of side $x$ cut from each corner. The dashed lines are the folds. (b) The open box: its base is $30 - 2x$ by $20 - 2x$, and its height is $x$.
:::

The formula for $V$ is a product of three factors. If we multiply them out, we get
$$ V = 4x^3 - 100x^2 + 600x. $$
This is a polynomial: a sum of terms, each a number times a power of $x$. Polynomials are the main objects of this book. In this chapter we name their parts, and we learn to add, subtract and multiply them. We also see that a polynomial behaves like a whole number written in base ten.

::: note {for=teachers}
The chapter turns the algebra of S11 into a theory of polynomials in one letter. Students know how to collect like terms and expand a bracket; here the new ideas are the degree, the leading coefficient and the standard form, and two facts about the degree (@prop:poly-degree-sum and @prop:poly-degree-product). These facts come back in Chapter 6, where they show that a quadratic equation has at most two roots. Section 5 links polynomials to place value; it is also a source of quick checks of an expansion. The usual errors are a lost minus sign in a subtraction (@pit:poly-subtract), a missing term in a product (@pit:poly-missing-term), and the belief that a check with one value of $x$ proves an expansion (@pit:poly-one-value).
:::

## Goals

After this chapter you can:

1. tell whether an expression is a monomial or a polynomial, and find its degree, its coefficients and its leading coefficient;
2. write a polynomial in standard form, and find its value for a given number;
3. add and subtract polynomials, and say what happens to the degree;
4. multiply polynomials with the grid method, and prove that the degree of a product is the sum of the degrees;
5. link a polynomial at $x = 10$ to a number in base ten, and check an expansion with values of $x$.

## What you need

You need the laws of exponents for whole exponents from Chapter 1, in particular $x^m x^n = x^{m+n}$. From the algebra of S11 you need terms, coefficients and like terms, the distributive law, and the expansion of a bracket. You also need to substitute a number for a letter and find the value of an expression.
