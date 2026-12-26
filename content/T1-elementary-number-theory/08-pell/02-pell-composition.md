---
title: Composition of solutions
---

Brahmagupta's discovery is an identity. Multiplying out both sides checks it.

::: proposition prop:pell-composition (Brahmagupta's composition)
For all $x, y, u, v$ and $d$,
$$
(x^2 - d y^2)(u^2 - d v^2) = (xu + dyv)^2 - d(xv + yu)^2 .
$$
So if $(x, y)$ solves $x^2 - d y^2 = k$ and $(u, v)$ solves $u^2 - d v^2 = k'$, then $(xu + dyv, xv + yu)$ solves the equation with right side $kk'$.
:::

::: lean prop:pell-composition
:::

For $d = -1$ this is the identity for sums of two squares of @prop:sqs-brahmagupta. Composing the solution $(3, 2)$ of $x^2 - 2y^2 = 1$ with itself gives $(9 + 8, 6 + 6) = (17, 12)$, and composing again gives $(99, 70)$. So one solution gives infinitely many.

## Numbers of the form $x + y\sqrt d$

The identity is clearer in the ring $\mathbb{Z}[\sqrt d]$ of the numbers $x + y\sqrt d$ with integers $x$ and $y$. Since $\sqrt d$ is irrational, $x$ and $y$ are determined by the number. The conjugate of $\alpha = x + y\sqrt d$ is $\alpha' = x - y\sqrt d$, and its norm is
$$
N(\alpha) = \alpha \alpha' = x^2 - d y^2 .
$$
Conjugation respects sums and products, so $(\alpha\beta)' = \alpha'\beta'$. Then $N(\alpha\beta) = \alpha\beta\alpha'\beta' = N(\alpha) N(\beta)$, which is @prop:pell-composition again: $(x + y\sqrt d)(u + v\sqrt d) = (xu + dyv) + (xv + yu)\sqrt d$.

So a solution of Pell's equation is a number $\alpha \in \mathbb{Z}[\sqrt d]$ with $N(\alpha) = 1$. Its inverse is $\alpha^{-1} = \alpha'$, which lies in $\mathbb{Z}[\sqrt d]$ again. A product of two solutions is a solution, and $1 = 1 + 0\sqrt d$ is one. So the solutions form a group under multiplication: the numbers of norm 1 in $\mathbb{Z}[\sqrt d]$.

For $d = 2$ the solution $3 + 2\sqrt 2$ acts on the plane by
$$
(x, y) \mapsto (3x + 4y, 2x + 3y),
$$
the matrix of multiplication by $3 + 2\sqrt 2$. It keeps $x^2 - 2y^2$ fixed, so it moves the lattice points of the hyperbola $x^2 - 2y^2 = 1$ along it. @fig:pell-composition shows the orbit of $(1, 0)$. The inverse map $(x, y) \mapsto (3x - 4y, -2x + 3y)$ runs it backward.

::: figure fig:pell-composition {fig=t1-pell-composition width=0.7}
Multiplication by $3 + 2\sqrt 2$ moves each lattice point of $x^2 - 2y^2 = 1$ to the next one up the right branch: $(17, -12) \to (3, -2) \to (1, 0) \to (3, 2) \to (17, 12)$.
:::

## Signs and sizes

The four numbers $\pm x \pm y\sqrt d$ are $\alpha$, $\alpha'$, $-\alpha$ and $-\alpha'$, and all have the same norm. For $N(\alpha) = 1$ we have $\alpha' = 1/\alpha$. So for $\alpha \ne \pm 1$ exactly one of the four is at least 1. The sign pattern of $(x, y)$ follows from the size of $\alpha$.

::: lemma lem:pell-sizes (Size and sign)
Let $\alpha = x + y\sqrt d$ with $N(\alpha) = 1$. Then $\alpha > 1$ if and only if $x > 0$ and $y > 0$.
:::

::: proof
If $x, y > 0$, then $\alpha > x \geq 1$. Conversely, let $\alpha > 1$. Then $0 < \alpha' = 1/\alpha < 1$. So $x = (\alpha + \alpha')/2 > 0$ and $y = (\alpha - \alpha')/(2\sqrt d) > 0$.
:::

Among the positive solutions, $x = \sqrt{1 + d y^2}$ grows with $y$. So $\alpha = x + y\sqrt d$ grows with $y$ too, and the order by size of $\alpha$ is the order by $y$.

::: check chk:pell-composition
1. Compose $(2, 1)$ with itself for $d = 3$, and check the result.
2. Find $(3 + 2\sqrt 2)^{-1}$ and $(3 + 2\sqrt 2)^3$.
3. Compose the solution $(1, 1)$ of $x^2 - 2y^2 = -1$ with itself. What does it solve?
:::
