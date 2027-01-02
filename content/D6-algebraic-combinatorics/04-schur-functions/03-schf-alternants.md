---
title: Alternants
---

Now fix $n \ge 1$ and work with polynomials in $x_1, \dots, x_n$. A polynomial is symmetric if each exchange of two variables leaves it unchanged. It is skew-symmetric if each exchange of two variables changes its sign. Determinants give skew-symmetric polynomials, because an exchange of two variables exchanges two rows.

::: definition def:schf-alternant (Alternant) {lean="none: Matrix.det of the matrix of the powers of the x_i is available, but the theory of alternants is not in Mathlib"}
For $\alpha = (\alpha_1, \dots, \alpha_n) \in \mathbb{N}^n$ the **alternant** $a_\alpha$ is the determinant of size $n$

$$ a_\alpha = \det \bigl( x_i^{\alpha_j} \bigr)_{i, j = 1}^{n} = \sum_{\sigma \in S_n} \operatorname{sgn}(\sigma) \prod_{j=1}^{n} x_{\sigma(j)}^{\alpha_j} . $$ {#eq:schf-alternant}

We write $\delta = (n - 1, n - 2, \dots, 1, 0)$.
:::

The sum is the formula of @thm:det-formula, with the factor of column $j$ taken from row $\sigma(j)$. Three facts follow from the rules for determinants.

1. An exchange of two entries of $\alpha$ exchanges two columns, so it changes the sign of $a_\alpha$. If two entries of $\alpha$ are equal, then $a_\alpha = 0$.
2. An exchange of $x_i$ and $x_j$ exchanges two rows, so $a_\alpha$ is skew-symmetric.
3. The alternant $a_\delta$ is the Vandermonde determinant: $a_\delta = \prod_{1 \le i < j \le n} (x_i - x_j)$.

For the third fact, @eq:invol-vandermonde gives $\det(x_i^{j-1}) = \prod_{i < j} (x_j - x_i)$. The matrix of $a_\delta$ has the same columns in the reverse order. Reversing $n$ columns takes $\binom{n}{2}$ exchanges of neighbors, and reversing each of the $\binom{n}{2}$ factors gives the same sign. For $n = 2$ we have $a_\delta = x_1 - x_2$, and for $n = 3$

$$ a_{(2,1,0)} = (x_1 - x_2)(x_1 - x_3)(x_2 - x_3) . $$

A strictly decreasing $\alpha \in \mathbb{N}^n$ has the form $\lambda + \delta$ for a partition $\lambda$ with $\ell(\lambda) \le n$. Indeed, put $\lambda_i = \alpha_i - (n - i)$. Then $\lambda_i - \lambda_{i+1} = \alpha_i - \alpha_{i+1} - 1 \ge 0$ and $\lambda_n = \alpha_n \ge 0$.

::: proposition prop:schf-alternants (Skew-symmetric polynomials) {lean="none: needs the factorization in Z[x_1, ..., x_n] and the action of S_n, long"}
In $n$ variables over $\mathbb{Z}$:

1. the alternants $a_{\lambda + \delta}$ with $\ell(\lambda) \le n$ form a $\mathbb{Z}$-basis of the skew-symmetric polynomials;
2. the skew-symmetric polynomials are the products $a_\delta \, g$ with $g \in \Lambda_n$;
3. hence each quotient $a_{\lambda + \delta}/a_\delta$ lies in $\Lambda_n$, and these quotients with $\ell(\lambda) \le n$ form a $\mathbb{Z}$-basis of $\Lambda_n$.
:::

::: proof
Let $F = \sum_\beta c_\beta x^\beta$ be skew-symmetric. Let $\beta'$ come from $\beta$ by the exchange of the entries in the places $i$ and $j$. The exchange of $x_i$ and $x_j$ shows $c_{\beta'} = -c_\beta$. If $\beta_i = \beta_j$, then $\beta' = \beta$ and so $c_\beta = 0$.

1. Each $\beta$ with distinct entries is a rearrangement of exactly one strictly decreasing $\lambda + \delta$. By the rule above, the coefficient of $x^{\sigma(\lambda+\delta)}$ in $F$ is $\operatorname{sgn}(\sigma) c_{\lambda + \delta}$, and by @eq:schf-alternant the same holds in $c_{\lambda+\delta} a_{\lambda+\delta}$. So $F - \sum_\lambda c_{\lambda+\delta} a_{\lambda+\delta}$ has no monomial with distinct exponents, and no monomial with two equal exponents either. It is $0$. The alternants are independent, because $a_{\lambda+\delta}$ contains $x^{\lambda + \delta}$ with coefficient $1$ and different $\lambda$ give disjoint sets of monomials.
2. Fix $i < j$ and put $x_i = x_j$ in $F$. The result $F_0$ does not change when we exchange $x_i$ and $x_j$, but $F$ changes its sign, so $F_0 = -F_0$ and $F_0 = 0$. By the factor theorem (@prop:pring-factor-theorem) over the ring of the other variables, $x_i - x_j$ divides $F$. The factors $x_i - x_j$ have degree $1$ and the coefficients $\pm 1$, so they are irreducible, and no two of them differ by a unit. Since $\mathbb{Z}[x_1, \dots, x_n]$ is a UFD (@cor:pring-z-ufd), their product $a_\delta$ divides $F$. Write $F = a_\delta g$. An exchange of two variables changes the sign of $F$ and of $a_\delta$, so it leaves $g$ unchanged, because the ring is a domain. So $g$ is symmetric. Conversely, $a_\delta g$ is skew-symmetric for symmetric $g$.
3. Multiplication by $a_\delta$ is injective, and by part 2 it maps $\Lambda_n$ onto the skew-symmetric polynomials. It maps $a_{\lambda+\delta}/a_\delta$ to $a_{\lambda+\delta}$, so part 1 gives the claim.
:::

## Multiplying an alternant by h_k

@sec:schf-bialternant and @sec:schf-pieri need the product of $a_{\mu + \delta}$ with $h_k$ and with $e_k$. We first expand a product with any symmetric polynomial. Let $g = \sum_\beta g_\beta x^\beta$ be symmetric. In the term of $\sigma$ in @eq:schf-alternant, rename the variables of $g$ by $x_j \mapsto x_{\sigma(j)}$. This does not change $g$, and it gives

$$ a_\alpha \, g = \sum_{\sigma \in S_n} \operatorname{sgn}(\sigma) \sum_\beta g_\beta \prod_{j=1}^{n} x_{\sigma(j)}^{\alpha_j + \beta_j} = \sum_\beta g_\beta \, a_{\alpha + \beta} . $$ {#eq:schf-alternant-product}

For $g = h_k$ every $\beta \in \mathbb{N}^n$ with $\lvert \beta \rvert = k$ has $g_\beta = 1$. Most of the alternants $a_{\mu + \delta + \beta}$ cancel in pairs. Let us see how for $\mu = (2, 1, 0)$, $n = 3$ and $k = 2$, where $\mu + \delta = (4, 2, 0)$. The six $\beta$ give

$$ \begin{aligned} &a_{(6,2,0)}, \quad a_{(5,3,0)}, \quad a_{(5,2,1)}, \quad a_{(4,3,1)}, \quad a_{(4,4,0)} = 0, \quad a_{(4,2,2)} = 0 , \end{aligned} $$

for $\beta = (2,0,0), (1,1,0), (1,0,1), (0,1,1), (0,2,0), (0,0,2)$. The first four are $a_{\lambda + \delta}$ for $\lambda = (4, 1), (3, 2), (3, 1, 1), (2, 2, 1)$. These are the four $\lambda$ for which $\lambda/(2, 1)$ is a horizontal strip of two cells. In the last two terms, row $i + 1$ of $\mu + \beta$ became longer than row $i$ of $\mu$. Such an index $i$ is called bad. Here the two bad terms are $0$. For $k = 3$ they need not be $0$: $\beta = (0, 0, 3)$ gives $a_{(4,2,3)}$ and $\beta = (0, 1, 2)$ gives $a_{(4,3,2)}$. These two cancel, and the lemma pairs them in general.

::: lemma lem:schf-alternant-pieri (Pieri's rules for alternants) {lean="none: rests on alternants and an involution on exponent vectors, not in Mathlib"}
Let $n \ge 1$, let $\mu$ be a partition with $\ell(\mu) \le n$, written with $n$ entries, and let $k \ge 0$. In $\mathbb{Z}[x_1, \dots, x_n]$,

$$ a_{\mu + \delta} \, h_k(x_1, \dots, x_n) = \sum_\lambda a_{\lambda + \delta} , $$ {#eq:schf-alternant-pieri-h}

over the partitions $\lambda$ with $\ell(\lambda) \le n$ for which $\lambda/\mu$ is a horizontal strip of $k$ cells. The same holds with $e_k$ in place of $h_k$ and vertical strips in place of horizontal strips.
:::

::: proof
By @eq:schf-alternant-product, the left side of @eq:schf-alternant-pieri-h is the sum of $a_\gamma$ over the $\beta \in \mathbb{N}^n$ with $\lvert \beta \rvert = k$, where $\gamma = \mu + \delta + \beta$. So $\gamma_i = \mu_i + n - i + \beta_i$. Call an index $i$ with $1 \le i < n$ bad if

$$ \gamma_{i+1} \ge \mu_i + n - i . $$

This says $\mu_{i+1} + \beta_{i+1} > \mu_i$: the new row $i + 1$ is longer than the old row $i$. Let $B$ be the set of the $\beta$ with a bad index. For $\beta \in B$ let $i$ be the greatest bad index. Let $\gamma'$ be $\gamma$ with $\gamma_i$ and $\gamma_{i+1}$ exchanged, and put $\beta' = \gamma' - \mu - \delta$. We check three things.

1. The new $\gamma'$ is at least $\mu + \delta$ in each entry, so $\beta' \in \mathbb{N}^n$, and $\lvert \beta' \rvert = k$. Only the places $i$ and $i + 1$ change. There $\gamma'_i = \gamma_{i+1} \ge \mu_i + n - i$ because $i$ is bad, and $\gamma'_{i+1} = \gamma_i \ge \mu_i + n - i > \mu_{i+1} + n - i - 1$.
2. The index $i$ is again the greatest bad index of $\beta'$. It is bad, since $\gamma'_{i+1} = \gamma_i \ge \mu_i + n - i$. For $j > i$ the test for $j$ uses $\gamma_{j+1}$ with $j + 1 \ge i + 2$, and these entries did not change. So no $j > i$ becomes bad.
3. A $\beta \notin B$ gives $\gamma = \lambda + \delta$ with $\lambda/\mu$ a horizontal strip, and conversely. Indeed, put $\lambda = \mu + \beta$. No bad index means $\lambda_{i+1} \le \mu_i$ for all $i < n$. With $\mu_i \le \lambda_i$ this gives $\lambda_1 \ge \mu_1 \ge \lambda_2 \ge \mu_2 \ge \dots \ge \lambda_n \ge \mu_n$. So $\lambda$ is a partition, and $\lambda/\mu$ is a horizontal strip of $k$ cells by @eq:ptab-interlace. Conversely, such a $\lambda$ gives $\beta = \lambda - \mu$ with no bad index.

By points 1 and 2, $\beta \mapsto \beta'$ maps $B$ into $B$, and doing it twice gives $\beta$ back. The exchange of two columns gives $a_{\gamma'} = -a_\gamma$. If $\gamma_i = \gamma_{i+1}$, then $\beta' = \beta$, and $a_\gamma = 0$ by fact 1. Otherwise $\beta' \ne \beta$, and the two terms cancel. So the sum over $B$ is $0$, and point 3 leaves the right side of @eq:schf-alternant-pieri-h.

For $e_k$ the sum in @eq:schf-alternant-product runs over the $\beta \in \{0, 1\}^n$ with $\lvert \beta \rvert = k$, and no involution is needed. Here

$$ \gamma_i - \gamma_{i+1} = (\mu_i - \mu_{i+1}) + 1 + \beta_i - \beta_{i+1} \ge 0 + 1 + 0 - 1 = 0 , $$

so the entries of $\gamma$ stay weakly decreasing. If two neighbors are equal, then $a_\gamma = 0$. Otherwise $\gamma$ is strictly decreasing, so $\gamma = \lambda + \delta$ with the partition $\lambda = \mu + \beta$. Since $\beta$ has entries $0$ and $1$, the shape $\lambda/\mu$ has at most one cell in each row. So it is a vertical strip of $k$ cells. Conversely, each such $\lambda$ with $\ell(\lambda) \le n$ gives $\beta = \lambda - \mu \in \{0, 1\}^n$.
:::

@fig:schf-involution shows the pair for $k = 3$. Before the exchange, $\beta = (0, 0, 3)$ and row $3$ of $\mu + \beta$ has $3$ cells, more than the $1$ cell of row $2$ of $\mu$. After the exchange, $\beta' = (0, 1, 2)$, and row $3$ is still too long.

::: figure fig:schf-involution {fig=d6-schf-involution width=0.8}
Left: the rows of $\mu + \beta$ for $\mu = (2, 1, 0)$ and $\beta = (0, 0, 3)$, with $\gamma = (4, 2, 3)$. Right: the rows for $\beta' = (0, 1, 2)$, with $\gamma' = (4, 3, 2)$. White cells belong to $\mu$, shaded cells to $\beta$. A dashed line marks the end of row 2 of $\mu$, and row 3 crosses it in both pictures, so the index 2 is bad.
:::

::: check chk:schf-alternants
1. Compute $a_{(3,1,0)}$ for $n = 3$ and divide it by $a_\delta$.
2. Why is $a_{(2,2,0)} = 0$, and why is $a_{(0,1,2)} = -a_{(2,1,0)}$?
3. List the terms of @eq:schf-alternant-pieri-h for $\mu = (1, 1, 0)$, $n = 3$ and $k = 1$, both with $h_1$ and with $e_1$.
:::
