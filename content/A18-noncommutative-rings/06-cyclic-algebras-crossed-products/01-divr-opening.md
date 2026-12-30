---
title: Beyond the quaternions
---

Over $\mathbb{R}$ the quaternions are the only division algebra of finite dimension that is not commutative. Over $\mathbb{Q}$ we build one of dimension $9$, and we ask how to see that it has no zero divisors.

## The quaternions as a model

By Frobenius' theorem (A6, @thm:csa-frobenius), a division algebra of finite dimension over $\mathbb{R}$ is $\mathbb{R}$, $\mathbb{C}$ or $\mathbb{H}$. We can write $\mathbb{H}$ with $\mathbb{C}$ inside it. Every quaternion is $x = \alpha + \beta j$ with $\alpha, \beta \in \mathbb{C}$, and
$$ j z = \bar z j \quad (z \in \mathbb{C}), \qquad j^2 = -1 . $$
So $\mathbb{H}$ is a space of dimension $2$ over $\mathbb{C}$ with the basis $1, j$, and $j$ moves past a complex number by the automorphism $z \mapsto \bar z$. Why is $\mathbb{H}$ a division ring? The product $(\alpha + \beta j)(\bar\alpha - \beta j)$ equals $\lvert \alpha \rvert^2 + \lvert \beta \rvert^2$, a real number that is not $0$ when $x \neq 0$. So $x$ has an inverse.

## An algebra of dimension nine

We copy this pattern with a field of degree $3$. Let $\theta = 2 \cos(2\pi/7)$. In @exr:divr-seventh-roots you show that $\theta$ is a root of
$$ f(X) = X^3 + X^2 - 2X - 1 , $$ {#eq:divr-cubic}
and in @sec:divr-degree-three we show that $f$ is irreducible over $\mathbb{Q}$, and that $\sigma(\theta) = \theta^2 - 2$ defines an automorphism $\sigma$ of order $3$ of the field $K = \mathbb{Q}(\theta)$. The field $K$ has the basis $1, \theta, \theta^2$ over $\mathbb{Q}$, and $\theta^3 = 1 + 2\theta - \theta^2$.

Let $A$ be the space over $\mathbb{Q}$ with the nine basis elements $\theta^i u^j$, $0 \leq i, j \leq 2$, of @fig:divr-opening. We multiply with the rules
$$ u a = \sigma(a) u \quad (a \in K), \qquad u^3 = 2 . $$ {#eq:divr-opening-rules}
In @sec:divr-crossed-product we prove that these rules give an associative algebra with center $\mathbb{Q}$. Here we compute with them.

::: example ex:divr-opening-powers (Powers of $c u$)
First $\sigma^2(\theta) = (\theta^2 - 2)^2 - 2 = \theta^4 - 4\theta^2 + 2$. With $\theta^4 = \theta \cdot \theta^3 = 3\theta^2 - \theta - 1$ this is $\sigma^2(\theta) = 1 - \theta - \theta^2$. As a test, $\theta + \sigma(\theta) + \sigma^2(\theta) = -1$, the sum of the roots of $f$.

Let $c \in K$. The rules @eq:divr-opening-rules move each $u$ to the right:
$$ (c u)^2 = c \, u c \, u = c \, \sigma(c) \, u^2 , \qquad (c u)^3 = c \, \sigma(c) \, u^2 c \, u = c \, \sigma(c) \, \sigma^2(c) \, u^3 . $$
So $(c u)^3 = 2 N(c)$, with $N(c) = c \, \sigma(c) \, \sigma^2(c)$. For $c = \theta$ the product $N(\theta)$ is the product of the roots of $f$, which is $1$. So $(\theta u)^3 = 2$.
:::

## Where zero divisors come from

Suppose that $N(c) = \tfrac12$ for some $c \in K$. Then $(c u)^3 = 1$, and
$$ (c u - 1) \bigl( (c u)^2 + c u + 1 \bigr) = (c u)^3 - 1 = 0 . $$
Both factors are nonzero, since $1, u, u^2$ are independent over $K$. So $A$ would have zero divisors. Since $N(2) = 8$, we have $N(c) = \tfrac12$ exactly when $N(2c) = 4$. So zero divisors appear if $4$ is a value of $N$. They also appear if $2$ is a value, since $N(c) = 2$ gives $N(c^{-1}) = \tfrac12$.

The chapter proves the converse. If neither $2$ nor $4$ is a norm $N(c)$, then $A$ is a division algebra (@thm:divr-norm-criterion), and a count of powers of $2$ shows that they are not norms (@prop:divr-degree-three). The same plan works for every field $K$ with a finite group $G$ of automorphisms. It gives the crossed products of @sec:divr-crossed-product.

::: check chk:divr-opening

1. Compute $u \theta^2$ in $A$ as an element of $K u$.
2. Show that $(\theta^2 u)^3 = 2$.
3. In $\mathbb{H}$, compute $(z j)^2$ for $z \in \mathbb{C}$. Can it be $1$?
:::
