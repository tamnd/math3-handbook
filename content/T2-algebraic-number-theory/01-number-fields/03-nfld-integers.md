---
title: The ring of integers
---

The integers of $\mathbb{Q}$ are the rational roots of monic polynomials with integer coefficients: a fraction in lowest terms that is such a root has the denominator $1$. A7 made this property into a definition for any ring extension. We take it over.

::: definition def:nfld-ring-of-integers (Ring of integers)
Let $K$ be a number field. The **ring of integers** $\mathcal{O}_K$ of $K$ is the [[integral-closure|integral closure]] of $\mathbb{Z}$ in $K$. Its elements are the $\alpha \in K$ with $g(\alpha) = 0$ for some monic polynomial $g \in \mathbb{Z}[x]$. We call them the integers of $K$.
:::

::: lean def:nfld-ring-of-integers
:::

A complex number that is a root of a monic polynomial in $\mathbb{Z}[x]$ is often called an algebraic integer. So $\sqrt 2$, $i$, $\zeta_5$ and $\sqrt 2 + \sqrt 3$ are algebraic integers, by the polynomials of the last section. The property of $\alpha$ does not depend on the field $K$ that contains it. To avoid doubt, the elements of $\mathbb{Z}$ are also called rational integers.

It is not obvious from the definition that the sum of two integers is an integer. For $\sqrt 2 + \sqrt[3]{2}$ we would need a monic polynomial, and @exr:nfld-resultant-sum finds one of degree $6$. The theory of A7 does it for all pairs at once: by A7, @prop:intx-tower, the elements of $K$ that are integral over $\mathbb{Z}$ form a subring of $K$. So $\mathcal{O}_K$ is a ring.

## The test

There are many polynomials with the root $\alpha$. It is enough to look at one.

::: proposition prop:nfld-minimal-polynomial (The minimal polynomial decides)
An element $\alpha$ of a number field $K$ is in $\mathcal{O}_K$ exactly when its minimal polynomial over $\mathbb{Q}$ has integer coefficients.
:::

::: proof
If $m_\alpha \in \mathbb{Z}[x]$, then $m_\alpha$ is a monic polynomial with integer coefficients and the root $\alpha$, so $\alpha \in \mathcal{O}_K$. Conversely, $\mathbb{Z}$ is a unique factorization domain, so it is integrally closed (A7, @prop:intx-ufd-normal). Then A7, @lem:intx-minpoly, says that the minimal polynomial of an element integral over $\mathbb{Z}$ lies in $\mathbb{Z}[x]$.
:::

::: lean prop:nfld-minimal-polynomial
:::

@exr:nfld-minpoly proves the second half from Gauss's lemma, without A7. The proposition gives a test that a program can run: find $m_\alpha$ by @alg:nfld-arithmetic, and look at its denominators. For $\alpha = \sqrt 2/2$ the minimal polynomial is $x^2 - \tfrac12$, so $\alpha$ is not an integer.

::: proposition prop:nfld-fractions (Integers and fractions)
Let $K$ be a number field.

1. $\mathcal{O}_K \cap \mathbb{Q} = \mathbb{Z}$.
2. Each $\alpha \in K$ is $\beta/m$ with $\beta \in \mathcal{O}_K$ and a positive integer $m$. So $K$ is the field of fractions of $\mathcal{O}_K$, and $K = \mathbb{Q}(\theta)$ for some $\theta \in \mathcal{O}_K$.
3. An element of $K$ that is integral over $\mathcal{O}_K$ is in $\mathcal{O}_K$.
4. Every nonzero ideal of $\mathcal{O}_K$ contains a positive integer.
:::

::: proof
1. The minimal polynomial of $c \in \mathbb{Q}$ is $x - c$, so the claim is @prop:nfld-minimal-polynomial.
2. The first claim is A7, @lem:intx-denominators, for $A = \mathbb{Z}$; if the integer there is negative, change its sign. If $K = \mathbb{Q}(\alpha)$ and $\alpha = \beta/m$, then $K = \mathbb{Q}(\beta)$.
3. This is A7, @prop:intx-tower, part 4, for $\mathbb{Z} \subseteq \mathcal{O}_K \subseteq \mathcal{O}_K[\alpha]$.
4. Let $\beta \neq 0$ be in the ideal $I$, with the minimal polynomial $x^d + a_1x^{d-1} + \dots + a_d$. All $a_i$ are in $\mathbb{Z}$, and $a_d \neq 0$, since the polynomial is irreducible and $\beta \neq 0$. Then $a_d = -\beta(\beta^{d-1} + a_1\beta^{d-2} + \dots + a_{d-1})$ lies in $\beta\mathcal{O}_K \subseteq I$, and so does $\lvert a_d \rvert$.
:::

::: lean prop:nfld-fractions
:::

::: pitfall pit:nfld-monic (Look at the minimal polynomial, not at the size of the denominators)
The number $(1 + \sqrt 5)/2$ is an integer, though its form has a denominator. The number $(1 + \sqrt 3)/2$ is not an integer, though it looks the same. A polynomial with integer coefficients that is not monic proves nothing: $\tfrac12$ is a root of $2x - 1$. And one monic polynomial with a fraction as a coefficient does not prove that $\alpha$ is no integer. The number $1$ is a root of $(x - 1)(x - \tfrac12)$. Only the minimal polynomial decides.
:::

Part 1 of the proposition is the reason for the word integer: a rational number that is an integer of a larger field is an integer in the old sense. By part 3 nothing is missing in $\mathcal{O}_K$.

## Quadratic fields

Every quadratic field is $\mathbb{Q}(\sqrt d)$ for one squarefree integer $d \neq 0, 1$. A7, @prop:intx-quadratic, found the integers.

::: example ex:nfld-quadratic (Integers of quadratic fields)
Let $d \neq 0, 1$ be squarefree. The ring of integers of $\mathbb{Q}(\sqrt d)$ is $\mathbb{Z} + \mathbb{Z}\omega$ with
$$ \omega = \begin{cases} \sqrt d & \text{if } d \equiv 2, 3 \pmod 4, \\ (1 + \sqrt d)/2 & \text{if } d \equiv 1 \pmod 4. \end{cases} $$ {#eq:nfld-omega}
So $\mathbb{Z}[i]$, $\mathbb{Z}[\sqrt{-2}]$, $\mathbb{Z}[\sqrt{-5}]$ and $\mathbb{Z}[\sqrt{10}]$ are rings of integers. Since $-26 \equiv 2 \pmod 4$, so is $\mathbb{Z}[\sqrt{-26}]$, which answers the first question of @sec:nfld-opening. For $d = -23 \equiv 1 \pmod 4$ the integers are $a + b(1 + \sqrt{-23})/2$, and $\omega$ is a root of $x^2 - x + 6$.
:::

For $d \equiv 1 \pmod 4$ the ring $\mathbb{Z}[\sqrt d]$ is too small. @fig:nfld-rings shows it for $d = -3$: half of the integers are missing. @fig:nfld-lattices shows the two shapes that the lattice of integers has for $d < 0$, a rectangular one and one whose rows are shifted by one half.

::: figure fig:nfld-rings {fig=t2-nfld-rings width=0.75}
The integers of $\mathbb{Q}(\sqrt{-3})$, with $\omega = (1 + \sqrt{-3})/2$. The filled points are $\mathbb{Z}[\sqrt{-3}]$, and the hollow points are the integers that it misses. The shaded cell of $\mathbb{Z}[\sqrt{-3}]$ has twice the area of the cell with the sides $1$ and $\omega$.
:::

::: figure fig:nfld-lattices {fig=t2-nfld-lattices width=0.95}
The integers of $\mathbb{Q}(\sqrt{-5})$ and of $\mathbb{Q}(\sqrt{-23})$ in the complex plane, at the same scale, each with the cell of the basis $1, \omega$ of @eq:nfld-omega.
:::

## A cubic integer that hides

In $\mathbb{Q}(\sqrt[3]{2})$ and in $\mathbb{Q}(\sqrt[3]{10})$ the numbers $u + v\theta + w\theta^2$ with $u, v, w \in \mathbb{Z}$ are integers. Are there more?

::: example ex:nfld-cbrt10 (An integer with the denominator 3)
Let $\theta = \sqrt[3]{10}$ and $b = (1 + \theta + \theta^2)/3$. By @ex:nfld-cbrt10-inverse, $b = 3/(\theta - 1)$, so $\theta = 1 + 3/b = (b + 3)/b$. Cubing gives $(b + 3)^3 = 10b^3$, that is, $9b^3 - 9b^2 - 27b - 27 = 0$, so $b$ is a root of
$$ x^3 - x^2 - 3x - 3 . $$
So $b$ is an integer of $\mathbb{Q}(\sqrt[3]{10})$, in spite of its denominator.
:::

The number $b$ and the ring $\mathbb{Z}[\theta]$ generate a larger ring. The products are
$$ b\theta = b + 3, \qquad b^2 = b + 2 + \theta, \qquad \theta^2 = 3b - 1 - \theta . $$ {#eq:nfld-cbrt10-products}
The first follows from $b(\theta - 1) = 3$. Dividing $b^3 - b^2 - 3b - 3 = 0$ by $b$ gives $b^2 = b + 3 + 3/b$, and $3/b = \theta - 1$. The third is the definition of $b$. So the sums $u + v\theta + wb$ with integers $u, v, w$ form a ring $R$. As a group, $R$ contains $\mathbb{Z}[\theta]$ with index $3$: the number $u + v\theta + wb$ is in $\mathbb{Z}[\theta]$ exactly when $3 \mid w$. @fig:nfld-cubic-integer draws the two lattices.

::: figure fig:nfld-cubic-integer {fig=t2-nfld-cubic-integer width=0.95}
The number $u + v\theta + w\theta^2$ of $\mathbb{Q}(\sqrt[3]{10})$ drawn as the point $(u, v, w)$. Left: a cell of $\mathbb{Z}[\theta]$ and the two points $b$ and $2b$ that the ring $R$ adds on its diagonal. Right: the same points seen along the $w$-axis. The filled points are $\mathbb{Z}[\theta]$, and next to each added point is the fractional part of its coordinate $w$.
:::

Does $R$ contain all integers of the field? We need a tool that tells when a list of integers is complete. Chapter 2 builds it, and shows that $R$ is the whole ring of integers of $\mathbb{Q}(\sqrt[3]{10})$, and that $\mathbb{Q}(\sqrt[3]{2})$ has no integers outside $\mathbb{Z}[\sqrt[3]{2}]$.

::: check chk:nfld-integers
1. Which of $\sqrt 7/2$, $(3 + \sqrt{-7})/2$ and $(1 + i)/\sqrt 2$ are algebraic integers?
2. Find a positive integer in the ideal of $\mathbb{Z}[\sqrt{-5}]$ generated by $1 + \sqrt{-5}$.
3. Write $b\theta^2$ as $u + v\theta + wb$, with the notation of @ex:nfld-cbrt10.
:::
