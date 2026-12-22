---
title: Effective forms
---

To compute a certificate $1 = g_1 f_1 + \dots + g_m f_m$ we need a bound for the degrees of the $g_i$.

## Linear algebra in bounded degree

Fix $N$, and look for $g_i$ of total degree at most $N$. The number of monomials of degree at most $N$ in $n$ variables is $\binom{n + N}{n}$. So there are $m\binom{n + N}{n}$ unknown coefficients, and @eq:nlst-certificate is one linear equation for each monomial.

Gaussian elimination gives the same answer over $k$ and over $\overline{k}$. So the least $N$ does not change when $k$ is replaced by $\overline{k}$. This proves part 3 of @cor:nlst-any-field again.

If a bound $N$ is known in advance, one linear system decides whether the polynomials have a common zero over $\overline{k}$.

## Two bounds

Let $f_1, \dots, f_m \in k[x_1, \dots, x_n]$ have total degrees at most $d$ and no common zero in $\overline{k}^n$. In 1926 Hermann proved that there is a certificate with
$$ \deg(g_i f_i) \leq 2 (2d)^{2^{n-1}} \quad \text{for all } i $$ {#eq:nlst-hermann}
[@hermann1926]. The bound is doubly exponential in $n$. Kollár proved in 1988 that for $n \geq 2$ there is always a certificate with
$$ \deg(g_i f_i) \leq \max(3, d)^n $$ {#eq:nlst-kollar}
[@kollar1988]. We state both bounds as the introduction of [@krickpardosombra2001] reports them, and we do not prove them. For $n = 3$ and $d = 3$ the first bound is $2 \cdot 6^4 = 2592$, and the second is $27$.

Kollár's bound needs $n \geq 2$. Over $\mathbb{Q}$ every certificate $1 = g_1 x^4 + g_2 (x - 1)^4$ has $\deg(g_1 x^4) \geq 7$. Indeed, the derivative shows that $(x - 1)^3$ divides $4g_1 + x g_1'$, which is not zero, so $\deg g_1 \geq 3$.

## A system that needs large degrees

No bound can be much smaller than Kollár's. For two variables we can prove this by hand.

::: example ex:nlst-degree (A certificate of degree $d^2$)
Let $d \geq 2$, and let
$$ f_1 = x^d , \qquad f_2 = 1 - x y^{d-1} $$
in $k[x, y]$, for any field $k$. A common zero would have $x = 0$, and then $f_2 = 1$. So there is none. With $u = x y^{d-1}$ we have $1 = u^d + (1 - u)(1 + u + \dots + u^{d-1})$, which is the certificate
$$ 1 = y^{d(d-1)} \cdot f_1 + (1 + u + \dots + u^{d-1}) \cdot f_2 . $$
Here $\deg g_1 = \deg g_2 = d(d-1)$, and $\deg(g_1 f_1) = d^2$.

No certificate has a smaller degree of $g_1$. Let $1 = g_1 f_1 + g_2 f_2$, and substitute $x = t^{d-1}$ and $y = 1/t$ with a variable $t$. Then $x y^{d-1} = 1$, so $f_2$ becomes $0$, and
$$ g_1(t^{d-1}, 1/t) \cdot t^{d(d-1)} = 1 . $$
So the term $t^{-d(d-1)}$ occurs in $g_1(t^{d-1}, 1/t)$. A monomial $x^i y^j$ becomes $t^{(d-1)i - j}$. So some monomial of $g_1$ has $(d - 1)i - j = -d(d-1)$, hence $j \geq d(d-1)$. This proves $\deg g_1 \geq d^2 - d$ and $\deg(g_1 f_1) \geq d^2$. For $d \geq 3$ this is Kollár's bound exactly.
:::

The points $(t^{d-1}, 1/t)$ run along the curve $f_2 = 0$, and $f_1 = t^{d(d-1)}$ tends to $0$ there as $t$ tends to $0$. So the two curves meet only at infinity, and $g_1$ must grow fast enough to make up for the small value of $f_1$. In $n$ variables the same idea gives systems of degree $d$ that need $\deg(g_1 f_1) \geq d^n$, as in @exr:nlst-degree-three for $n = 3$. Examples of this kind are due to Masser and Philippon, as [@krickpardosombra2001] reports.

The tests in `examples/A7/nullstellensatz` confirm this. For $d = 2$ there is no certificate with $N = 1$, and one with $N = 2$. For $d = 3$ the least $N$ is $6$.

Bounded search is slow. Chapter 13 computes certificates with a Gröbner basis of $(f_1, \dots, f_m)$, which contains a nonzero constant exactly when the ideal is the whole ring. With @lem:nlst-rabinowitsch it also decides whether a polynomial lies in the radical of an ideal.

@fig:nlst-map shows how the results of the chapter depend on each other.

::: figure fig:nlst-map {fig=a7-nlst-map width=0.95}
The main results of the chapter. An arrow from one box to another means that the first result is used to prove the second. The accent marks Zariski's lemma, which all results in the second and third columns use. Noether normalization is proved without it.
:::

::: check chk:nlst-effective
1. How many unknown coefficients does the search for a certificate have for $m = 2$, $n = 2$ and $N = 6$?
2. Write out the certificate of @ex:nlst-degree for $d = 2$ and check it.
3. Let $f_1, f_2 \in \mathbb{Q}[x]$ be nonconstant polynomials in one variable with no common complex root. Show by division with remainder that there is a certificate with $\deg g_1 < \deg f_2$ and $\deg g_2 < \deg f_1$.
:::
