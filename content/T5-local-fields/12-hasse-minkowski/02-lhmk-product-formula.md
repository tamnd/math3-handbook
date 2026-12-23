---
title: The product formula
---

For $a, b \in \mathbb{Q}^\times$ we have a sign $(a, b)_v$ for each place $v$. The table of @fig:lhmk-product has the signs of eight pairs. In each row the number of the signs $-1$ is $0$, $2$ or $4$.

::: figure fig:lhmk-product {fig=t5-lhmk-product width=0.9}
The symbols $(a, b)_v$ for eight pairs. A filled box is the value $-1$. No other place has the value $-1$ for these pairs. The number of filled boxes in each row is even.
:::

::: theorem thm:lhmk-product-formula (Product formula) {lean="none: the proof needs the formulas for the Hilbert symbol together with quadratic reciprocity, which this library has not stated yet"}
Let $a, b \in \mathbb{Q}^\times$. Then $(a, b)_v = 1$ for all places $v$ except finitely many, and
$$ \prod_v (a, b)_v = 1 . $$ {#eq:lhmk-product-formula}
The product goes over all primes and $v = \infty$.
:::

This is the **product formula for the Hilbert symbol**. Hilbert found it as the best form of the reciprocity law. The formula $\prod_v \lvert x \rvert_v = 1$ of @prop:padl-product has the same shape. Both say that the places of $\mathbb{Q}$ are not independent.

::: proof
*Finiteness.* If $p$ is odd and does not divide the numerators and denominators of $a$ and $b$, then both numbers are units of $\mathbb{Z}_p$, and @eq:lqfm-odd gives $(a, b)_p = 1$.

*Reduction.* At each place the symbol is multiplicative in $a$ and in $b$ (@thm:lqfm-symbol; over $\mathbb{R}$ this is clear from the signs). So both sides of @eq:lhmk-product-formula are multiplicative, and it is enough to take $a$ and $b$ from the set of generators $-1, 2, 3, 5, 7, \dots$ of $\mathbb{Q}^\times$. By @eq:lqfm-rules we have $(p, p)_v = (p, -1)_v$. So we may take $a \neq b$ unless $a = b = -1$. In the following cases we list the places where the value can be $-1$. We use @thm:lqfm-formulas with $e(u) = \frac{u - 1}2$ and $o(u) = \frac{u^2 - 1}8$. Let $p$ and $\ell$ be different odd primes.

1. $(-1, -1)_v$ is $-1$ for $v = \infty$ and for $v = 2$, since $e(-1)$ is odd. It is $1$ at all other places.
2. $(-1, 2)_v = 1$ at each place, because $z^2 = -x^2 + 2y^2$ has the zero $(1, 1, 1)$.
3. $(-1, p)_p = \left(\frac{-1}p\right)$ and $(-1, p)_2 = (-1)^{e(p)} = (-1)^{(p - 1)/2}$. The two signs are equal by the first supplement of @thm:qres-supplements. All other signs are $1$.
4. $(2, p)_p = \left(\frac2p\right)$ and $(2, p)_2 = (-1)^{o(p)} = (-1)^{(p^2 - 1)/8}$. They are equal by the second supplement.
5. $(p, \ell)_p = \left(\frac\ell p\right)$, $(p, \ell)_\ell = \left(\frac p\ell\right)$ and $(p, \ell)_2 = (-1)^{e(p)e(\ell)}$. The product is $1$ by @thm:rcp-reciprocity.

In each case the product over all places is $1$.
:::

We can read the proof backwards. If we know @eq:lhmk-product-formula from another source, then case 3 and case 4 are the two supplements, and case 5 is the reciprocity law. So the product formula contains the three laws of Gauss, and it needs no cases modulo $4$ or $8$. @fig:lhmk-reciprocity shows this for two pairs of primes. In a proof of class field theory one goes this way: T6 proves the product formula for each number field, and reciprocity laws come out.

::: figure fig:lhmk-reciprocity {fig=t5-lhmk-reciprocity width=0.95}
The symbols of two primes $p$ and $\ell$. The places $p$ and $\ell$ show the two Legendre symbols, and the place $2$ shows if both primes are $3$ modulo $4$. On the left $3$ and $7$, on the right $5$ and $7$. An even number of boxes is filled.
:::

::: example ex:lhmk-product (Two products)
1. The pair $(6, 35)$. At $2$: $6 = 2 \cdot 3$ and $35 \equiv 3 \pmod 8$. So $e(3)e(35) + o(35) = 1 + 1$ is even, and the sign is $1$. At $3$ the sign is $\left(\frac{35}3\right) = \left(\frac23\right) = -1$. At $5$ it is $\left(\frac65\right) = 1$, and at $7$ it is $\left(\frac67\right) = \left(\frac{-1}7\right) = -1$. The product is $1$.
2. The pair $(-1, -21)$. The four signs at $\infty$, $2$, $3$ and $7$ are $-1$. So $x^2 + z^2 = -21y^2$ has no zero at four places.
:::

::: corollary cor:lhmk-one-place (One place is free) {lean="none: the proof needs the product formula for the Hilbert symbol, which this library has not stated yet"}
Let $Q$ be a form of rank $3$ over $\mathbb{Q}$. The number of places $v$ such that $Q$ has no zero in $\mathbb{Q}_v$ is finite and even. If $Q$ has a zero in $\mathbb{Q}_v$ for all places $v$ except perhaps one, then it has a zero at this place too.
:::

::: proof
We may take $Q = \langle a, b, c \rangle$, by @thm:form-orthogonal-basis. By @eq:lqfm-ternary $Q$ has no zero in $\mathbb{Q}_v$ exactly if $(-ac, -bc)_v = -1$. By the theorem the number of these places is finite and even. An even number that is at most $1$ is $0$.
:::

So in @sec:lhmk-opening the place $2$ was free. We could also have saved a different place. For $\langle 5, 7, -13 \rangle$ the easiest way is to check $\infty$, $2$, $5$ and $7$ and to say nothing on $13$.

::: pitfall pit:lhmk-real-place (Do not forget the real place)
The product over the primes only is not always $1$. For $(-1, -1)$ the only prime with the sign $-1$ is $2$. If you count the bad primes of a conic and get an odd number, then either there is a mistake, or the conic has no real point. A second trap is the prime $2$. Its sign is not a Legendre symbol, and it can be $-1$ even if $a$ and $b$ are odd, as for $(3, 7)_2$.
:::

::: check chk:lhmk-product-formula
1. Compute all signs of $(10, 21)$ and check the product formula.
2. Find $\left(\frac{5}{103}\right)$ with the pair $(5, 103)$.
3. A conic has a point in $\mathbb{R}$ and in $\mathbb{Q}_p$ for all $p \neq 2, 3$. What can you say about the places $2$ and $3$?
:::
