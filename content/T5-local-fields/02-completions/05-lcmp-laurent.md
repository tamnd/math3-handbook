---
title: Formal Laurent series
---

## A field without carries

Let $k$ be any field. A **formal Laurent series** over $k$ is a sum
$$ x = \sum_{i \geq m} a_it^i , \qquad m \in \mathbb{Z}, \; a_i \in k , $$
given by its coefficients. No convergence in $k$ is asked. We add two series by their coefficients, and the product has the coefficients $\sum_{i + j = n} a_ib_j$, which are finite sums. The set of these series is the ring $k((t))$, and $k[[t]]$ is the ring of those with $m = 0$ (@prop:acmp-power-series). For $x \neq 0$ let $v(x)$ be the smallest $i$ with $a_i \neq 0$. Then $v(xy) = v(x) + v(y)$, since the lowest coefficients multiply to an element that is not 0. Also $v(x + y) \geq \min(v(x), v(y))$. We fix a number $c > 1$ and put $\lvert x \rvert = c^{-v(x)}$ and $\lvert 0 \rvert = 0$.

::: proposition prop:lcmp-laurent-field (The field of formal Laurent series)
$k((t))$ is a complete field with a discrete valuation. Its ring of integers is $k[[t]]$, its residue field is $k$, and $t$ is a uniformizer. It is the completion of the field $k(t)$ of rational functions at the place of $t$.
:::

::: proof
*Completeness.* Let $(x_n)$ be a Cauchy sequence in $k((t))$. For each $i$ the coefficient of $t^i$ in $x_n$ is constant for large $n$, since $\lvert x_n - x_m \rvert < c^{-i}$ says that the coefficients up to $t^i$ agree. Let $a_i$ be this constant. The values $\lvert x_n \rvert$ are bounded, so there is an $m$ such that all coefficients below $t^m$ are 0. Then $x_n \to \sum_{i \geq m} a_it^i$.

*Inverses.* So $k[[t]]$ is complete, and @prop:lcmp-series and the formula @eq:lcmp-geometric hold in it, since their proofs use only the rules for $\lvert x \rvert$. Let $x \neq 0$. Then $x = at^m(1 - h)$ with $a \in k^\times$ and $\lvert h \rvert < 1$, and $x^{-1} = a^{-1}t^{-m}\sum_{n \geq 0} h^n$. So $k((t))$ is a field. The statements about $k[[t]]$, $k$ and $t$ follow from the definition of $v$.

*The completion.* A polynomial $g \neq 0$ in $k[t]$ has the same order at 0 as a polynomial and as a series. So the inclusion $k[t] \to k((t))$ extends to an embedding of $k(t)$ that keeps the absolute value of the place $t$. The sums $\sum_{m \leq i \leq n} a_it^i$ are in $k(t)$ and converge to $\sum_{i \geq m} a_it^i$. So $k(t)$ is dense, and @cor:lcmp-recognize gives the claim.
:::

Here $S = k$ is a set of representatives that is a field. The expansion of @thm:lcmp-expansion in $\pi = t$ is the series itself, and digits are added and multiplied without carries.

## The other places

For $a \in k$ the substitution $t \mapsto t - a$ is an automorphism of $k(t)$ over $k$. It takes the place of $t$ to the place of $t - a$. So the completion at $t - a$ is $k((t - a))$, the field of series in the variable $t - a$. In the same way $t \mapsto \frac1t$ takes the place of $t$ to the place at infinity, and the completion there is $k((\frac1t))$. An element of $k(t)$ has an expansion at each of these places.

::: example ex:lcmp-three-places (One function at three places)
Let $x = \frac{1}{1 - t}$ in $k(t)$. At $t = 0$ it is $1 + t + t^2 + \cdots$ At $t = 1$ it is $-(t - 1)^{-1}$, a series with one term and $v = -1$. At infinity put $u = \frac1t$. Then $x = \frac{u}{u - 1} = -(u + u^2 + u^3 + \cdots)$, and $v = 1$. The orders 0, $-1$, 1 have the sum 0, as the [[product-formula]] asks (@prop:labs-product-formula).
:::

At a place of a monic irreducible polynomial $P$ of degree $d > 1$ the digits are the polynomials of degree less than $d$, and they do have carries, as in @ex:lcmp-f9. In that example one can choose better digits.

::: example ex:lcmp-better-digits (The field $\mathbb{F}_9$ inside a completion)
Let $K$ be the completion of $\mathbb{F}_3(t)$ at $P = t^2 + 1$. The rule of @sec:lcmp-opening finds a square root $w \in \mathbb{F}_3[[P]]$ of $1 - P$ with constant term 1, because 2 is invertible in $\mathbb{F}_3$. Its first terms are $w = 1 + P + P^2 + \cdots$ Put $\iota = \frac tw$. Then
$$ \iota^2 = \frac{t^2}{w^2} = \frac{P - 1}{1 - P} = -1 . $$
So $K$ contains the field $\mathbb{F}_3(\iota) = \mathbb{F}_9$. Its nine elements $a + b\iota$ are a set of representatives, since $\iota \equiv t \pmod P$. With these digits there are no carries, and $K = \mathbb{F}_9((P))$. Chapter 4 proves that such a choice exists for each complete field of characteristic $p$ with a discrete valuation and a finite residue field.
:::

## Which series are rational functions

A rational number has digits that are periodic from some place on (@prop:padl-periodic). For series over a finite field the same holds, and the proof is shorter.

::: proposition prop:lcmp-rational (Rational series)
Let $k$ be a field and $x = \sum_{i \geq 0} a_it^i \in k[[t]]$.

1. $x \in k(t)$ exactly when there are $d \geq 1$, $c_1, \ldots, c_d \in k$ and $N \geq d$ with
$$ a_n = c_1a_{n - 1} + c_2a_{n - 2} + \cdots + c_da_{n - d} \qquad \text{for all } n \geq N . $$ {#eq:lcmp-recursion}
2. If $k$ is finite, then $x \in k(t)$ exactly when the sequence $(a_i)$ is periodic from some place on.
:::

::: proof
1. Let @eq:lcmp-recursion hold, and put $h = 1 - c_1t - \cdots - c_dt^d$. For $n \geq N$ the coefficient of $t^n$ in $hx$ is $a_n - c_1a_{n - 1} - \cdots - c_da_{n - d} = 0$. So $hx$ is a polynomial, and $x \in k(t)$.

Conversely let $x = \frac gh$ with polynomials $g$ and $h$ without a common factor. If $t$ divided $h$, then it would not divide $g$, and $v(x) < 0$. So $h(0) \neq 0$. Divide $g$ and $h$ by $h(0)$. Then $h = 1 - c_1t - \cdots - c_dt^d$, where $d \geq 1$ and some $c_i$ may be 0. For $n > \deg g$ and $n \geq d$ the coefficient of $t^n$ in $hx = g$ is 0, and this is @eq:lcmp-recursion.

2. If $a_{n + m} = a_n$ for all $n \geq N$, then @eq:lcmp-recursion holds with $d = m$, $c_m = 1$ and the other $c_i = 0$. Conversely, let @eq:lcmp-recursion hold. The $d$ elements $(a_{n - d}, \ldots, a_{n - 1})$ determine $a_n$, and so all later coefficients. There are only finitely many lists of $d$ elements of $k$. So the same list occurs for two numbers $n$, and from there on the sequence is periodic.
:::

For infinite $k$ part 2 is false: $\frac{1}{1 - 2t} = \sum 2^nt^n$ over $\mathbb{Q}$ is not periodic.

::: example ex:lcmp-fibonacci (Fibonacci numbers modulo $p$)
The coefficients of $x = \frac{1}{1 - t - t^2}$ satisfy $a_n = a_{n - 1} + a_{n - 2}$ with $a_0 = a_1 = 1$. They are the Fibonacci numbers in $k$. Over $\mathbb{F}_2$ they are $1, 1, 0, 1, 1, 0, \ldots$ with the period 3. So
$$ \frac{1}{1 - t - t^2} = (1 + t)(1 + t^3 + t^6 + \cdots) = \frac{1 + t}{1 + t^3} , $$
and indeed $1 + t^3 = (1 + t)(1 + t + t^2)$ in $\mathbb{F}_2[t]$. Over $\mathbb{F}_3$ the period is 8, and over $\mathbb{F}_5$ it is 20 (@fig:lcmp-laurent).

Now go back from digits to a function. Which element of $\mathbb{F}_2(t)$ has the coefficients $1, 0, 1, 1, 0, 1, 1, 0, 1, 1, \ldots$, where $0, 1, 1$ repeats? The part after the first 1 is $t(t + t^2)(1 + t^3 + \cdots)$. So
$$ x = 1 + \frac{t^2(1 + t)}{1 + t^3} = 1 + \frac{t^2}{1 + t + t^2} = \frac{1 + t}{1 + t + t^2} . $$
:::

::: figure fig:lcmp-laurent {fig=t5-lcmp-laurent width=0.95}
The first 24 coefficients of $\frac{1}{1 - t - t^2}$ over $\mathbb{F}_2$, $\mathbb{F}_3$ and $\mathbb{F}_5$. The shade of a cell shows its digit, and a bracket marks one period. The periods are 3, 8 and 20.
:::

## Two spaces that look the same

::: example ex:lcmp-homeomorphic ($\mathbb{Z}_2$ and $\mathbb{F}_2[[t]]$)
In both rings the digits are 0 and 1. The map
$$ \mathbb{Z}_2 \to \mathbb{F}_2[[t]] , \qquad \sum s_i2^i \mapsto \sum s_it^i $$
is a bijection by @thm:lcmp-expansion. By part 3 of the theorem it takes classes modulo $2^n$ to classes modulo $t^n$, so it is a homeomorphism. It even keeps distances, if we take $c = 2$ for the second ring. As metric spaces the two rings are the same. T2 showed that $\mathbb{Z}_2$ is homeomorphic to the Cantor set (@prop:padl-cantor), and so $\mathbb{F}_2[[t]]$ is too.

But no isomorphism of rings exists. In $\mathbb{F}_2[[t]]$ we have $1 + 1 = 0$, and in $\mathbb{Z}_2$ we have $1 + 1 = 2 \neq 0$. The additive groups are not isomorphic either, since $x + x = 0$ holds for all elements of only one of them.
:::

So the topology of $\mathcal{O}_K$ knows little about $K$. The carries make the difference. How a formula for the carries builds $\mathbb{Z}_p$ from $\mathbb{F}_p$ is the subject of Chapter 9.

::: check chk:lcmp-laurent
1. Find the expansion of $\frac{1}{t^2 - t}$ over $k$ at 0 and at infinity.
2. Is $1 + t + t^4 + t^9 + t^{16} + \cdots$ in $\mathbb{F}_2(t)$?
3. Which element of $\mathbb{F}_3(t)$ has the coefficients $1, 2, 1, 2, 1, 2, \ldots$?
:::
