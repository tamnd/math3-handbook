---
title: "Link: a q-form of Vandermonde's sum"
---

## A q-form of Vandermonde's sum {#sec:hygf-link-q-vandermonde link=D2}

Vandermonde's sum with integers $m, n, k \ge 0$ is the well-known identity
$$ \binom{m + n}{k} = \sum_{j=0}^{k} \binom mj \binom{n}{k - j} . $$ {#eq:hygf-binomial-vandermonde}
Here is the way from @cor:hygf-vandermonde. The quotient of two neighboring terms is $\frac{(j - m)(j - k)}{(j + 1)(j + n - k + 1)}$. So for $n \ge k$ the sum is $\binom nk F(-m, -k; n - k + 1; 1)$. By @eq:hygf-vandermonde it is $\binom nk \frac{(n + m - k + 1)_k}{(n - k + 1)_k}$, and this is $\binom{m + n}{k}$. A proof by counting is shorter. Split a set of $m + n$ elements into two parts with $m$ and $n$ elements. A subset with $k$ elements has $j$ elements in the first part and $k - j$ in the second.

D2 replaces subsets of a set by subspaces of a vector space over a field with $q$ elements. The number of subspaces of dimension $k$ in a space of dimension $n$ is the Gaussian binomial coefficient $\binom nk_q$. The count of the pairs has an additional factor, because a subspace is not the sum of its parts in the two summands. The result is @thm:qan-q-vandermonde:
$$ \binom{m + n}{k}_q = \sum_{j=0}^{k} q^{j (n - k + j)} \binom mj_q \binom{n}{k - j}_q . $$
For $m = n = 1$ and $k = 1$ it says that a plane has $1 + q$ lines through 0. As $q \to 1$ it becomes @eq:hygf-binomial-vandermonde.

There is a complete theory of this kind. In place of the Pochhammer symbol it uses the product $(1 - x)(1 - xq) \cdots (1 - xq^{n-1})$. The quotient of two terms of a series is then a rational function of $q^n$, and not of $n$. The sums of this chapter, the integral of Euler and the theorem of Pfaff and Saalschütz all have a $q$-form. Nothing later depends on this section.

::: check chk:hygf-link-q-vandermonde
1. Check the $q$-identity for $m = 2$, $n = 1$, $k = 1$.
2. How many lines through 0 does a space of dimension 3 over the field with 2 elements have?
:::
