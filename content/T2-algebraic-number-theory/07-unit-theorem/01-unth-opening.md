---
title: Units on a line
---

A unit of $\mathcal{O}_K$ is an element with an inverse in $\mathcal{O}_K$. By @prop:nrmd-units the units are the elements of $\mathcal{O}_K$ with norm $1$ or $-1$. They form a group $\mathcal{O}_K^{\times}$ under multiplication. We met them as a nuisance: an ideal $(\alpha)$ knows its generator only up to a unit, and a product of coprime integers that is an $m$-th power gives factors that are $m$-th powers only up to units (@sec:idfn-dedekind). To solve equations we need to know the units. How large can the group be?

In an imaginary quadratic field it is small. For $a + b\sqrt{-5}$ the norm is $a^2 + 5b^2$, and this is $1$ only for $a = \pm1$ and $b = 0$. The points of norm $1$ lie on an ellipse, and an ellipse contains finitely many lattice points. For $\sqrt2$ the ellipse becomes a pair of hyperbolas, and there the units never stop.

::: example ex:unth-root-two (The units of $\mathbb{Z}[\sqrt2]$)
Let $\eta = 1 + \sqrt2$. Its norm is $-1$, and its inverse is $\sqrt2 - 1$. So all $\pm\eta^k$ with $k \in \mathbb{Z}$ are units. We show that there are no others.

T1 describes the solutions of $x^2 - 2y^2 = 1$. The continued fraction of $\sqrt2$ has the period length $1$, so the least positive solution of $x^2 - 2y^2 = -1$ is $\eta$, and $\eta^2 = 3 + 2\sqrt2$ is the fundamental solution (@thm:pell-negative). The units of norm $1$ are therefore $\pm\eta^{2k}$ (@thm:pell-all-solutions). If $u$ is a unit of norm $-1$, then $u\eta$ has norm $1$, so $u\eta = \pm\eta^{2k}$ and $u = \pm\eta^{2k-1}$.
:::

So the units of $\mathbb{Z}[\sqrt2]$ are a sign and an exponent. The absolute value forgets the sign, and the logarithm turns the product into a sum:
$$ \log\lvert\pm\eta^k\rvert = k\log(1 + \sqrt2) = k \cdot 0.881\ldots . $$
These are the evenly spaced points of @fig:unth-opening. The conjugate $\eta' = 1 - \sqrt2$ has $\lvert\eta'\rvert = 1/\eta$, so the logarithm of $\lvert u'\rvert$ is the negative of the logarithm of $\lvert u\rvert$ and tells us nothing new.

What happens in a field of higher degree? The numbers in the second column of the table are units, because the product with the number in the third column is $1$ or $-1$.

| Field | Unit | Inverse up to sign |
| --- | --- | --- |
| $\mathbb{Q}(\sqrt[3]2)$ | $1 + \sqrt[3]2 + \sqrt[3]4$ | $\sqrt[3]2 - 1$ |
| $\mathbb{Q}(\sqrt[3]7)$ | $4 + 2\sqrt[3]7 + \sqrt[3]{49}$ | $2 - \sqrt[3]7$ |
| $\mathbb{Q}(a)$ with $a^3 + a^2 - 2a - 1 = 0$ | $a$ | $a^2 + a - 2$ |
| the same field | $1 + a$ | $a^2 - 2$ |

In the first two fields, is every unit a power of the one in the table, up to sign? In the third field, are $a$ and $1 + a$ independent, or is some power of the first a power of the second? And which fields have room for a third independent unit? The answers come from one idea. We take the logarithm at every embedding, not only at one of them.

::: check chk:unth-opening
1. Which powers of $1 + \sqrt2$ have norm $1$? Write $(1 + \sqrt2)^3$ in the form $a + b\sqrt2$, and find its inverse.
2. Find a unit $u > 1$ of $\mathbb{Z}[\sqrt3]$, and find its norm.
3. Show that $\sqrt[3]3 - 1$ is not a unit of the ring of integers of $\mathbb{Q}(\sqrt[3]3)$, and that $\sqrt[3]9 - 2$ is a unit.
:::
