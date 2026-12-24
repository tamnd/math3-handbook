---
title: Cap sets are small
---

## A polynomial that sees lines

Let $x, y, z \in \mathbb{F}_3^n$. The number $1 - t^2$ in $\mathbb{F}_3$ is 1 for $t = 0$ and 0 for $t = \pm 1$. So the polynomial
$$ T(x, y, z) = \prod_{i=1}^{n} \big( 1 - (x_i + y_i + z_i)^2 \big) $$ {#eq:capm-line-polynomial}
in $3n$ variables is 1 if $x + y + z = 0$, and 0 otherwise. On a cap $A$ the equation $x + y + z = 0$ holds only for $x = y = z$, by @eq:capm-all-equal, and it does hold there because $3x = 0$. So on $A \times A \times A$ the function $T$ is nonzero exactly on the diagonal. By @lem:capm-diagonal its slice rank is $\lvert A \rvert$.

It remains to write $T$ as a sum of few slices. The way to do it is visible for $n = 1$.

::: example ex:capm-one-coordinate (One coordinate)
We expand, with $-2 = 1$ in $\mathbb{F}_3$:
$$ 1 - (x + y + z)^2 = (1 - y^2 - z^2 + yz) + (xz - x^2) + xy . $$
The first bracket does not contain $x$, the second does not contain $y$, and the last term does not contain $z$. So this is a sum of three slices with the constant function 1 as $u$. Why is this possible? Each monomial has total degree at most 2 in three variables. So at least one of the three variables is missing.
:::

For $n$ coordinates we use the same argument with degrees.

::: lemma lem:capm-low-degree (Low degree gives few slices)
Let $F$ be a field, $n \ge 1$, $d \ge 1$ and $D \ge 0$. Let $P$ be a polynomial over $F$ in the $3n$ variables $x_i, y_i, z_i$ with total degree at most $D$, in which each variable has only exponents at most $d$. Let $N$ be the number of monomials $x_1^{\alpha_1} \cdots x_n^{\alpha_n}$ with all $\alpha_i \le d$ and $\alpha_1 + \dots + \alpha_n \le \frac D3$. Then on all finite sets $A, B, C \subseteq F^n$ the function $P : A \times B \times C \to F$ has slice rank at most $3N$.
:::

::: proof
We write $x^{\alpha} = x_1^{\alpha_1} \cdots x_n^{\alpha_n}$ and $\lvert \alpha \rvert = \alpha_1 + \dots + \alpha_n$. Each monomial of $P$ has the form $x^{\alpha} y^{\beta} z^{\gamma}$ with $\lvert \alpha \rvert + \lvert \beta \rvert + \lvert \gamma \rvert \le D$. So at least one of the three numbers $\lvert \alpha \rvert$, $\lvert \beta \rvert$, $\lvert \gamma \rvert$ is at most $\frac D3$. We put the monomial into the first group if $\lvert \alpha \rvert \le \frac D3$, otherwise into the second group if $\lvert \beta \rvert \le \frac D3$, and otherwise into the third group, where $\lvert \gamma \rvert \le \frac D3$.

In the first group we collect the monomials with the same $\alpha$. This gives $\sum_{\alpha} x^{\alpha} g_{\alpha}(y, z)$ with at most $N$ different $\alpha$, a sum of at most $N$ slices. The other two groups are sums of at most $N$ slices in the same way.
:::

@fig:capm-monomials shows a monomial with its three blocks of exponents. For $T$ we have $d = 2$ and $D = 2n$. Indeed each factor of @eq:capm-line-polynomial has degree 2, and the variable $x_i$ occurs in only one factor.

::: figure fig:capm-monomials {fig=d7-capm-monomials width=1}
A monomial of $T(x, y, z)$ for $n = 6$: the number in row $x$ and column $i$ is the exponent of $x_i$, and in the same way for $y$ and $z$. The total degree is $5 + 3 + 4 = 12 = 2n$. The shaded row has degree $3 \le \frac{2n}{3} = 4$, so the monomial can go to the group of $y$.
:::

## The theorem of Ellenberg and Gijswijt

Let $M(n)$ be the number of monomials in $n$ variables with exponents at most 2 and total degree at most $\frac{2n}{3}$:
$$ M(n) = \# \Big\{ \alpha \in \{0, 1, 2\}^n : \alpha_1 + \dots + \alpha_n \le \frac{2n}{3} \Big\} . $$ {#eq:capm-mn}
The number $n$ need not be divisible by 3. The degree is a whole number, so the condition means that it is at most $\lfloor \frac{2n}{3} \rfloor$.

::: theorem thm:capm-ellenberg-gijswijt (Ellenberg and Gijswijt)
Let $n \ge 1$, and let $A \subseteq \mathbb{F}_3^n$ be a cap set. Then
$$ \lvert A \rvert \le 3 M(n) \le 3 \cdot 2.7552^n . $$
:::

::: proof
*First inequality.* The function $T$ of @eq:capm-line-polynomial on $A \times A \times A$ has slice rank $\lvert A \rvert$, as we have seen. By @lem:capm-low-degree with $d = 2$ and $D = 2n$ its slice rank is at most $3 M(n)$.

*Second inequality.* Let $0 < u \le 1$. If $\lvert \alpha \rvert \le \frac{2n}{3}$, then $u^{\lvert \alpha \rvert} \ge u^{2n/3}$. So
$$ M(n) \, u^{2n/3} \le \sum_{\alpha \in \{0, 1, 2\}^n} u^{\lvert \alpha \rvert} = (1 + u + u^2)^n , \qquad \text{hence} \qquad M(n) \le \Big( \frac{1 + u + u^2}{u^{2/3}} \Big)^n . $$ {#eq:capm-chernoff}
We choose $u = t^3$ with $t = \frac{21}{25} = 0.84$. Then $u^{2/3} = t^2 = 0.7056$, and
$$ 1 + t^3 + t^6 = 1.944002031616 < 1.94406912 = 2.7552 \cdot 0.7056 . $$
These are exact decimal numbers. So $\frac{1 + u + u^2}{u^{2/3}} < 2.7552$, and $M(n) \le 2.7552^n$ for every $n \ge 1$.
:::

The second step is a bound of the kind of Chernoff (@fig:capm-distribution). The mean degree of all $3^n$ monomials is $n$. The bound $\frac{2n}{3}$ is smaller than the mean by a fixed share, so only an exponentially small share of the monomials is that low.

::: figure fig:capm-distribution {fig=d7-capm-distribution width=1}
The number of monomials of degree $k$ in 12 variables with exponents at most 2, in thousands. These are the coefficients of $(1 + t + t^2)^{12}$. The filled bars for $k \le 8$ have the sum $M(12) = 57\,720$. This is $10.9$ percent of all $3^{12} = 531\,441$ monomials.
:::

The best choice of $u$ in @eq:capm-chernoff gives the base $\frac 38 (207 + 33 \sqrt{33})^{1/3} = 2.75510\ldots$ (@exr:capm-optimum). In @sec:capm-constructions we see that the factor 3 can be removed, so $c(n) \le 2.7552^n$ for all $n$.

::: example ex:capm-small-n (When does the bound say something?)
For small $n$ the numbers are:

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $3M(n)$ | 3 | 9 | 30 | 45 | 153 | 504 | 822 | 2781 | 9183 | 15579 |
| $3^n$ | 3 | 9 | 27 | 81 | 243 | 729 | 2187 | 6561 | 19683 | 59049 |

For $n = 2$ the monomials of degree at most $\lfloor \frac 43 \rfloor = 1$ are $1$, $x_1$ and $x_2$, so $M(2) = 3$. For $n \le 3$ the bound $3M(n)$ is not smaller than $3^n$. From $n = 4$ on it says something: $45 < 81$. The true value there is $c(4) = 20$.
:::

@fig:capm-growth compares the bound with the known values. The steps of $3M(n)$ are uneven, because $\lfloor \frac{2n}{3} \rfloor$ does not grow from $n = 3q$ to $n = 3q + 1$.

::: figure fig:capm-growth {fig=d7-capm-growth width=1}
Numbers of points on a logarithmic scale. Straight lines: all $3^n$ points, and the $2^n$ points with coordinates 0 and 1. Hollow points: the bound $3M(n)$. Full points: the largest sizes $c(n) = 2, 4, 9, 20, 45, 112$ for $n \le 6$.
:::

## The lemma of Croot, Lev and Pach

The first step to this bound was a lemma on matrices, in a paper on the group $\mathbb{Z}_4^n$ [@crootlevpach2017]. It has two variables instead of three, and its proof is the proof of @lem:capm-low-degree with halves instead of thirds.

::: lemma lem:capm-croot-lev-pach (Croot-Lev-Pach lemma)
Let $F$ be a field, $n \ge 1$, $d \ge 1$ and $D \ge 0$. Let $P$ be a polynomial over $F$ in $n$ variables with total degree at most $D$ and all exponents at most $d$. Let $N$ be the number of $\alpha \in \{0, 1, \dots, d\}^n$ with $\lvert \alpha \rvert \le \frac D2$. Then for each finite set $A \subseteq F^n$ the matrix with the entries $P(a + b)$ for $a, b \in A$ has rank at most $2N$.
:::

::: proof
We expand $P(x + y)$ in the $2n$ variables $x_i$ and $y_i$. Each monomial has the form $x^{\beta} y^{\gamma}$ with $\beta_i + \gamma_i \le d$ for all $i$ and $\lvert \beta \rvert + \lvert \gamma \rvert \le D$. So $\lvert \beta \rvert \le \frac D2$ or $\lvert \gamma \rvert \le \frac D2$. We collect the monomials of the first kind by $\beta$ and the other ones by $\gamma$. This gives a sum of at most $2N$ products $u(x) \, g(y)$.
:::

This is the **Croot-Lev-Pach lemma**. J. Ellenberg and D. Gijswijt used it as follows [@ellenberggijswijt2017]. If $P(a + b) = 0$ for all $a \ne b$ in $A$, then the matrix is diagonal. So $P(2a) \ne 0$ for at most $2N$ points $a \in A$. For a cap $A$ the sums $a + b$ with $a \ne b$ are not in $-A$. They took a polynomial $P$ of low degree that is 0 outside $-A$ and not 0 at many points of it. The proof with slice rank does not need such a choice.

Croot, Lev and Pach proved: for $n \ge 1$, a set $A \subseteq \mathbb{Z}_4^n$ without three different points $x, y, z$ with $x + z = 2y$ has at most $4^{\gamma n}$ points, with a constant $\gamma < 0.927$. Here $4^{0.927} < 3.62$. We state this without proof. There is no field with the additive group $\mathbb{Z}_4$, so the proof first passes to $\mathbb{F}_2^n$.

::: pitfall pit:capm-size-of-field (What depends on the prime 3)
The equation $x + y + z = 0$ describes lines only for $p = 3$. For a prime $p \ge 5$ three points in progression satisfy $x - 2y + z = 0$, and the polynomial is $\prod_i \big( 1 - (x_i - 2y_i + z_i)^{p-1} \big)$ with exponents up to $p - 1$ and total degree $(p-1)n$. The method works again, with another count of monomials (@exr:capm-field-five). In $\mathbb{F}_2^n$ the equation $x + y = 2z = 0$ already gives $x = y$, and the question is empty.
:::

::: check chk:capm-cap-sets
1. Compute $M(4)$ with the coefficients of $(1 + t + t^2)^4 = 1 + 4t + 10t^2 + \dots$, and check $3M(4) = 45$.
2. Where does the proof of @thm:capm-ellenberg-gijswijt use that $A$ is a cap, and not only that $A$ is a set?
3. What does the second inequality of the theorem give for $n = 10$, and how far is it from $3M(10)$?
:::
