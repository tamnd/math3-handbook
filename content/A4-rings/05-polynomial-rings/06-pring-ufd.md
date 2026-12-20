---
title: R[x] is a UFD
---

The ring $\mathbb{Z}[x]$ is not a PID, since the ideal $(2, x)$ is not principal (@exr:pring-two-x). So the chain of Chapter 4, Euclidean domain to PID to UFD, cannot show that $\mathbb{Z}[x]$ has unique factorization. Gauss's lemma gives a direct proof. It works for $R[x]$ over every UFD $R$, and by induction for polynomials in several variables.

As before, $R$ is a UFD and $K = \operatorname{Frac} R$. By @cor:ufd-polynomial-field, $K[x]$ is a PID, so it is a UFD, and its irreducible elements are prime (@prop:ufd-ufd-irreducible-prime). The proof moves this fact from $K[x]$ down to $R[x]$.

## The irreducible elements of R[x]

::: proposition prop:pring-irreducibles (The irreducible elements of R[x])
An element of $R[x]$ is irreducible exactly when it is of one of two kinds:

1. a constant $p \in R$ that is irreducible in $R$;
2. a primitive polynomial of degree at least $1$ that is irreducible in $K[x]$.

Each element of both kinds is prime in $R[x]$.
:::

::: proof
Let $f$ be irreducible in $R[x]$. If $\deg f = 0$, then $f = p \in R$. A factorization $p = ab$ in $R$ is also one in $R[x]$, and the units of $R[x]$ are those of $R$ (@prop:pring-units). So $p$ is irreducible in $R$. If $\deg f \geq 1$, write $f = \operatorname{cont}(f) f_1$. The factor $f_1$ is not a unit, since it has degree at least $1$. So $\operatorname{cont}(f)$ is a unit, and $f$ is primitive. Then $f$ is irreducible in $K[x]$ by @prop:pring-irreducible-over-fraction-field.

Conversely, let $p \in R$ be irreducible in $R$, and let $p = gh$ in $R[x]$. The degrees add up to $0$ (@prop:pring-degree), so $g$ and $h$ lie in $R$, and one of them is a unit. Elements of kind 2 are irreducible in $R[x]$ by @prop:pring-irreducible-over-fraction-field.

Now we show that each element is prime. Let $p \in R$ be irreducible. It is prime in $R$ by @prop:ufd-ufd-irreducible-prime. A constant divides a polynomial in $R[x]$ exactly when it divides the content. If $p \mid gh$ in $R[x]$, then $p$ divides $\operatorname{cont}(gh) \sim \operatorname{cont}(g) \operatorname{cont}(h)$ (@prop:pring-content-product). So $p$ divides $\operatorname{cont}(g)$ or $\operatorname{cont}(h)$, and then $p \mid g$ or $p \mid h$.

Let $f$ be of kind 2, and let $f \mid gh$ in $R[x]$. Then $f \mid gh$ in $K[x]$, where $f$ is irreducible and so prime. So $f$ divides $g$ or $h$ in $K[x]$, say $g$. Since $f$ is primitive, $f$ divides $g$ in $R[x]$ by @lem:pring-divides-primitive.
:::

::: lean prop:pring-irreducibles
:::

In $\mathbb{Z}[x]$ the irreducible elements are the primes $\pm 2, \pm 3, \pm 5, \dots$ and the primitive polynomials that are irreducible over $\mathbb{Q}$, such as $x + 1$, $2x + 3$ and $x^2 + 1$. The polynomial $2x + 2$ is neither kind.

## The theorem

::: theorem thm:pring-ufd (R[x] is a UFD)
If $R$ is a UFD, then $R[x]$ is a UFD.
:::

::: proof
The ring $R[x]$ is a domain (@prop:pring-degree). By @prop:ufd-prime-criterion and @prop:pring-irreducibles, it is enough to show that every nonzero nonunit $f$ of $R[x]$ is a product of irreducible elements.

Write $f = c f_1$ with $c = \operatorname{cont}(f)$ and $f_1$ primitive. If $c$ is not a unit, it is a product of irreducible elements of $R$, and these are irreducible in $R[x]$. It remains to factor $f_1$ when $\deg f_1 \geq 1$. We use induction on the degree. If $f_1$ is irreducible, we are done. Otherwise $f_1 = gh$ with $g$ and $h$ not units. Neither factor is a constant: a constant factor divides all coefficients of $f_1$, so it is a unit, since $f_1$ is primitive. So $g$ and $h$ have degree at least $1$ and less than $\deg f_1$. Both are primitive, since a prime dividing all coefficients of $g$ divides all coefficients of $f_1$. By induction, $g$ and $h$ are products of irreducibles, and so is $f_1$.
:::

::: lean thm:pring-ufd
:::

The proof also says how to factor $f$ in $R[x]$. Factor the content in $R$, and factor the primitive part in $K[x]$. Then rescale the factors over $K$ to primitive polynomials over $R$, as in @prop:pring-irreducible-over-fraction-field.

::: example ex:pring-ufd-factor (A factorization in Z[x])
Let $f = 4x^4 - 4$. Its content is $4 = 2 \cdot 2$, and its primitive part is $x^4 - 1 = (x - 1)(x + 1)(x^2 + 1)$. The quadratic factor has degree $2$ and no rational root, since $x^2 + 1 > 0$, so it is irreducible over $\mathbb{Q}$. So
$$ 4x^4 - 4 = 2 \cdot 2 \cdot (x - 1)(x + 1)(x^2 + 1) $$
is the factorization of $f$ into irreducible elements of $\mathbb{Z}[x]$. Another factorization, such as $(-2) \cdot 2 \cdot (1 - x)(x + 1)(x^2 + 1)$, differs from it only by units $\pm 1$ and the order of the factors.
:::

## Several variables

Since $R[x, y] = R[x][y]$ (@sec:pring-several), the theorem applies again.

::: corollary cor:pring-z-ufd (Polynomial rings that are UFDs)
If $R$ is a UFD, then $R[x_1, \dots, x_n]$ is a UFD for every $n$. In particular, $\mathbb{Z}[x_1, \dots, x_n]$ and $F[x_1, \dots, x_n]$ for a field $F$ are UFDs. The rings $\mathbb{Z}[x]$ and $F[x, y]$ are UFDs that are not PIDs.
:::

::: proof
Use induction on $n$, with $R[x_1, \dots, x_n] = R[x_1, \dots, x_{n-1}][x_n]$ and @thm:pring-ufd. The ring $\mathbb{Z}$ is a UFD by F1, and a field is a UFD with no nonzero nonunits. The ideals $(2, x)$ of $\mathbb{Z}[x]$ and $(x, y)$ of $F[x, y]$ are not principal (@exr:pring-two-x and @prop:pring-not-principal).
:::

::: lean cor:pring-z-ufd
:::

@fig:pring-hierarchy places these rings in the chain of Chapter 4. In a UFD that is not a PID, gcds still exist, but Bézout's identity can fail. In $\mathbb{Z}[x]$, $\gcd(2, x) = 1$, but $1$ is not in the ideal $(2, x)$, so $1 \neq 2g + xh$ for all $g$ and $h$ in $\mathbb{Z}[x]$.

::: figure fig:pring-hierarchy {fig=a4-pring-hierarchy width=0.85}
The chain of classes of domains from Chapter 4, with polynomial rings placed in it. Left: the nested classes, with $\mathbb{Z}$ and $F[x]$ among the Euclidean domains, and $\mathbb{Z}[x]$ and $F[x, y]$ among the UFDs that are not PIDs. Right: the arrows that @thm:pring-ufd draws from a UFD $R$ to $R[x]$ and from $R[x]$ to $R[x, y]$.
:::

::: example ex:pring-circle (An irreducible polynomial in two variables)
Let $f = x^2 + y^2 - 1$ in $\mathbb{R}[x, y] = \mathbb{R}[x][y]$. As a polynomial in $y$ over $R = \mathbb{R}[x]$, it is monic, so primitive. It has degree $2$ in $y$, so it is reducible over $K = \mathbb{R}(x)$ exactly when it has a root $y = r$ in $K$, that is, when $1 - x^2 = r^2$. A root would lie in $R$, by @cor:pring-rational-roots. But $1 - x^2 = (1 - x)(1 + x)$ has two different irreducible factors, each with exponent $1$, so it is not a square in the UFD $\mathbb{R}[x]$. So $f$ is irreducible in $\mathbb{R}[x, y]$, and the ideal $(x^2 + y^2 - 1)$ is prime.
:::

::: check chk:pring-ufd
1. Factor $6x^2 - 6$ into irreducible elements of $\mathbb{Z}[x]$.
2. Which of $3$, $3x$, $3x + 3$ and $3x + 1$ are irreducible in $\mathbb{Z}[x]$?
3. Show that $x - y$ is irreducible in $\mathbb{Q}[x, y]$.
:::
