---
title: Two columns
---

Here is the dictionary between the two global fields.

| Numbers | Polynomials |
| --- | --- |
| the ring $\mathbb{Z}$ | the ring $A = \mathbb{F}_q[t]$ |
| the field $\mathbb{Q}$ | the field $F = \mathbb{F}_q(t)$ |
| the units $\pm1$ | the units $\mathbb{F}_q^\times$ |
| a positive number | a monic polynomial |
| a prime number $p$ | a monic irreducible polynomial $P$ |
| $\lvert n \rvert$, the number of elements of $\mathbb{Z}/n$ | $\lvert a \rvert = q^{\deg a}$, the number of elements of $A/(a)$ |
| $\mathbb{R}$ | $F_\infty = \mathbb{F}_q((1/t))$ |
| $\mathbb{Q}_p$ | $F_P \cong \mathbb{F}_{q^d}((X))$ with $d = \deg P$ |

**What is the same?** Each nonzero element is a unit times a product of primes. The completions are locally compact, and the product of all normalized absolute values of an element is $1$ (@prop:labs-product-formula). In both columns, $\lvert ab \rvert = \lvert a \rvert\lvert b \rvert$.

**What is easier?** There is no archimedean place. A polynomial has a derivative, and $\lvert a + b \rvert \leq \max(\lvert a \rvert, \lvert b \rvert)$ makes sums harmless. We can also count without an error term.

::: example ex:lpos-primes (Counting primes)
There are exactly $q^n$ monic polynomials $a$ with $\lvert a \rvert = q^n$. For the numbers from $x$ to $2x$ such a count has a rounding error. Let $q = 3$. The monic polynomials of degree $2$ are nine. Three of them are squares of $t$, $t + 1$ and $t + 2$, and three are products of two different ones. So three are irreducible:
$$ t^2 + 1 , \qquad t^2 + t + 2 , \qquad t^2 + 2t + 2 . $$
In general there are $\frac{q^2 - q}2$ monic irreducible polynomials of degree $2$. @sec:lpos-zeta counts them in each degree. For prime numbers, each formula of this kind has an error term or infinitely many terms.
:::

**What is new?** The field $F$ has characteristic $p$, and $x \mapsto x^p$ is a homomorphism. Three facts follow at once.

1. $\mathbb{F}_q((t))$ has an element without a $p$-th root whose adjunction gives an inseparable extension.
2. The equation $y^p - y = a$ takes the place of $y^p = a$, and it has infinitely many essentially different right sides.
3. The series $\sum \frac{x^n}{n!}$ makes no sense, and there is no logarithm. We saw in @sec:lcdv-units that the group of units with $u \equiv 1$ is much larger than a lattice.

::: example ex:lpos-seven-or-more (Seven quadratic extensions, or infinitely many)
The field $\mathbb{Q}_2$ has seven quadratic extensions, one for each class of $\mathbb{Q}_2^\times/\mathbb{Q}_2^{\times2}$ except the class of $1$. They have the exponents $0, 2, 2, 3, 3, 3, 3$ of the different (@ex:ldif-seven-quadratic). The field $\mathbb{F}_2((t))$ has the same residue field. The roots of
$$ y^2 + y = t^{-1} , \qquad y^2 + y = t^{-3} , \qquad y^2 + y = t^{-5} , \qquad \dots $$
give quadratic extensions with the exponents $2, 4, 6, \dots$ by @ex:ldif-characteristic-p. So no two of them are equal, and there is no end.
:::

::: check chk:lpos-opening
1. How many elements has $A/(t^3 + t)$ for $q = 3$? How many of them are units?
2. Find all $f \in \mathbb{F}_5(t)^\times$ that have the absolute value $1$ at all places except possibly at $t$ and $\infty$. What is the analog for $\mathbb{Q}$ with the places $5$ and $\infty$?
3. Give a polynomial $a \in \mathbb{F}_p[t]$ with the derivative $0$ that is not constant. Which polynomials in $\mathbb{F}_p[t]$ have the derivative $0$?
:::
