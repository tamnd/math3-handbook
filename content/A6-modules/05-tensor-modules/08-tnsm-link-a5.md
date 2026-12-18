---
title: Galois extensions
---

## Galois extensions {#sec:tnsm-a5-link link=A5}

This optional section links the chapter to Galois theory. A5, Chapters 4 and 6 study a finite extension $K/k$ through its elements, their minimal polynomials and their automorphisms. The examples of @sec:tnsm-fields suggest a second view, through the algebra $K \otimes_k K$. It was two copies of $K$ in @ex:tnsm-sqrt2, $K$ times a larger field in @ex:tnsm-cube-root, and it had a nonzero nilpotent in @ex:tnsm-inseparable.

Call a commutative ring reduced when its only nilpotent element is $0$.

1. A finite extension $K/k$ is [[separable-extension|separable]] exactly when $K \otimes_k K$ is reduced.
2. A finite extension $K/k$ of degree $n$ is [[galois-extension|Galois]] exactly when $K \otimes_k K \cong K^n$ as $K$-algebras, with $K$ acting on the right factor.

For part 1, let $K/k$ be separable (@def:sepn-separable). By @thm:sepn-primitive-element, $K = k(\alpha) \cong k[x]/(f)$, with $f$ the minimal polynomial of $\alpha$. Since $f$ has no repeated root, its factors over $K$ are distinct, and @thm:tnsm-fields makes $K \otimes_k K$ a product of fields. Conversely, let $\beta \in K$ be inseparable, with minimal polynomial $m_\beta$ over $k$. Then $k$ has characteristic $p > 0$, and @prop:sepn-inseparable-form gives $m_\beta = q(x^p)$ with $q(\beta^p) = 0$. So $y - \beta^p$ divides $q(y)$ in $K[y]$, and $(x - \beta)^p = x^p - \beta^p$ divides $m_\beta$ in $K[x]$. By @thm:tnsm-fields, $K \otimes_k k(\beta) \cong K[x]/(m_\beta)$ has a nonzero nilpotent. A basis of $K$ over $k$ that extends a basis of $k(\beta)$ makes $K \otimes_k k(\beta)$ a subring of $K \otimes_k K$ (@prop:tnsm-direct-sums), so $K \otimes_k K$ is not reduced.

For part 2, let $K/k$ be Galois with group $G$. Then $K = k(\alpha)$, and the minimal polynomial $f$ of $\alpha$ splits over $K$ into the $n$ distinct factors $x - \sigma(\alpha)$, $\sigma \in G$. So @thm:tnsm-fields gives
$$ K \otimes_k K \cong K[x]/(f) \cong K^n, \qquad a \otimes b \mapsto \bigl(\sigma(a)b\bigr)_{\sigma \in G} . $$
Conversely, let $K \otimes_k K \cong K^n$ as $K$-algebras. A $K$-algebra map $K^n \to K$ sends exactly one standard idempotent to $1$ and the others to $0$, so the $n$ projections are the only such maps. Each gives a $K$-algebra map $\pi : K \otimes_k K \to K$. Then $\sigma(a) = \pi(a \otimes 1)$ is a $k$-embedding $K \to K$, onto since $K$ has finite dimension, and $\pi(a \otimes b) = \sigma(a)b$. So the $n$ maps $\pi$ give $n$ distinct automorphisms, and $|\operatorname{Aut}(K/k)| \geq n = [K : k]$. Then condition (c) of @thm:ftgt-galois-equiv shows that $K/k$ is Galois.

@ex:tnsm-cube-root is the middle case: $\mathbb{Q}(\sqrt[3]{2})/\mathbb{Q}$ is separable but not Galois. Its tensor square is a product of fields with only one factor $K$, since $K$ has only one automorphism.
