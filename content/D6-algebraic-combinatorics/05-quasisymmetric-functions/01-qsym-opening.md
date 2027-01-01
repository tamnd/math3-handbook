---
title: A corner with three cells
---

Fill the three cells of the shape $(2, 1)$ with integers $\ge 0$. Call the entries $a$ and $b$ in the first row and $c$ in the second row. We ask that the entries increase weakly along the row and down the column, so $a \le b$ and $a \le c$. There is no condition between $b$ and $c$. How many such fillings have the sum $a + b + c = n$?

A short list answers the question for small $n$. For $n = 1$ there are two fillings, with $b = 1$ or with $c = 1$ and the other entries $0$. For $n = 2$ there are three: $b = 2$, or $c = 2$, or $b = c = 1$. Our program counted the fillings for $n = 0, 1, \dots, 6$ and found

$$ 1, \; 2, \; 3, \; 5, \; 7, \; 9, \; 12 . $$

A change of variables gives all the numbers at once. Put $b = a + u$ and $c = a + v$. Then $a, u, v$ are three free integers $\ge 0$, and the sum is $3a + u + v$. So the generating function is

$$ \sum_{n \ge 0} (\text{number of fillings with the sum } n) \, q^n = \frac{1}{(1 - q)^2 (1 - q^3)} , $$ {#eq:qsym-opening-first}

with one factor for each of $u$, $v$ and $a$. The first coefficients are the seven numbers above.

Now split the fillings in a second way. @fig:qsym-corner draws each filling as the lattice point $(b - a, c - a) = (u, v)$, with $a$ as a third coordinate that is not drawn. The diagonal $b = c$ cuts the quadrant into two parts.

::: figure fig:qsym-corner {fig=d6-qsym-corner width=0.97}
Left: the shape $(2, 1)$ with the entries $a, b$ in the first row and $c$ in the second row. Right: the points $(b - a, c - a)$ with coordinates from $0$ to $4$. The dashed line is $b = c$. Filled dots have $b \le c$, and hollow dots have $c < b$.
:::

1. The fillings with $b \le c$ form the chain $a \le b \le c$. Put $b = a + u$ and $c = b + w$. The sum is $3a + 2u + w$, so these fillings have the generating function $1/((1 - q)(1 - q^2)(1 - q^3))$.
2. The fillings with $c < b$ form the chain $a \le c < b$. Put $c = a + v$ and $b = c + 1 + w$. The sum is $3a + 2v + w + 1$, so the generating function is $q/((1 - q)(1 - q^2)(1 - q^3))$.

The factor $q$ comes from the one strict step $c < b$. The sum of the two parts is

$$ \frac{1 + q}{(1 - q)(1 - q^2)(1 - q^3)} , $$ {#eq:qsym-opening-second}

and this is @eq:qsym-opening-first again, since $1 - q^2 = (1 - q)(1 + q)$. Our program also counted the two parts for $n \le 6$. It found $1, 1, 2, 3, 4, 5, 7$ for $b \le c$ and $0, 1, 1, 2, 3, 4, 5$ for $c < b$.

The second form says more than the first. Its denominator is the same for every way to order three cells. Its numerator has one term for each order in which the entries can be read: first $a$, then $b$, then $c$, or first $a$, then $c$, then $b$. The exponent of each term counts the strict steps, weighted by their place in the chain. This chapter shows that the same thing happens for every finite poset, and that it needs more variables than $q$.

## The plan of the chapter

Replace $q^n$ by the product $x_a x_b x_c$ of one variable for each entry. The sum over the fillings is then a series in $x_1, x_2, \dots$ that is not symmetric but has a weaker property. Such series are the quasisymmetric functions.

- @sec:qsym-ring defines the ring $\operatorname{QSym}$ of quasisymmetric functions and its two bases $M_\alpha$ and $F_\alpha$, and it multiplies the $M_\alpha$.
- @sec:qsym-p-partitions defines P-partitions and proves the fundamental lemma: each P-partition belongs to exactly one linear order of the poset.
- @sec:qsym-shuffle multiplies the $F_\alpha$ by shuffles of words.
- @sec:qsym-schur writes each skew Schur function as a sum of $F_\alpha$ over the standard tableaux.
- @sec:qsym-major-index puts $x_i = q^{i-1}$ and finds the major index of standard tableaux with the hooks of Chapter 4.
- @sec:qsym-ribbons studies the Schur functions of ribbon shapes, and @sec:qsym-chromatic the symmetric function that counts the proper colorings of a graph.

The package `examples/D6/quasi` computes in the basis $M_\alpha$. It counts P-partitions, standard tableaux and colorings directly, and its tests compare the counts with the formulas of the chapter.

::: check chk:qsym-opening
1. List the five fillings with the sum $3$, and say for each one if $b \le c$ or $c < b$.
2. Expand @eq:qsym-opening-second to the term $q^4$ and compare with the list of seven numbers.
3. Fill the shape $(1, 1, 1)$ with integers $\ge 0$ that increase weakly down the column. What is the generating function by the sum?
:::
