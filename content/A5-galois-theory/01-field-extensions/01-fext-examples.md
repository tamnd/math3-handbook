---
title: Four fields to compute in
---

Here is a problem from school algebra: write $1/(1 + \sqrt 2 + \sqrt 3)$ with no root in the denominator. One conjugate does not clear all the roots, but two in a row do. First multiply above and below by $1 + \sqrt 2 - \sqrt 3$. The denominator becomes $(1 + \sqrt 2)^2 - 3 = 2\sqrt 2$, so
$$ \frac{1}{1 + \sqrt 2 + \sqrt 3} = \frac{1 + \sqrt 2 - \sqrt 3}{2\sqrt 2} = \frac{\sqrt 2 + 2 - \sqrt 6}{4} . $$ {#eq:fext-rationalize}
The answer is a rational combination of $1$, $\sqrt 2$, $\sqrt 3$ and $\sqrt 6$. This section shows why such an answer always exists. It looks at four fields, each built from the rationals or from $\mathbb{F}_2$ by one or two new elements, and it computes in each of them by hand.

## The field Q(√2)

A2 showed that the real numbers $a + b\sqrt 2$ with $a, b \in \mathbb{Q}$ form a field $\mathbb{Q}(\sqrt 2)$ (A2, @ex:fld-q-sqrt2). Sums and products stay in the set, by
$$ (a + b\sqrt 2)(c + d\sqrt 2) = (ac + 2bd) + (ad + bc)\sqrt 2 , $$
and the conjugate $a - b\sqrt 2$ gives the inverse:
$$ \frac{1}{a + b\sqrt 2} = \frac{a - b\sqrt 2}{a^2 - 2b^2} . $$
The denominator $a^2 - 2b^2$ is zero only for $a = b = 0$, because $\sqrt 2$ is irrational. For example $1/(3 + 2\sqrt 2) = 3 - 2\sqrt 2$, since $9 - 8 = 1$. Each element has only one such form: if $a + b\sqrt 2 = 0$ with $b \neq 0$, then $\sqrt 2 = -a/b$ would be rational. So $1$ and $\sqrt 2$ form a basis of $\mathbb{Q}(\sqrt 2)$ over $\mathbb{Q}$, and the grid of @fig:fext-opening is a picture of this basis. The number $a^2 - 2b^2$ is the norm of $a + b\sqrt 2$ that A4 used for $\mathbb{Z}[\sqrt 2]$ (A4, @sec:idom-quadratic). @sec:fext-compute gives every field of this chapter a norm.

## The field Q(√2, √3)

Now add $\sqrt 3$. The set $\mathbb{Q}(\sqrt 2, \sqrt 3)$ of the numbers
$$ a + b\sqrt 2 + c\sqrt 3 + d\sqrt 6, \qquad a, b, c, d \in \mathbb{Q}, $$
is closed under sums, and under products by the table $\sqrt 2 \cdot \sqrt 3 = \sqrt 6$, $\sqrt 2 \cdot \sqrt 6 = 2\sqrt 3$, $\sqrt 3 \cdot \sqrt 6 = 3\sqrt 2$, together with the squares $2$, $3$ and $6$. The answer @eq:fext-rationalize says that the inverse of $1 + \sqrt 2 + \sqrt 3$ is in the set. @ex:fext-inverse-sqrt23 shows that every nonzero element has an inverse in the set.

::: example ex:fext-inverse-sqrt23 (Inverses in two steps)
Write an element as $u + v\sqrt 3$ with $u = a + b\sqrt 2$ and $v = c + d\sqrt 2$ in $\mathbb{Q}(\sqrt 2)$. Then
$$ (u + v\sqrt 3)(u - v\sqrt 3) = u^2 - 3v^2 , $$
which lies in $\mathbb{Q}(\sqrt 2)$, and the inverse of $u^2 - 3v^2$ comes from the formula for $\mathbb{Q}(\sqrt 2)$ above. This works when $u^2 - 3v^2 \neq 0$. If $u^2 = 3v^2$ with $v \neq 0$, then $\sqrt 3 = \pm u/v$ would lie in $\mathbb{Q}(\sqrt 2)$, and A2 showed that it does not (A2, @ex:fld-tower-sqrt2-sqrt3). Indeed, from $(a + b\sqrt 2)^2 = 3$ it follows that $2ab = 0$ and $a^2 + 2b^2 = 3$, so $3$ or $6$ would be the square of a rational. For $1 + \sqrt 2 + \sqrt 3$ we have $u = 1 + \sqrt 2$ and $v = 1$, so $u^2 - 3v^2 = 2\sqrt 2$, the denominator of @eq:fext-rationalize.
:::

So $\sqrt 3$ is new over $\mathbb{Q}(\sqrt 2)$, and the four numbers $1$, $\sqrt 2$, $\sqrt 3$, $\sqrt 6$ are a basis of $\mathbb{Q}(\sqrt 2, \sqrt 3)$ over $\mathbb{Q}$: a combination $u + v\sqrt 3$ that is zero has $v = 0$ (else $\sqrt 3 = -u/v$), and then $u = 0$. The field is a space of dimension 4 over $\mathbb{Q}$, and a space of dimension 2 over $\mathbb{Q}(\sqrt 2)$.

## The field Q(∛2)

Let $\theta = \sqrt[3]{2}$ be the real cube root of 2, and let $\mathbb{Q}(\theta)$ be the set of the numbers $a + b\theta + c\theta^2$ with rational $a$, $b$, $c$. The products follow from $\theta^3 = 2$:
$$ \theta \cdot \theta^2 = 2, \qquad \theta^2 \cdot \theta^2 = 2\theta . $$
Inverses need more than a conjugate. To invert $1 + \theta + \theta^2$, recall the identity $(\theta - 1)(\theta^2 + \theta + 1) = \theta^3 - 1 = 1$. So
$$ \frac{1}{1 + \sqrt[3]{2} + \sqrt[3]{4}} = \sqrt[3]{2} - 1 . $$ {#eq:fext-cbrt-inverse}
In general there is no factor to guess, and @sec:fext-compute inverts by the extended Euclidean algorithm. The numbers $1$, $\theta$, $\theta^2$ are a basis over $\mathbb{Q}$. If $a + b\theta + c\theta^2 = 0$ with $(a, b, c) \neq 0$, then $\theta$ would be a root of a polynomial of degree at most 2 over $\mathbb{Q}$, and @ex:fext-cbrt2-degree shows that it is not. The field $\mathbb{Q}(\theta)$ has degree 3 over $\mathbb{Q}$, and it lies in $\mathbb{R}$. The other two cube roots of 2 are $\omega\theta$ and $\omega^2\theta$, with $\omega$ below (@fig:fext-cube-roots), and they are not real. So they are not in $\mathbb{Q}(\theta)$.

::: figure fig:fext-cube-roots {fig=a5-fext-cube-roots width=0.6}
The three cube roots of 2 in the complex plane, at the corners of an equilateral triangle on the circle of radius $\sqrt[3]{2}$. Only $\theta = \sqrt[3]{2}$ is real. The field $\mathbb{Q}(\theta)$ lies in $\mathbb{R}$, so it contains neither $\omega\theta$ nor $\omega^2\theta$, though all three have the same polynomial $x^3 - 2$.
:::

## The fields Q(i) and Q(ω)

The Gaussian rationals $\mathbb{Q}(i) = \{a + bi : a, b \in \mathbb{Q}\}$ are the complex numbers with rational real and imaginary parts. They form a field, with $1/(a + bi) = (a - bi)/(a^2 + b^2)$.

Let $\omega = (-1 + \sqrt{-3})/2 = e^{2\pi i/3}$, a root of $x^2 + x + 1$, so that $\omega^2 = -1 - \omega$ and $\omega^3 = 1$. The set $\mathbb{Q}(\omega)$ of the numbers $a + b\omega$ is closed under products:
$$ (a + b\omega)(c + d\omega) = ac + (ad + bc)\omega + bd\omega^2 = (ac - bd) + (ad + bc - bd)\omega . $$
The conjugate of $a + b\omega$ is $a + b\omega^2 = (a - b) - b\omega$, and $(a + b\omega)(a + b\omega^2) = a^2 - ab + b^2$, which is positive unless $a = b = 0$. So $\mathbb{Q}(\omega)$ is a field. Since $\sqrt{-3} = 2\omega + 1$, it is the field $\mathbb{Q}(\sqrt{-3})$. The roots of unity $i$ and $\omega$ return in Chapter 7, which builds the fields of all roots of unity.

## The field with four elements

The fourth field is finite. Let $\mathbb{F}_4 = \mathbb{F}_2[x]/(x^2 + x + 1)$, and let $\alpha$ be the class of $x$ (A4, @ex:rquo-f4). Its elements are $0$, $1$, $\alpha$ and $\alpha + 1$, and the one rule $\alpha^2 = \alpha + 1$ gives all products. @fig:fext-f4 shows the two tables. Here $1 + 1 = 0$, so $\mathbb{F}_4$ has characteristic 2. The basis $1$, $\alpha$ makes it a space of dimension 2 over $\mathbb{F}_2$, and so it has $2^2 = 4$ elements. The powers of $\alpha$ run through all three nonzero elements: $\alpha$, $\alpha^2 = \alpha + 1$, $\alpha^3 = 1$.

::: figure fig:fext-f4 {fig=a5-fext-f4 width=0.95}
The field $\mathbb{F}_4$. Left and middle: its addition and multiplication tables, with each cell shaded by its entry. Right: the three nonzero elements on a circle, each arrow a product by $\alpha$. The arrows close after three steps, since $\alpha^3 = 1$. So the nonzero elements form a cyclic group of order 3.
:::

## What the four fields have in common

Each of the four fields is built from a smaller field $K$, here $\mathbb{Q}$ or $\mathbb{F}_2$, by one or two new elements. Each one is a vector space over $K$ of finite dimension, with a basis of products of powers of the new elements. In each one a polynomial over $K$ gives the product: $x^2 - 2$ and $x^2 - 3$, $x^3 - 2$, $x^2 + 1$, $x^2 + x + 1$. And in each one, the inverse needs a computation: a conjugate, a factor of $\theta^3 - 1$, or a table. The rest of the chapter makes these three facts precise for any field.

::: check chk:fext-examples
1. Write $1/(1 - \sqrt 2)$ in the form $a + b\sqrt 2$.
2. In $\mathbb{Q}(\sqrt 2, \sqrt 3)$, compute $(\sqrt 2 + \sqrt 3)^2$ and $(\sqrt 2 + \sqrt 6)\sqrt 3$ in the basis $1$, $\sqrt 2$, $\sqrt 3$, $\sqrt 6$.
3. In $\mathbb{Q}(\sqrt[3]{2})$, compute $(1 + \sqrt[3]{2})^3$ in the basis $1$, $\sqrt[3]{2}$, $\sqrt[3]{4}$.
4. In $\mathbb{F}_4$, compute $(\alpha + 1)^2$ and the inverse of $\alpha$.
:::
