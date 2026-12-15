---
title: "Sign charts: solving inequalities"
---

For which numbers $x$ is
$$ x^3 - 2x^2 - 5x + 6 > 0? $$
We can test some numbers. At $x = 0$ the value is 6, at $x = 2$ it is $-4$, and at $x = 4$ it is 18. But a few tests do not tell us what happens between the test points. The way out is to factor. By the factor theorem of Chapter 8,
$$ x^3 - 2x^2 - 5x + 6 = (x + 2)(x - 1)(x - 3). $$
Each factor changes its sign at one point only. So the three points $-2$, 1 and 3 cut the number line into four intervals, and on each interval the sign of the product cannot change. The answer is $-2 < x < 1$ or $x > 3$, as in @fig:sgn-opening.

::: figure fig:sgn-opening {fig=s17-sgn-opening width=0.8}
The graph of $y = x^3 - 2x^2 - 5x + 6 = (x + 2)(x - 1)(x - 3)$. The parts of the graph above the $x$-axis are in the first colour, and the parts below it are grey. The thick segments on the $x$-axis show the solution $-2 < x < 1$ or $x > 3$ of the inequality.
:::

This chapter turns the idea into a method, the sign chart. The method works for inequalities with polynomials and with fractions. With some care, it also works for inequalities with absolute values and with square roots. At the end of the chapter we use it to find natural domains and to compare two graphs. We also find the largest box that we can fold from a sheet of card, without a graph and without calculus.

::: note {for=teachers}
The chapter has one central result, @thm:sgn-constant: a product of linear factors keeps its sign between consecutive roots. Section 1 proves it from the sign rule for products (@prop:sgn-product) and builds the sign chart. Section 2 adds powers of factors (@thm:sgn-multiplicity) and quadratic factors with no root (@prop:sgn-no-root). Section 3 reduces a quotient to a product (@prop:sgn-quotient). Section 4 studies when squaring keeps the solutions (@prop:sgn-square, @prop:sgn-sqrt). Section 5 has applications, with a proof of the largest volume of a box. The usual errors are a factor of the form $r - x$ (@pit:sgn-reversed-factor), a lost isolated solution (@pit:sgn-lost-point), a multiplication by an expression of unknown sign (@pit:sgn-multiply), and squaring a side that can be negative (@pit:sgn-squaring). Chapters 10 and 11 are not needed: this chapter proves all the facts on signs that it uses.
:::

## Goals

After this chapter you can:

1. find the sign of a product or a quotient from the signs of its factors, and prove that a product of linear factors keeps its sign between its roots;
2. make a sign chart and read the solutions of an inequality from it;
3. solve polynomial inequalities, with repeated roots and with quadratic factors that have no root;
4. solve rational inequalities without multiplying by an expression of unknown sign;
5. solve inequalities with absolute values and square roots, by cases or by squaring when both sides are not negative;
6. use sign charts to find natural domains, to compare graphs, and to answer questions on boxes and fences.

## What you need

You need [[inequality|inequalities]] from S11 and the moves that keep or turn the order (@prop:ine-moves). You need [[interval-of-numbers|intervals]] and their notation (@def:dom-interval), and the [[natural-domain|natural domain]] of a formula (@def:dom-natural), from Chapter 1. Chapter 1 also found the sign of $(x - a)(x - b)$ (@prop:dom-two-factors); this chapter does the same for any count of factors. You need the factor theorem (@thm:rft-factor) and the rational root theorem (@thm:rrt-rational-root) to factor a polynomial. From S15 you need the [[discriminant]] and the fact that a quadratic with a negative discriminant has the sign of its leading coefficient (@prop:par-sign). From Chapter 4 you need the [[absolute-value-function|absolute value]] (@prop:abs-cases, @prop:abs-basic).

Chapter 10 shows how a graph of a polynomial crosses or touches the $x$-axis at a root (@thm:pgr-cross-touch), and it makes the first sign charts of polynomials (@thm:pgr-sign-between). Chapter 11 draws the graphs of quotients of polynomials. The two chapters give pictures for many results of this chapter, but the proofs here do not use them.
