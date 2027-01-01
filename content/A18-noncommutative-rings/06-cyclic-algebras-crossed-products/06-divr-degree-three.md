---
title: A division algebra of degree three over the rationals
---

We prove the facts on the cubic field of @sec:divr-opening, and we show that $2$ and $4$ are not norms from it. So the algebra with $u^3 = 2$ is a division algebra.

## The cubic field

Let $f(X) = X^3 + X^2 - 2X - 1$, as in @eq:divr-cubic. It is irreducible over $\mathbb{Q}$. By A4, @thm:irrt-degree-three, a cubic is irreducible when it has no root, so we look for rational roots. Let $p/q$ be a root in lowest terms with $q > 0$. Then $p^3 + p^2 q - 2 p q^2 - q^3 = 0$. So $q$ divides $p^3$ and $p$ divides $q^3$, and $p = \pm 1$, $q = 1$. But $f(1) = -1$ and $f(-1) = 1$.

Let $K = \mathbb{Q}[X]/(f)$ and let $\theta$ be the class of $X$. Then $K$ is a field with the basis $1, \theta, \theta^2$ over $\mathbb{Q}$. A direct expansion gives
$$ f(X^2 - 2) = X^6 - 5X^4 + 6X^2 - 1 = f(X) \, (X^3 - X^2 - 2X + 1) . $$
So $f(\theta^2 - 2) = 0$, and $\sigma(g(\theta)) = g(\theta^2 - 2)$ is a well defined ring homomorphism $\sigma : K \to K$. It is one to one, since $K$ is a field, and so it is onto, since $K$ has finite dimension over $\mathbb{Q}$. In @ex:divr-opening-powers we found $\sigma^2(\theta) = 1 - \theta - \theta^2$, and
$$ \sigma^3(\theta) = 1 - (\theta^2 - 2) - (\theta^2 - 2)^2 = -\theta^4 + 3\theta^2 - 1 = \theta , $$
with $\theta^4 = 3\theta^2 - \theta - 1$. So $\sigma^3 = 1$ and $\sigma \neq 1$, and $\sigma$ has order $3$. Let $G = \{1, \sigma, \sigma^2\}$. Its fixed field $F$ contains $\mathbb{Q}$, and $[K : F] = 3$ by @thm:divr-artin. Since $[K : \mathbb{Q}] = 3$, the tower law gives $F = \mathbb{Q}$. The three roots $\theta, \sigma(\theta), \sigma^2(\theta)$ of $f$ in $K$ are distinct, so
$$ f(X) = (X - \theta)(X - \sigma\theta)(X - \sigma^2\theta) , \qquad N(\theta) = 1 , \quad \operatorname{Tr}(\theta) = -1 . $$

In $\mathbb{R}$ the roots of $f$ are $\theta_j = 2\cos(2\pi j/7)$ for $j = 1, 2, 3$ (@exr:divr-seventh-roots). The rule $\theta \mapsto \theta^2 - 2$ is the double angle formula $4\cos^2 x - 2 = 2\cos 2x$. @fig:divr-cubic shows the roots and how the rule moves them.

::: figure fig:divr-cubic {fig=a18-divr-cubic width=0.85}
The graph of $f(X) = X^3 + X^2 - 2X - 1$ with its roots $\theta_1 \approx 1.247$, $\theta_2 \approx -0.445$ and $\theta_3 \approx -1.802$. The map $x \mapsto x^2 - 2$ sends $\theta_1$ to $\theta_2$, $\theta_2$ to $\theta_3$ and $\theta_3$ to $\theta_1$.
:::

## Norms and powers of two

For a nonzero rational number $x$, let $v_2(x)$ be the exponent of $2$ in $x$: if $x = 2^k p / q$ with odd integers $p, q$, then $v_2(x) = k$. Then $v_2(xy) = v_2(x) + v_2(y)$.

::: proposition prop:divr-degree-three (A division algebra of degree three) {lean="none: Mathlib has no cyclic algebras"}
Let $K = \mathbb{Q}(\theta)$ and $\sigma$ be as above.

1. For each $a \in K^\times$, the number $v_2(N(a))$ is a multiple of $3$.
2. The numbers $2$ and $4$ are not norms, and $(K/\mathbb{Q}, \sigma, 2)$ is a division algebra.
:::

::: proof
Let $\mathbb{Z}[\theta] = \mathbb{Z} + \mathbb{Z}\theta + \mathbb{Z}\theta^2$. It is a ring, since $\theta^3 = 1 + 2\theta - \theta^2$, and $\sigma$ maps it to itself, since $\sigma(\theta) = \theta^2 - 2$. So for $\alpha \in \mathbb{Z}[\theta]$ the norm $N(\alpha) = \alpha \, \sigma(\alpha) \, \sigma^2(\alpha)$ lies in $\mathbb{Z}[\theta] \cap \mathbb{Q} = \mathbb{Z}$.

*Scaling.* Let $a \in K^\times$. Multiply the coordinates of $a$ by a common denominator and divide by the greatest common divisor of the numerators. This gives $a = \lambda \alpha$ with $\lambda \in \mathbb{Q}^\times$ and $\alpha \in \mathbb{Z}[\theta]$ whose coordinates have no common factor. In particular $\alpha \notin 2\mathbb{Z}[\theta]$. Then $N(a) = \lambda^3 N(\alpha)$.

*Reduction modulo $2$.* Since $f$ is monic, division by $f$ (A4, @thm:pring-division) shows that $\mathbb{Z}[\theta] \cong \mathbb{Z}[X]/(f)$. So
$$ \mathbb{Z}[\theta] / 2\mathbb{Z}[\theta] \cong \mathbb{F}_2[X] / (X^3 + X^2 + 1) , $$
since $f \equiv X^3 + X^2 + 1$ modulo $2$. This cubic has no root in $\mathbb{F}_2$, since its values at $0$ and $1$ are $1$. So it is irreducible, and the quotient is a field $\mathbb{F}_8$ with $8$ elements. Let $\rho : \mathbb{Z}[\theta] \to \mathbb{F}_8$ be the reduction. Since $\sigma(2\mathbb{Z}[\theta]) \subseteq 2\mathbb{Z}[\theta]$, the map $\sigma$ induces a ring homomorphism $\bar\sigma$ of $\mathbb{F}_8$ with $\rho \sigma = \bar\sigma \rho$, and $\bar\sigma$ is one to one, since $\mathbb{F}_8$ is a field. Now $\rho(\alpha) \neq 0$, so
$$ \rho\bigl(N(\alpha)\bigr) = \rho(\alpha) \, \bar\sigma\bigl(\rho(\alpha)\bigr) \, \bar\sigma^2\bigl(\rho(\alpha)\bigr) \neq 0 . $$
The integer $N(\alpha)$ maps to its residue modulo $2$, so $N(\alpha)$ is odd.

*Conclusion.* So $v_2(N(a)) = 3 v_2(\lambda)$, which proves part 1. Since $v_2(2) = 1$ and $v_2(4) = 2$, neither number is a norm. So $b = 2$ and $b^2 = 4$ are not norms, and @thm:divr-norm-criterion, part 2, shows that $(K/\mathbb{Q}, \sigma, 2)$ is a division algebra.
:::

The tests in `examples/A18/cyclic` compute $v_2(N(a))$ for $500$ random $a$, and all values are multiples of $3$. @fig:divr-valuation shows the counts. The tests also invert $200$ random elements of the algebra by linear algebra, and check that the inverse works on both sides.

::: figure fig:divr-valuation {fig=a18-divr-valuation width=0.85}
The values $v_2(N(a))$ for $500$ random $a \in K^\times$ with small coordinates. Every value is a multiple of $3$: the counts are $41$, $72$, $100$, $131$, $135$ and $21$ at $-12, -9, -6, -3, 0$ and $3$. The values $1$ and $2$ of $v_2(2)$ and $v_2(4)$ never occur.
:::

::: example ex:divr-cubic-product (A product in degree three)
In $A = (K/\mathbb{Q}, \sigma, 2)$ we compute $(\theta + u)(\theta - u)$. With $u\theta = (\theta^2 - 2)u$,
$$ (\theta + u)(\theta - u) = \theta^2 - \theta u + u \theta - u^2 = \theta^2 + (\theta^2 - \theta - 2) \, u - u^2 . $$
Both factors are nonzero, and by @prop:divr-degree-three so is the product. In $\mathbb{H}$ the same product $(i + j)(i - j)$ is $-1 + 1 - 2k = -2k$.
:::

The number $8 = N(2)$ is a norm, so $(K/\mathbb{Q}, \sigma, 8) \cong M_3(\mathbb{Q})$ by part 1 of @thm:divr-norm-criterion, and @exr:divr-eight finds a zero divisor in it.

::: check chk:divr-degree-three

1. Compute $v_2(N(a))$ for $a = 2 + 2\theta$, given that $N(1 + \theta) = -1$.
2. Why does $f(X) = X^3 + X^2 - 2X - 1$ have no root in $\mathbb{F}_2$, and which cubic over $\mathbb{F}_2$ is its reduction?
3. Is $(K/\mathbb{Q}, \sigma, 16)$ a division algebra?
:::
