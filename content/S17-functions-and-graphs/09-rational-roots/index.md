---
title: Which fractions can be roots?
---

Solve the equation
$$ 2x^3 + 3x^2 - 8x + 3 = 0. $$
The factor theorem of Chapter 8 tells us what to do after we find one root: divide by $x - a$ and continue with a quadratic. But where is the first root? We cannot test every number. In this chapter we prove that a fraction $\frac{p}{q}$ in lowest terms can be a root only if $p$ divides the constant term 3 and $q$ divides the leading coefficient 2. So the only fractions to test are $\pm 1$, $\pm 3$, $\pm \frac{1}{2}$ and $\pm \frac{3}{2}$. Eight tests find the three roots $-3$, $\frac{1}{2}$ and 1, as in @fig:rrt-opening.

::: figure fig:rrt-opening {fig=s17-rrt-opening width=0.8}
The graph of $y = 2x^3 + 3x^2 - 8x + 3$. Only eight fractions can be roots, and they are marked on the $x$-axis. The graph crosses the axis at three of them, $-3$, $\frac{1}{2}$ and 1, which are filled.
:::

The same test also tells us when there is no rational root at all. Then the roots are irrational, and we get a new way to prove that numbers such as $\sqrt{2}$, $\sqrt[3]{5}$ and $\sqrt{2} + \sqrt{3}$ are irrational. At the end of the chapter we look at cubic equations whose roots are not rational. For some of these, a formula from the sixteenth century gives a root with cube roots and square roots.

::: note {for=teachers}
The chapter has one main result, the rational root theorem (@thm:rrt-rational-root). Section 1 proves the case of integer roots, and Section 2 proves the full theorem from a lemma on coprime numbers (@lem:rrt-coprime). Section 3 turns the theorem into a search with the factor theorem and synthetic division. Section 4 uses the theorem to prove irrationality (@thm:rrt-roots). Section 5 is an outlook: it derives the formula of Cardano for a depressed cubic (@thm:rrt-cardano) and shows where it fails to give a rational root in a visible form. The usual errors are forgetting the negative candidates (@pit:rrt-negative), taking a candidate for a root (@pit:rrt-candidates-not-roots), and stopping the search after one root (@pit:rrt-repeated).
:::

## Goals

After this chapter you can:

1. list the integers and the fractions that can be roots of a polynomial with integer coefficients;
2. state and prove the rational root theorem, and explain why a monic polynomial with integer coefficients has no roots that are fractions but not integers;
3. find all rational roots of a polynomial and factor it with the factor theorem and synthetic division;
4. prove that a number such as $\sqrt[m]{n}$ or $\sqrt{2} + \sqrt{3}$ is irrational, by a polynomial that has it as a root;
5. change a cubic equation into a depressed cubic, and solve some depressed cubics with the formula of Cardano.

## What you need

You need the [[root-of-polynomial|roots]] of a polynomial and the factor theorem of Chapter 8 (@thm:rft-factor), with synthetic division of Chapter 7 (@thm:pdiv-synthetic) and the [[monic-polynomial|monic]] polynomials. From S10 you need divisibility, coprime numbers and the fact on a prime that divides a product (@prop:prm-euclid). You need rational and irrational numbers, and a fraction in lowest terms (@prop:gcl-simplest). F1 proves that $\sqrt{2}$ is irrational (@thm:no-rational-square-two); in this chapter we get that fact again by a general method.
