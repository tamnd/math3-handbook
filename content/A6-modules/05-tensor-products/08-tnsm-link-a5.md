---
title: Galois extensions
---

## Galois extensions {#sec:tnsm-a5-link link=A5}

This section links the chapter to the Galois theory volume, and the rest of the book does not depend on it. A5, Chapters 4 and 6 study a finite extension $K/k$ through its elements: their minimal polynomials, their roots and the automorphisms that move them. The examples of @sec:tnsm-fields suggest a second view, through the single algebra $K \otimes_k K$. In @ex:tnsm-sqrt2 it was a product of two copies of $K$. In @ex:tnsm-cube-root it was $K$ times a larger field. In @ex:tnsm-inseparable it had a nonzero nilpotent. These three cases match three properties from A5.

Call a commutative ring reduced when its only nilpotent element is $0$.

1. A finite extension $K/k$ is [[separable-extension|separable]] exactly when $K \otimes_k K$ is reduced.
2. A finite extension $K/k$ of degree $n$ is [[galois-extension|Galois]] exactly when $K \otimes_k K \cong K^n$ as $K$-algebras, with $K$ acting on the right factor.

For part 1, suppose first that $K/k$ is separable, as in @def:sepn-separable. By @thm:sepn-primitive-element, $K = k(\alpha)$ for one element $\alpha$, so $K \cong k[x]/(f)$ with $f$ the minimal polynomial of $\alpha$. The polynomial $f$ has no repeated root, so its factors over $K$ are distinct, and @thm:tnsm-fields makes $K \otimes_k K \cong K[x]/(f)$ a product of fields, which is reduced. Conversely, let $\beta \in K$ be an element that is not separable, with minimal polynomial $m_\beta$ over $k$. Such an element exists only in characteristic $p > 0$, and there @prop:sepn-inseparable-form gives $m_\beta = q(x^p)$, and $q(\beta^p) = 0$. So $y - \beta^p$ divides $q(y)$ in $K[y]$, and $x^p - \beta^p = (x - \beta)^p$ divides $m_\beta$ in $K[x]$. By @thm:tnsm-fields the algebra $K \otimes_k k(\beta) \cong K[x]/(m_\beta)$ has a nonzero nilpotent. A basis of $K$ over $k$ that extends a basis of $k(\beta)$ makes $K \otimes_k k(\beta)$ a subring of $K \otimes_k K$ (@prop:tnsm-direct-sums), so $K \otimes_k K$ is not reduced. The field $\mathbb{F}_p(t)(t^{1/p})$ of @ex:tnsm-inseparable is the smallest case, with $\beta = u$.

For part 2, suppose that $K/k$ is Galois with group $G$. Then $K = k(\alpha)$, and the minimal polynomial $f$ of $\alpha$ splits over $K$ into $n$ distinct linear factors $x - \sigma(\alpha)$, one for each $\sigma \in G$. So @thm:tnsm-fields gives
$$ K \otimes_k K \cong K[x]/(f) \cong K^n, \qquad a \otimes b \mapsto \bigl(\sigma(a)b\bigr)_{\sigma \in G} . $$
Conversely, suppose that $K \otimes_k K \cong K^n$ as $K$-algebras. A $K$-algebra map $K^n \to K$ sends each standard idempotent to $0$ or $1$, and exactly one of them to $1$, so there are exactly $n$ such maps, the projections. Each gives a $K$-algebra map $\pi : K \otimes_k K \to K$. The rule $\sigma(a) = \pi(a \otimes 1)$ gives a $k$-embedding $\sigma : K \to K$, which is onto since $K$ has finite dimension, and $\pi(a \otimes b) = \sigma(a)b$. So $\sigma$ determines $\pi$, and the $n$ maps $\pi$ give $n$ distinct automorphisms $\sigma$. Then $|\operatorname{Aut}(K/k)| \geq n = [K : k]$, and condition (c) of @thm:ftgt-galois-equiv shows that $K/k$ is Galois.

@ex:tnsm-cube-root shows the middle case. The extension $\mathbb{Q}(\sqrt[3]{2})/\mathbb{Q}$ is separable, so the tensor square is a product of fields. It is not Galois, and the tensor square has only one factor $K$, since $K$ has only one automorphism. The factor of degree $6$ is the splitting field.
