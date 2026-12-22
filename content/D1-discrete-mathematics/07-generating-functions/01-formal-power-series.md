---
title: Sequences as power series
---

By the binomial theorem (@prop:bin-expansion), the polynomial $(1 + x)^n$ holds the whole row $n$ of Pascal's triangle: the coefficient of $x^k$ is $\binom{n}{k}$. Algebra with the polynomials then gives facts about the numbers. For example, $(1 + x)^m (1 + x)^n = (1 + x)^{m+n}$. The coefficient of $x^k$ on the left collects the products $\binom{m}{j}\binom{n}{k-j}$, and on the right it is $\binom{m+n}{k}$. This is Vandermonde's identity (@thm:vandermonde), with no counting at all. A polynomial has only finitely many coefficients. To hold an infinite sequence we need sums with infinitely many terms.

## Formal power series

::: definition def:formal-power-series (Formal power series)
A **formal power series** is a sequence $(a_0, a_1, a_2, \dots)$ of real numbers, written as
$$ A(x) = \sum_{n \ge 0} a_n x^n = a_0 + a_1 x + a_2 x^2 + \dots . $$
The number $a_n$ is the coefficient of $x^n$ in $A(x)$, and we write it $[x^n] A(x)$. Two formal power series are equal when they have the same coefficient of $x^n$ for each $n \ge 0$.
:::

::: lean def:formal-power-series
:::

The letter $x$ is a symbol that marks the places of the coefficients. It is not a number, and we never put a number in for it in this chapter, except in the Link of Section 7. So the question of convergence does not come up: $\sum_{n \ge 0} n! \, x^n$ is a formal power series as good as any other, although it converges for no $x \ne 0$. A polynomial is a formal power series with finitely many nonzero coefficients. The coefficients may also be complex numbers; all the rules below stay the same. We say "series" for "formal power series" when no confusion is possible.

::: definition def:ordinary-generating-function (Ordinary generating function)
The **ordinary generating function** of a sequence $(a_n)_{n \ge 0}$ is the formal power series $\sum_{n \ge 0} a_n x^n$.
:::

::: lean def:ordinary-generating-function
:::

So a sequence and its generating function are the same object written in two ways. The word "ordinary" separates it from the exponential generating functions of Section 6, and we leave it out when no confusion is possible. Some first examples:

- the sequence $1, 1, 1, \dots$ has the generating function $\sum_{n \ge 0} x^n = 1 + x + x^2 + \dots$;
- the sequence $\binom{n}{0}, \binom{n}{1}, \dots, \binom{n}{n}, 0, 0, \dots$ has the generating function $(1 + x)^n$;
- the sequence $0, 1, 1, 2, 3, 5, 8, \dots$ of the Fibonacci numbers has the generating function $F(x) = \sum_{n \ge 0} F_n x^n$, which Section 3 writes as a fraction;
- the number $a_n$ of words of length $n$ over the alphabet $\{0, 1\}$ with no two 1s next to each other gives $1 + 2x + 3x^2 + 5x^3 + \dots$.

## Sums and products

Series are added and multiplied by numbers term by term: the coefficient of $x^n$ in $A(x) + B(x)$ is $a_n + b_n$, and in $c A(x)$ it is $c a_n$. The product imitates the product of polynomials. To multiply $\sum a_i x^i$ by $\sum b_j x^j$, multiply each term by each term and collect the powers: $a_i x^i \cdot b_j x^j = a_i b_j x^{i+j}$. The terms with $i + j = n$ are finite in number, so the coefficient of $x^n$ is a finite sum.

::: proposition prop:convolution-product (Product as a convolution)
Define the product of $A(x) = \sum a_n x^n$ and $B(x) = \sum b_n x^n$ as the series $A(x) B(x) = \sum c_n x^n$ with
$$ c_n = \sum_{k=0}^{n} a_k b_{n-k} = a_0 b_n + a_1 b_{n-1} + \dots + a_n b_0 . $$ {#eq:gf-convolution}
This product agrees with the product of polynomials, and it is commutative and associative. It distributes over the sum, and the series $1 = 1 + 0x + 0x^2 + \dots$ is its unit.
:::

::: proof
For polynomials the coefficient of $x^n$ in the product is the same sum, with $a_k = 0$ or $b_{n-k} = 0$ for the large indices. The sum @eq:gf-convolution is the sum of $a_i b_j$ over the pairs $(i, j)$ of integers $i, j \ge 0$ with $i + j = n$. This description does not change when we swap $A$ and $B$, so the product is commutative. The coefficient of $x^n$ in $(A(x) B(x)) C(x)$ is
$$ \sum_{k + l = n} \Bigl( \sum_{i + j = k} a_i b_j \Bigr) c_l = \sum_{i + j + l = n} a_i b_j c_l , $$
a sum over the triples $(i, j, l)$ of integers $i, j, l \ge 0$ with $i + j + l = n$. The same computation for $A(x) (B(x) C(x))$ gives the same sum, so the product is associative. The coefficient of $x^n$ in $A(x)(B(x) + C(x))$ is $\sum a_k (b_{n-k} + c_{n-k})$, which is the coefficient in $A(x) B(x) + A(x) C(x)$. Last, the product with $1$ has $c_n = 1 \cdot a_n$.
:::

::: lean prop:convolution-product
:::

A sequence $(c_n)$ made from $(a_n)$ and $(b_n)$ by @eq:gf-convolution is the convolution of the two sequences. @fig:gf-convolution shows where its terms come from. Write the products $a_i b_j$ in a table, with $i$ along the columns and $j$ along the rows. Then $c_n$ is the sum of the table entries on the diagonal $i + j = n$.

::: figure fig:gf-convolution {fig=d1-convolution width=0.85}
The products $a_i b_j$ in a table, with $i$ along the columns and $j$ along the rows. The coefficient $c_n$ of $x^n$ in $A(x) B(x)$ is the sum along the diagonal $i + j = n$; the shaded diagonal gives $c_4$. With $a_i = i + 1$ and $b_j = 1$, the sums are $c_n = 1 + 2 + \dots + (n + 1)$.
:::

Multiplication by $x^m$ shifts a series: $x^m A(x) = \sum_{n \ge m} a_{n-m} x^n$. In particular the coefficient of $x^n$ in $x^m A(x)$ is 0 for $n < m$.

## The counting meaning of the product

The convolution is the reason why generating functions count. Suppose that the objects of a class $\mathcal{A}$ each have a size, a number in $\{0, 1, 2, \dots\}$, and that exactly $a_k$ objects have the size $k$. Let $\mathcal{B}$ be a second class of this kind, with $b_k$ objects of size $k$. Count the pairs $(\alpha, \beta)$, with $\alpha$ in $\mathcal{A}$ and $\beta$ in $\mathcal{B}$, whose sizes add up to $n$. By the sum rule over the size $k$ of $\alpha$ and the product rule for each $k$, there are $\sum_{k} a_k b_{n-k}$ of them. So the generating function of the pairs, counted by the sum of the sizes, is the product of the two generating functions. The rule extends to triples and longer tuples by @prop:convolution-product. Two examples show it at work.

::: example ex:gf-dice (Two dice)
A die shows one of $1, \dots, 6$, each in one way, so its generating function by the number of pips is $x + x^2 + \dots + x^6$. The number of ways in which a red and a blue die show $n$ pips in all is the coefficient of $x^n$ in
$$ (x + x^2 + \dots + x^6)^2 = x^2 + 2x^3 + 3x^4 + 4x^5 + 5x^6 + 6x^7 + 5x^8 + 4x^9 + 3x^{10} + 2x^{11} + x^{12} . $$
So 7 pips come up in 6 of the 36 ways. @exr:gf-sicherman asks for two other dice with the same table of sums.
:::

::: example ex:gf-binary-words (Words with no two 1s together)
Let $a_n$ count the words of length $n$ over $\{0, 1\}$ with no two 1s next to each other, as in the list above. Cut such a word after each 0. Each piece is $0$ or $10$, except the last piece, which is empty or $1$. So a word is a sequence of pieces of sizes 1 and 2, followed by a tail of size 0 or 1. The sequences of pieces of sizes 1 and 2 with total size $m$ are the tilings of a strip in Chapter 6, counted by $F_{m+1}$ (@prop:rec-square-domino). The tail has the generating function $1 + x$. So $a_n = F_{n+1} + F_n = F_{n+2}$ by the product rule for generating functions.
:::

## Derivatives

Calculus differentiates $x^n$ to $n x^{n-1}$. We copy this rule as a definition, with no limits.

The derivative of $A(x) = \sum_{n \ge 0} a_n x^n$ is the formal power series
$$ A'(x) = \sum_{n \ge 1} n a_n x^{n-1} = \sum_{n \ge 0} (n + 1) a_{n+1} x^n . $$

::: proposition prop:gf-derivative (Rules for the derivative)
For formal power series $A(x)$ and $B(x)$ and a number $c$,
$$ (A + B)' = A' + B' , \qquad (cA)' = c A' , \qquad (AB)' = A'B + AB' . $$
A series has the derivative 0 exactly when it is a constant $a_0$.
:::

::: proof
The first two rules hold coefficient by coefficient. For the product, the coefficient of $x^n$ in $(AB)'$ is $(n + 1)$ times the coefficient of $x^{n+1}$ in $AB$, that is
$$ (n + 1) \sum_{k=0}^{n+1} a_k b_{n+1-k} = \sum_{k=0}^{n+1} k \, a_k b_{n+1-k} + \sum_{k=0}^{n+1} (n + 1 - k) \, a_k b_{n+1-k} . $$
In the first sum the term $k = 0$ is zero, and the term for $k \ge 1$ is $(k a_k) b_{n-(k-1)}$; so the first sum is the coefficient of $x^n$ in $A' B$. In the same way the second sum is the coefficient of $x^n$ in $A B'$. Last, $A' = 0$ means $(n + 1) a_{n+1} = 0$ for each $n \ge 0$, that is, $a_m = 0$ for each $m \ge 1$.
:::

::: lean prop:gf-derivative
:::

By induction the product rule gives $(A^k)' = k A^{k-1} A'$ for each $k \ge 1$. The derivative lets us move between sequences such as $a_n$ and $n a_n$, and Section 4 uses it to find the Catalan numbers.

::: check chk:gf-formal
1. Find the coefficient of $x^3$ in $(1 + 2x + 3x^2 + 4x^3)(1 - x + x^2 - x^3)$.
2. What is the coefficient of $x^5$ in $x^2 (1 + x)^4$?
3. Find the derivative of $\sum_{n \ge 0} x^n$, and write its coefficients.
:::
