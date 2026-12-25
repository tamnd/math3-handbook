---
title: The codes RM(r, m)
---

::: definition def:rmc-rm (Reed-Muller code)
Let $0 \le r \le m$. The **Reed-Muller code** $\operatorname{RM}(r, m)$ of order $r$ is the set of all words of length $2^m$ whose reduced polynomial has degree at most $r$. We also put $\operatorname{RM}(-1, m) = \{0\}$.
:::

::: lean def:rmc-rm
:::

A sum of two reduced polynomials of degree at most $r$ is a reduced polynomial of degree at most $r$, so this is a linear code. (The zero polynomial counts here for every $r$.) The order of the points is @eq:rmc-order. Another order gives an equivalent code (@def:lcod-equivalent). In this chapter, "is the code" for a code from another chapter means equal up to the order of the positions.

::: theorem thm:rmc-dimension (Dimension)
For $0 \le r \le m$ the code $\operatorname{RM}(r, m)$ has length $2^m$ and dimension
$$ k = \sum_{i=0}^{r} \binom{m}{i} . $$ {#eq:rmc-dimension}
:::

::: proof
The words of the monomials $x_S$ with $|S| \le r$ span the code. By the uniqueness in @prop:rmc-polynomials no nontrivial sum of them is the zero word, so they are independent. There are $\binom{m}{i}$ sets $S$ with $|S| = i$.
:::

::: lean thm:rmc-dimension
:::

So $\operatorname{RM}(1, 5)$ has dimension $1 + 5 = 6$. It is the code of the opening.

## The ends of the chain

For a fixed $m$ the codes $\operatorname{RM}(0, m) \subset \dots \subset \operatorname{RM}(m, m)$ form a chain. The first one has only the constant functions, so it is the repetition code of length $2^m$. The last one is the whole space. For the one before it we need the sum of all letters.

::: lemma lem:rmc-sum (The sum of all values)
Let $c$ be the word of the reduced polynomial $\sum_S a_S x_S$. Then
$$ \sum_{x \in \mathbb{F}_2^m} c(x) = a_{\{1, \dots, m\}} . $$ {#eq:rmc-sum}
:::

::: proof
The word of $x_S$ has $2^{m - |S|}$ letters 1. This number is odd only for $|S| = m$. So in $\mathbb{F}_2$ only the monomial $x_1 x_2 \cdots x_m$ adds to the sum.
:::

::: lean lem:rmc-sum
:::

A word has even weight exactly when the sum of its letters is 0. So for $m \ge 1$ the code $\operatorname{RM}(m - 1, m)$ is the even weight code.

@fig:rmc-params lists the parameters for $m \le 6$. The next section proves the distances $d = 2^{m-r}$.

::: figure fig:rmc-params {fig=d5-rmc-params width=1}
The parameters $[n, k, d]$ of $\operatorname{RM}(r, m)$ for $m \le 6$. Shaded cells: the codes with $r = 1$, which contain the code of the opening.
:::

## A fast encoder

The value of @eq:rmc-polynomial at $x$ is the sum of the coefficients $a_S$ over all $S$ that lie in the set $\{i : x_i = 1\}$. We write the coefficients in a list of length $2^m$ in the same order: $a_S$ stands at the point whose letters 1 are at the positions in $S$. Then one pass for each variable finds all values.

::: algorithm alg:rmc-encode (Values from coefficients)
1. input: the list $c$ of the $2^m$ coefficients
2. for $i = 1, \dots, m$:
3. | for each point $x$ with $x_i = 1$: $c(x) \leftarrow c(x) + c(x + e_i)$
4. output: $c$, the list of the values
:::

Here $e_i$ is the point with a single 1 in place $i$. The pass for $x_i$ adds the terms with the factor $x_i$ at the points where this factor is 1. Each pass has $2^{m-1}$ additions, so there are $m 2^{m-1}$ in all.

Each pass undoes itself, and the passes can be done in any order. So the algorithm is its own inverse: from the values it finds the coefficients. In the program it is the function `Encode`.

::: check chk:rmc-definition
1. Find the dimension and the rate of $\operatorname{RM}(2, 6)$.
2. Is the word $00010001$ in $\operatorname{RM}(1, 3)$?
3. How many additions does @alg:rmc-encode need for $m = 5$?
:::
