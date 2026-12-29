---
title: Three questions to a table
---

Somebody gives you a table with $2^{100}$ entries, each $1$ or $-1$, and says that it is the table of a parity $\chi_S$ on $100$ bits. The table has about $1.27 \cdot 10^{30}$ entries, so you cannot read all of them. You may read three. Which three entries do you read, and what can you conclude?

A parity has one property that is easy to check. For all points $x$ and $y$ of the cube, $\chi_S(xy) = \chi_S(x) \chi_S(y)$, where $xy$ is the product of the coordinates, $(xy)_i = x_i y_i$. So a parity satisfies

$$ \chi_S(x) \, \chi_S(y) \, \chi_S(xy) = \chi_S(x)^2 \, \chi_S(y)^2 = 1 . $$

Here is a test. Choose $x$ and $y$ at random, read $f(x)$, $f(y)$ and $f(xy)$, and accept when their product is $1$. @fig:tlrn-three-points shows three such points on the cube of dimension $3$. A parity passes this test for every choice of $x$ and $y$. Conversely, @prop:wcub-homomorphisms says that a function that satisfies the identity for all pairs is a parity.

The test reads three entries, not all $2^{100}$, so it cannot prove that the table is a parity. A table that is a parity except at one entry $e$ fails only when one of $x$, $y$, $xy$ is $e$, so it passes with probability at least $1 - 3 \cdot 2^{-100}$. The right question is weaker: if the test accepts with probability $0.99$, is $f$ close to a parity? @sec:tlrn-blr answers yes, at distance at most $0.01$, with a short Fourier argument. The answer does not depend on the number of bits.

Here is a second question of the same kind. A function $f$ on $10$ bits is increasing: a change of a coordinate from $1$ to $-1$ never changes the value from $-1$ to $1$. You do not see a table. You see $200$ random points $x$, chosen independently and uniformly, each with the value $f(x)$. Then you get a new random point, and you must guess the value there. There are $1024$ points, so the $200$ examples show at most a fifth of the table.

For a function chosen uniformly among all functions, nothing helps: at a point that is not among the examples, the value is independent of the examples, and every guess is wrong with probability $\frac{1}{2}$. For an increasing function the examples carry information. Most of its Fourier weight lies on small sets (@sec:tlrn-classes), and the examples estimate the coefficients of these sets. In @sec:tlrn-low-degree we estimate the $11$ coefficients of degree at most $1$ from the $200$ examples. The sign of the estimated expansion is wrong at $68$ of the $1024$ points of our example, an error of about $6.6$ percent.

The two questions have a common theme. A test computes a mean of products of values, and that mean is a sum over the Fourier coefficients. A learning algorithm computes means of $f(x) \chi_S(x)$ over the examples, and these means estimate the coefficients. For learning we also need a bound on the error of a mean of random signs, and Hoeffding's inequality (@thm:hoeffding) gives it.

The chapter has three parts. @sec:tlrn-blr to @sec:tlrn-dictators are about tests: the parity test, self-correction and tests for dictators. @sec:tlrn-concentration to @sec:tlrn-classes are about learning from random examples when the weight lies on low degrees. @sec:tlrn-goldreich-levin and @sec:tlrn-one-norm allow queries: the learner may ask for $f$ at points of its choice. With queries we can find the large coefficients at any degree, and we can learn decision trees.

::: check chk:tlrn-opening

1. Let $x = (1, -1, -1)$ and $y = (-1, -1, 1)$. Compute $xy$, and check that $\chi_{\{1, 2\}}$ passes the test at this pair.
2. Show that $f = -\chi_S$ fails the test for every pair $x, y$.
3. How many entries does a table of a function on $100$ bits have, to two digits? How many does the test read?
:::
