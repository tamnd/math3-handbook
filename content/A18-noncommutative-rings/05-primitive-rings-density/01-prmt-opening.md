---
title: Operators with prescribed values
---

We look for a differential operator with given values on $1, x, \dots, x^m$. A triangular system finds it, and the density theorem explains why such operators exist in general.

The [[weyl-algebra|Weyl algebra]] $A_1(\mathbb{Q})$ is the ring of operators $\sum_i p_i(x) \partial^i$ on $\mathbb{Q}[x]$, where $\partial$ is the derivative and $p_i(x)$ acts as multiplication (A6, @def:lmod-weyl-algebra). Here is the question of this section. Given polynomials $g_0, \dots, g_m$, is there an $a \in A_1(\mathbb{Q})$ with
$$ a(x^j) = g_j \qquad \text{for } j = 0, 1, \dots, m \, ? $$ {#eq:prmt-prescribed}

## One and two values

For $m = 0$ the operator $a = g_0$ works: multiplication by $g_0$ sends $1$ to $g_0$. For $m = 1$ we try $a = p_0 + p_1 \partial$. Then $a(1) = p_0$ and $a(x) = p_0 x + p_1$. So $p_0 = g_0$ and $p_1 = g_1 - x g_0$, and
$$ a = g_0 + (g_1 - x g_0) \partial $$
sends $1$ to $g_0$ and $x$ to $g_1$. For example, $1 \mapsto 0$ and $x \mapsto x^2$ give $a = x^2 \partial$.

## Any number of values

For general $m$ we try $a = \sum_{i=0}^{m} p_i \partial^i$. For $i \leq j$ we have $\partial^i x^j = \frac{j!}{(j-i)!} x^{j-i}$, and for $i > j$ we have $\partial^i x^j = 0$. So
$$ a(x^j) = \sum_{i=0}^{j} \frac{j!}{(j-i)!} \, p_i \, x^{j-i} = j! \, p_j + \sum_{i<j} \frac{j!}{(j-i)!} \, p_i \, x^{j-i} . $$
The value $a(x^j)$ contains $p_j$ with the factor $j! \neq 0$, and otherwise only $p_0, \dots, p_{j-1}$. So the system @eq:prmt-prescribed is triangular, and it has exactly one solution:
$$ p_j = \frac{1}{j!} \Bigl( g_j - \sum_{i<j} \frac{j!}{(j-i)!} \, p_i \, x^{j-i} \Bigr) , \qquad j = 0, 1, \dots, m . $$ {#eq:prmt-triangular}
The answer to the question is yes for every list. The same computation shows that an operator of order at most $m$ is fixed by its values on $1, \dots, x^m$. This is the case $n = 1$ of @lem:weya-low-degree. So @eq:prmt-triangular gives the only solution of order at most $m$, and no solution has a smaller order.

::: example ex:prmt-three-values (Three prescribed values)
We look for $a$ with $1 \mapsto x$, $x \mapsto 1$ and $x^2 \mapsto 0$. The formula @eq:prmt-triangular gives $p_0 = x$ and $p_1 = 1 - x \cdot x = 1 - x^2$. For $j = 2$ it gives
$$ p_2 = \tfrac12 \bigl( 0 - p_0 x^2 - 2 p_1 x \bigr) = \tfrac12 \bigl( -x^3 - 2x + 2x^3 \bigr) = \tfrac12 x^3 - x . $$
So $a = x + (1 - x^2) \partial + (\tfrac12 x^3 - x) \partial^2$, the operator of @fig:prmt-opening. As a test, $a(x^2) = x^3 + (1 - x^2) 2x + (\tfrac12 x^3 - x) 2 = 0$.
:::

The function `Prescribe` in `examples/A18/density` solves @eq:prmt-triangular with exact fractions. Its tests check it on $100$ random lists of values, and they check the operator of @ex:prmt-three-values.

## Other inputs

The inputs $1, x, \dots, x^m$ are special. Let $f_1, \dots, f_n$ be any polynomials and $g_1, \dots, g_n$ any values. An operator is $\mathbb{Q}$-linear, so a linear relation among the $f_i$ forces the same relation among the $g_i$. So we ask for $f_1, \dots, f_n$ that are linearly independent over $\mathbb{Q}$. For this module the triangular system still answers: extend the $f_i$ to a basis of the polynomials of degree at most $M$, where $M$ is the largest degree of the $f_i$, and prescribe values on that basis. The density theorem of @sec:prmt-density gives the same kind of answer for every simple module over every ring, where no triangular system is at hand. In @sec:prmt-examples we apply it to $\mathbb{Q}[x]$ and to the free algebra.

::: check chk:prmt-opening

1. Find the operator of order at most $1$ with $1 \mapsto 1$ and $x \mapsto 0$.
2. Why is there no operator $a$ with $a(1) = 1$ and $a(2) = 0$?
3. Find the operator of order at most $2$ with $1 \mapsto 0$, $x \mapsto 0$ and $x^2 \mapsto 1$.
:::
