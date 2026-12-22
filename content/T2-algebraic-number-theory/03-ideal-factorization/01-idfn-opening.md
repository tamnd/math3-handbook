---
title: The missing solution
---

In @sec:nfld-opening the equation
$$ y^2 + 26 = x^3 $$ {#eq:idfn-26}
had the solutions $(3, \pm 1)$ and $(35, \pm 207)$. The proof there assumed unique factorization in $\mathbb{Z}[\sqrt{-26}]$ and found only the second pair. The solution $(3, 1)$ belongs to the two factorizations of @eq:nfld-27,
$$ 3 \cdot 3 \cdot 3 = 27 = \beta\beta', \qquad \beta = 1 + \sqrt{-26}, \quad \beta' = 1 - \sqrt{-26} , $$
in which all factors are irreducible (@ex:nfld-27).

## A common divisor that is not a number

The numbers $3$ and $\beta$ are irreducible, and neither divides the other. So their common divisors in $\mathbb{Z}[\sqrt{-26}]$ are $1$ and $-1$. Yet they behave as if they shared something, since the divisor $3$ of $\beta\beta'$ divides neither $\beta$ nor $\beta'$.

In $\mathbb{Z}$ the greatest common divisor of $a$ and $b$ generates the ideal of all $ra + sb$. So we take the ideal itself in place of the missing number:
$$ \mathfrak{q} = (3, \beta), \qquad \mathfrak{q}' = (3, \beta') . $$
The products of the generators generate the product of two ideals. We use $\beta + \beta' = 2$ and $\beta\beta' = 27$, so $\beta^2 = 2\beta - 27$.

- $\mathfrak{q}^2 = (9, 3\beta, \beta^2) = (9, 3\beta, 2\beta) = (9, \beta)$, because $27$ is a multiple of $9$.
- $\mathfrak{q}^3 = (3, \beta)(9, \beta)$ contains $3\beta$ and $\beta^2 + 27 = 2\beta$, and so $\beta$. All its generators $27, 3\beta, 9\beta, \beta^2$ are multiples of $\beta$. So $\mathfrak{q}^3 = (\beta)$.
- $\mathfrak{q}\mathfrak{q}' = (9, 3\beta, 3\beta', 27) = 3(3, \beta, \beta', 9)$. The last ideal contains $3$ and $\beta + \beta' = 2$, and so $1$. So $\mathfrak{q}\mathfrak{q}' = (3)$.

In the same way $\mathfrak{q}'^3 = (\beta')$. Now both factorizations have one source:
$$ (3)(3)(3) = (\mathfrak{q}\mathfrak{q}')^3 = \mathfrak{q}^3\mathfrak{q}'^3 = (\beta)(\beta') . $$ {#eq:idfn-27}
@fig:idfn-opening shows the two groupings. The ideal $\mathfrak{q}$ has no generator. A generator would divide $3$ and $\beta$, so it would be $\pm 1$. Then $\mathfrak{q}$ and $\mathfrak{q}^3 = (\beta)$ would be the whole ring, but $\beta$ is not a unit.

## The false step

The old proof said: the factors $y + \sqrt{-26}$ and $y - \sqrt{-26}$ have no common divisor, and their product is a cube, so each is a cube. We shall see that this is true for ideals. If the ideals $(y + \sqrt{-26})$ and $(y - \sqrt{-26})$ have no common factor, then
$$ (y + \sqrt{-26}) = \mathfrak{a}^3 $$ {#eq:idfn-cube}
for an ideal $\mathfrak{a}$. The proof needs one more step, from "$\mathfrak{a}^3$ has a generator" to "$\mathfrak{a}$ has a generator". For $y = 1$ this step is false, because $\mathfrak{a} = \mathfrak{q}$.

## A right answer with a wrong reason

Take $y^2 + 5 = x^3$. The same proof in $\mathbb{Z}[\sqrt{-5}]$ sets $y + \sqrt{-5} = (a + b\sqrt{-5})^3$. The coefficients of $\sqrt{-5}$ give $b(3a^2 - 5b^2) = 1$. So $b = \pm 1$ and $3a^2 = 5 \pm 1$, which no integer $a$ satisfies. The proof says that there is no solution, and a search finds none. But its reason is wrong, since $\mathbb{Z}[\sqrt{-5}]$ has no unique factorization either. T1 found two factorizations of $6$ there (T1, @exr:sqs-sqrt-minus-5), and ideals explain them too.

::: example ex:idfn-six (The two factorizations of 6)
Let $\alpha = 1 + \sqrt{-5}$ and $\alpha' = 1 - \sqrt{-5}$, so $6 = 2 \cdot 3 = \alpha\alpha'$. Put
$$ \mathfrak{p}_2 = (2, \alpha), \qquad \mathfrak{p}_3 = (3, \alpha), \qquad \mathfrak{p}_3' = (3, \alpha') . $$
Then $\mathfrak{p}_2\mathfrak{p}_3 = (6, 2\alpha, 3\alpha, \alpha^2)$. All generators are multiples of $\alpha$, and $3\alpha - 2\alpha = \alpha$. So $\mathfrak{p}_2\mathfrak{p}_3 = (\alpha)$. The conjugate of $\mathfrak{p}_2$ is $(2, \alpha') = \mathfrak{p}_2$, since $\alpha' = 2 - \alpha$. So $\mathfrak{p}_2\mathfrak{p}_3' = (\alpha')$. By A7, @prop:dede-quadratic-primes, $\mathfrak{p}_2^2 = (2)$ and $\mathfrak{p}_3\mathfrak{p}_3' = (3)$. Both factorizations of $6$ are groupings of $\mathfrak{p}_2\,\mathfrak{p}_2\,\mathfrak{p}_3\,\mathfrak{p}_3'$.
:::

Why does the step after @eq:idfn-cube fail for $-26$ and do no harm for $-5$? The answer is a finite group that belongs to the field. It has order $6$ for $\sqrt{-26}$ and order $2$ for $\sqrt{-5}$, and only $6$ is divisible by $3$. The next sections make this precise, and @sec:idfn-equations then returns to both equations.

::: check chk:idfn-opening
1. Show that $\mathfrak{q} = (3, 2 - \sqrt{-26})$.
2. The ideal $\mathfrak{q}^2\mathfrak{q}'$ is a third way to group three of the six ideals behind $27$. Is it principal?
3. The numbers $3$ and $7$ are irreducible in $\mathbb{Z}[\sqrt{-5}]$, and $21 = 3 \cdot 7 = (4 + \sqrt{-5})(4 - \sqrt{-5})$. Compute $(3, 4 + \sqrt{-5})(7, 4 + \sqrt{-5})$.
:::
