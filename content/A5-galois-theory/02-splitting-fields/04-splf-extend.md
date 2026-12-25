---
title: Extending isomorphisms
---

@sec:splf-roots found an isomorphism $\mathbb{Q}(\theta) \to \mathbb{Q}(\omega\theta)$ that sends $\theta = \sqrt[3]{2}$ to $\omega\theta$. It fixes $\mathbb{Q}$ and moves one root of $x^3 - 2$ to another. This section makes the construction general. It starts with an isomorphism $\sigma \colon K \to K'$ of the base fields, which need not be the identity.

## Polynomials and isomorphisms

Let $\sigma \colon K \to K'$ be an isomorphism of fields. For $f = \sum a_i x^i \in K[x]$ put
$$ f^\sigma = \sum \sigma(a_i)\, x^i \in K'[x] . $$
The map $f \mapsto f^\sigma$ is the ring homomorphism $K[x] \to K'[x]$ that extends $\sigma$ and sends $x$ to $x$ (A4, @prop:pring-universal). Its inverse is $g \mapsto g^{\sigma^{-1}}$, so it is a ring isomorphism. It keeps degrees and leading coefficients, and it sends irreducible polynomials to irreducible ones, since a factorization of $f^\sigma$ pulls back to one of $f$. For $\sigma$ the identity, $f^\sigma = f$.

::: theorem thm:splf-extension (Extending an isomorphism to a simple extension)
Let $\sigma \colon K \to K'$ be an isomorphism of fields. Let $\alpha$ be algebraic over $K$ with minimal polynomial $m$, and let $\alpha'$ be a root of $m^\sigma$ in an extension of $K'$. Then there is exactly one isomorphism
$$ \tau \colon K(\alpha) \to K'(\alpha') $$
with $\tau(c) = \sigma(c)$ for $c \in K$ and $\tau(\alpha) = \alpha'$. Moreover, let $M$ be an extension of $K'$. The homomorphisms $K(\alpha) \to M$ that agree with $\sigma$ on $K$ correspond one to one to the distinct roots of $m^\sigma$ in $M$. So there are at most $\deg m = [K(\alpha) : K]$ of them.
:::

::: proof
The polynomial $m^\sigma$ is monic and irreducible, and it has the root $\alpha'$. So it is the minimal polynomial of $\alpha'$ over $K'$ (@prop:fext-minpoly-unique). Now compose three isomorphisms:
$$ K(\alpha) \longrightarrow K[x]/(m) \longrightarrow K'[x]/(m^\sigma) \longrightarrow K'(\alpha') . $$
The first is the inverse of $f + (m) \mapsto f(\alpha)$, and the third is $g + (m^\sigma) \mapsto g(\alpha')$ (@thm:fext-simple-structure). The middle one is $f + (m) \mapsto f^\sigma + (m^\sigma)$. It is well defined and bijective because $f \mapsto f^\sigma$ is a ring isomorphism that maps the ideal $(m)$ onto $(m^\sigma)$. The composite $\tau$ sends $c \in K$ to $\sigma(c)$ and $\alpha$ to $\alpha'$.

Every element of $K(\alpha)$ is $\sum_{i<n} c_i\alpha^i$ with $c_i \in K$. A homomorphism $\rho$ that agrees with $\sigma$ on $K$ sends it to $\sum \sigma(c_i)\rho(\alpha)^i$. So the value $\rho(\alpha)$ determines $\rho$, and this proves that $\tau$ is unique. That value is a root of $m^\sigma$, since $0 = \rho(m(\alpha)) = m^\sigma(\rho(\alpha))$. Conversely, each root $\alpha'$ of $m^\sigma$ in $M$ gives one such homomorphism, by the first part. So the homomorphisms correspond to the distinct roots of $m^\sigma$ in $M$, and there are at most $\deg m^\sigma = \deg m$ roots.
:::

::: lean thm:splf-extension
:::

@fig:splf-extend draws the theorem as a square. The vertical lines are the inclusions, and the horizontal arrows are $\sigma$ below and its extension $\tau$ above.

::: figure fig:splf-extend {fig=a5-splf-extend width=0.8}
Extending $\sigma \colon K \to K'$ to $\tau \colon K(\alpha) \to K'(\alpha')$. The minimal polynomial $m$ of $\alpha$ goes to $m^\sigma$, and $\alpha$ may go to any root $\alpha'$ of $m^\sigma$. Each choice of $\alpha'$ gives exactly one $\tau$.
:::

::: example ex:splf-cbrt2-embeddings (Three maps out of Q(∛2))
Let $K = K' = \mathbb{Q}$, $\sigma$ the identity, $\alpha = \theta = \sqrt[3]{2}$ and $M = \mathbb{C}$. The polynomial $m^\sigma = x^3 - 2$ has three distinct roots in $\mathbb{C}$, so there are exactly three homomorphisms $\mathbb{Q}(\theta) \to \mathbb{C}$. They send $\theta$ to $\theta$, $\omega\theta$ and $\omega^2\theta$. Only the first has its image in $\mathbb{R}$. With $M = \mathbb{R}$ there is one homomorphism, since $x^3 - 2$ has one real root.
:::

::: example ex:splf-sqrt2-sqrt3-extend (Extending a conjugation)
Let $K = K' = \mathbb{Q}(\sqrt 2)$ and let $\sigma$ be the conjugation $a + b\sqrt 2 \mapsto a - b\sqrt 2$. It is an isomorphism, since $\sqrt 2$ and $-\sqrt 2$ are both roots of $x^2 - 2$ (@thm:splf-extension over $\mathbb{Q}$). The minimal polynomial of $\sqrt 3$ over $K$ is $x^2 - 3$, since $\sqrt 3 \notin \mathbb{Q}(\sqrt 2)$, and $(x^2 - 3)^\sigma = x^2 - 3$. Its roots $\pm\sqrt 3$ give two extensions of $\sigma$ to $\mathbb{Q}(\sqrt 2, \sqrt 3)$:
$$ \sqrt 2 \mapsto -\sqrt 2, \ \sqrt 3 \mapsto \sqrt 3 \qquad\text{and}\qquad \sqrt 2 \mapsto -\sqrt 2, \ \sqrt 3 \mapsto -\sqrt 3 . $$
With the two extensions of the identity of $K$, this gives four maps $\mathbb{Q}(\sqrt 2, \sqrt 3) \to \mathbb{Q}(\sqrt 2, \sqrt 3)$ that fix $\mathbb{Q}$. @sec:splf-automorphisms shows that there are no others.
:::

::: pitfall pit:splf-root-of-image (The image must be a root of the image polynomial)
The root $\alpha'$ must be a root of $m^\sigma$, not of $m$. Let $K = \mathbb{Q}(\sqrt 2)$, $\sigma$ the conjugation, and $\alpha$ a root of $m = x^2 - \sqrt 2$. Then $m^\sigma = x^2 + \sqrt 2$. An extension of $\sigma$ must send $\alpha$ to a square root of $-\sqrt 2$, not to $\pm\alpha$. Sending $\alpha \mapsto \alpha$ would give $\sigma(\sqrt 2) = \sigma(\alpha^2) = \alpha^2 = \sqrt 2$, a contradiction.
:::

::: check chk:splf-extend
1. How many homomorphisms $\mathbb{Q}(\sqrt[4]{2}) \to \mathbb{C}$ are there? How many have image in $\mathbb{R}$?
2. Let $\sigma$ be complex conjugation on $\mathbb{C}$ and $f = x^2 - ix - 1$. Compute $f^\sigma$.
3. How many homomorphisms $\mathbb{F}_4 \to \mathbb{F}_4$ fix $\mathbb{F}_2$?
:::
