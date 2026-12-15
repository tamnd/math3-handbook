---
title: "Pascal's triangle"
---

Write the number 1 at the top. Below it, write rows of numbers. Each row starts and ends with 1, and each other number is the sum of the two numbers above it. Which numbers appear in the rows?

::: figure fig:pas-opening {fig=s21-pas-opening width=0.75}
Rows 0 to 7 of the triangle. The two numbers 10 in row 5 give the number $10 + 10 = 20$ in row 6.
:::

@fig:pas-opening shows the first eight rows. Row 5 is $1, 5, 10, 10, 5, 1$. These are the numbers $\binom{5}{0}, \binom{5}{1}, \dots, \binom{5}{5}$ of Chapter 3, and each other row also gives the binomial coefficients. This chapter proves this fact, and uses the triangle to count paths on a grid and to find sums of binomial coefficients.

::: note {for=teachers}
@sec:pas-rows defines the triangle by the binomial coefficients and reads the facts of Chapter 3 in its rows. @sec:pas-rule proves Pascal's rule in two ways. The proof by counting sorts the selections by whether they contain one fixed object. The proof by algebra adds two fractions. Then the triangle of sums is the triangle of binomial coefficients. In @sec:pas-paths a path on a grid matches a string of right and up steps, so the number of paths is a binomial coefficient. @sec:pas-patterns proves the hockey stick identity. Let students build the rows by hand to row 10 before they use a calculator.
:::

## Goals

After this chapter you can:

1. write the rows of Pascal's triangle by additions, and read binomial coefficients in them;
2. prove Pascal's rule by counting and by algebra;
3. count the paths on a grid that go only right and up;
4. find sums along a diagonal of the triangle with the hockey stick identity.

## What you need

From Chapter 3 you need the [[binomial-coefficient-school|binomial coefficients]] and their formula (@thm:cmb-formula), the symmetry $\binom{n}{k} = \binom{n}{n - k}$ (@thm:cmb-symmetry) and the row sums (@cor:cmb-sum). From Chapter 2 you need the words with repeated letters (@thm:pmn-repeats). Two proofs use induction, as in S20.
