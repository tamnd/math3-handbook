---
title: How large is $\sqrt p$?
---

Suppose that the $2$-adic absolute value extends to $\mathbb{Q}_2(\sqrt2)$. We saw that then $\lvert \sqrt2 \rvert = 2^{-1/2}$. What is $\lvert 1 + \sqrt2 \rvert$? There is no power of $1 + \sqrt2$ in $\mathbb{Q}_2$ that would decide it. But there is a product:
$$ (1 + \sqrt2)(1 - \sqrt2) = -1 . $$
The field has the automorphism $\sigma: \sqrt2 \mapsto -\sqrt2$. If the size of an element does not change under $\sigma$, then $\lvert 1 + \sqrt2 \rvert^2 = \lvert -1 \rvert = 1$, so $\lvert 1 + \sqrt2 \rvert = 1$. In the same way $(2 + \sqrt2)(2 - \sqrt2) = 2$ gives $\lvert 2 + \sqrt2 \rvert = 2^{-1/2}$.

In general this idea gives the formula
$$ \lvert a + b\sqrt2 \rvert = \lvert a^2 - 2b^2 \rvert^{1/2} , \qquad a, b \in \mathbb{Q}_2 . $$ {#eq:lext-quadratic}
Is it an absolute value? The product rule holds, since the norm is multiplicative. The triangle inequality is not visible in the formula. Here we can prove it by hand. The valuation of $a^2$ is even and the one of $2b^2$ is odd. So the two numbers have different sizes, and
$$ \lvert a + b\sqrt2 \rvert = \max(\lvert a \rvert, \; 2^{-1/2}\lvert b \rvert) . $$
This function satisfies even the strong triangle inequality.

::: pitfall pit:lext-formula (The formula needs a complete field)
Take the same formula for the field $\mathbb{Q}(\sqrt2)$ and the $7$-adic absolute value of $\mathbb{Q}$. Both $3 + \sqrt2$ and $3 - \sqrt2$ have the norm $7$, so their size would be $7^{-1/2} < 1$. Their sum $6$ has the size $1$. So the formula does not give an absolute value. The reason is that $\mathbb{Q}(\sqrt2)$ has two absolute values that extend the $7$-adic one, and the formula mixes them.
:::

So we have two questions for a finite extension $L$ of a complete field $K$.

1. Does the formula with the norm always give an absolute value?
2. Is it the only one that extends the absolute value of $K$?

We answer the second question first (@sec:lext-norms). The answer uses only that $L$ is a vector space of finite dimension over a complete field. For the first question we need Hensel's lemma (@sec:lext-extension).

::: check chk:lext-opening
1. Compute $\lvert 1 + \sqrt3 \rvert$ and $\lvert 3 + \sqrt3 \rvert$ in $\mathbb{Q}_2(\sqrt3)$, if the size does not change under $\sqrt3 \mapsto -\sqrt3$.
2. Which elements $a + b\sqrt2$ with $a, b \in \mathbb{Q}_2$ have size at most $1$?
3. The number $2$ is a square in $\mathbb{Z}_7$. How does this give two absolute values on $\mathbb{Q}(\sqrt2)$ that extend the $7$-adic one?
:::
