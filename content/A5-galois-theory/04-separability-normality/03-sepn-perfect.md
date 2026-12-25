---
title: Perfect fields
---

Over $\mathbb{F}_p(t)$ an irreducible polynomial can have a multiple root. The fields where this never happens are the ones in which Galois theory runs without separability conditions.

::: definition def:sepn-perfect (Perfect field)
A field $K$ is a **perfect field** when every irreducible polynomial in $K[x]$ is separable.
:::

::: lean def:sepn-perfect
:::

By @thm:sepn-char-zero every field of characteristic 0 is perfect. In characteristic $p$, @ex:sepn-xp-t built an inseparable polynomial from an element $t$ that has no $p$-th root. That is the only way it can fail.

::: theorem thm:sepn-perfect-fields (Which fields are perfect)
1. Every field of characteristic 0 is perfect.
2. A field $K$ of characteristic $p > 0$ is perfect exactly when the Frobenius map $\operatorname{Fr}(a) = a^p$ of $K$ is onto, that is, when every element of $K$ is a $p$-th power.
3. Every finite field is perfect.
:::

::: proof
1. This is part 2 of @thm:sepn-char-zero.

2. Suppose that $\operatorname{Fr}$ is onto, and let $f \in K[x]$ be irreducible and inseparable. By @prop:sepn-inseparable-form, $f = \sum_k b_kx^{kp}$. Pick $c_k \in K$ with $c_k^p = b_k$. The $p$-th power map of $K[x]$ is a ring homomorphism (@prop:idom-frobenius-hom), so
$$ f = \sum_k c_k^p(x^k)^p = \Bigl(\sum_k c_kx^k\Bigr)^p . $$
Then $f$ is a $p$-th power with $p \geq 2$, and it is not irreducible, a contradiction. So $K$ is perfect.

Suppose next that some $a \in K$ is not a $p$-th power. The argument of @ex:sepn-xp-t, with $a$ in place of $t$, shows that $x^p - a$ is irreducible. A monic factor of degree $k$ with $1 \leq k \leq p - 1$ would put a root $\beta$ of $x^p - a$ in $K$, and then $a = \beta^p$. Since $x^p - a$ has derivative 0, it is inseparable, and $K$ is not perfect.

3. A finite field has prime characteristic $p$. By @prop:idom-frobenius-hom, part 3, its Frobenius map is onto, and part 2 applies.
:::

::: lean thm:sepn-perfect-fields
:::

So $\mathbb{F}_p$, $\mathbb{F}_4$, $\mathbb{F}_9$ and every other finite field are perfect, and $\mathbb{F}_p(t)$ is not, since $t$ has no $p$-th root. A4 met the same fact from the other side in @pit:idom-frobenius-not-onto: the Frobenius map of $\mathbb{F}_p(t)$ misses $t$.

::: example ex:sepn-f3-cubic (A cubic over a finite field)
Over $\mathbb{F}_3$, the polynomial $f = x^3 - x + 1$ has derivative $3x^2 - 1 = -1$. So $f$ is separable whether or not it is irreducible. In fact it has no root in $\mathbb{F}_3$, since $f(0) = f(1) = f(2) = 1$, so it is irreducible. By @thm:sepn-perfect-fields we could have known its roots are distinct without computing $f'$.
:::

## Separability in a tower

Let $K \subseteq E \subseteq L$ with $L/K$ algebraic. Passing from $K$ to $E$ can only help an element to be separable.

::: proposition prop:sepn-tower (Separability in a tower)
Let $K \subseteq E \subseteq L$ be fields with $L/K$ algebraic.

1. If $\alpha \in L$ is separable over $K$, then $\alpha$ is separable over $E$.
2. If $L/K$ is separable, then $L/E$ and $E/K$ are separable.
:::

::: proof
1. The minimal polynomial $m_{\alpha, K}$ lies in $E[x]$ and has $\alpha$ as a root, so $m_{\alpha, E}$ divides it. The roots of $m_{\alpha, E}$ in a splitting field of $m_{\alpha, K}$ are among the roots of $m_{\alpha, K}$. A divisor of a polynomial with distinct roots has distinct roots.

2. Every element of $L$ is separable over $K$, so over $E$ by part 1. Every element of $E$ lies in $L$, so it is separable over $K$.
:::

::: lean prop:sepn-tower
:::

The converse also holds: if $L/E$ and $E/K$ are separable, so is $L/K$. Part 1 does not give it, since the minimal polynomial over $K$ of an element of $L$ is larger than the one over $E$. @cor:sepn-separable-tower proves it in @sec:sepn-embeddings with a count of embeddings.

::: pitfall pit:sepn-perfect-not-all (Perfect is a property of the base field)
That $\mathbb{F}_p(t)$ is not perfect does not make every extension of it inseparable. The extension $\mathbb{F}_p(t)(\sqrt{t})$ for odd $p$ is separable, since $x^2 - t$ has derivative $2x$ and is coprime to it. Separability is a property of each element, and only perfect fields guarantee it for all algebraic extensions.
:::

::: check chk:sepn-perfect
1. Is $\mathbb{F}_2(t^2)$ perfect? Find an inseparable irreducible polynomial over it.
2. Show that $x^{p^n} - x$ over $\mathbb{F}_p$ and $x^4 + x + 1$ over $\mathbb{F}_2$ are separable.
3. Let $\alpha = \sqrt[3]{2}$ and $E = \mathbb{Q}(\sqrt[3]{2})$. Compare $m_{\alpha, \mathbb{Q}}$ and $m_{\alpha, E}$.
:::
