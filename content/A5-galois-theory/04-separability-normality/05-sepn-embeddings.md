---
title: Counting embeddings
---

An automorphism of $L$ over $K$ is a map from $L$ to itself. It is easier to count maps from $L$ to a large field that holds all the conjugates, and then ask which of them land in $L$. This section does that count and reads separability and normality off it.

Let $L/K$ be an extension and $M$ a field that contains $K$. A K-embedding of $L$ into $M$ is a homomorphism of fields $\sigma \colon L \to M$ with $\sigma(c) = c$ for every $c \in K$. It is one to one, as every homomorphism of fields is (@prop:fext-hom-injective). Throughout the section $L/K$ is finite, and $M$ is an extension of $K$ over which the minimal polynomial $m_\alpha$ over $K$ of every $\alpha \in L$ splits. A normal closure of $L/K$ will do, and for $K = \mathbb{Q}$ so will $\mathbb{C}$.

@ex:splf-cbrt2-embeddings found three embeddings of $\mathbb{Q}(\sqrt[3]{2})$ into $\mathbb{C}$, one for each root of $x^3 - 2$. @fig:sepn-embeddings draws them.

::: figure fig:sepn-embeddings {fig=a5-sepn-embeddings width=0.85}
The three embeddings $\sigma_1, \sigma_2, \sigma_3$ of $\mathbb{Q}(\sqrt[3]{2})$ into $\mathbb{C}$. Each is fixed by the image of $\theta = \sqrt[3]{2}$, which must be a root of $x^3 - 2$: $\theta$, $\omega\theta$ or $\omega^2\theta$. Only $\sigma_1$ maps the field into itself.
:::

## The count

::: theorem thm:sepn-embeddings (Counting embeddings)
Let $L/K$ be finite and let $M$ be as above.

1. The number of K-embeddings of $L$ into $M$ is at most $[L : K]$, and it does not depend on the choice of $M$.
2. It equals $[L : K]$ exactly when $L/K$ is separable.
:::

::: proof
Write $L = K(\alpha_1, \dots, \alpha_n)$ and $E_i = K(\alpha_1, \dots, \alpha_i)$, so $E_0 = K$ and $E_n = L$. Let $d_i = [E_i : E_{i-1}]$ and let $p_i$ be the minimal polynomial of $\alpha_i$ over $E_{i-1}$, of degree $d_i$. Let $r_i$ be the number of distinct roots of $p_i$ in a splitting field.

Fix a K-embedding $\sigma \colon E_{i-1} \to M$. The polynomial $p_i$ divides $m_{\alpha_i}$ in $E_{i-1}[x]$, so $p_i^\sigma$ divides $m_{\alpha_i}^\sigma = m_{\alpha_i}$, which splits over $M$. So $p_i^\sigma$ splits over $M$. Since $\sigma$ is an isomorphism onto its image, $p_i^\sigma$ has as many distinct roots as $p_i$, namely $r_i$. By @thm:splf-extension, $\sigma$ extends to $E_i \to M$ in exactly $r_i$ ways.

By induction on $i$, the number of K-embeddings of $E_i$ into $M$ is $r_1r_2\cdots r_i$. For $i = n$ the count is $r_1\cdots r_n \leq d_1\cdots d_n = [L : K]$, by the tower law. The numbers $r_i$ do not involve $M$, which proves part 1.

If $L/K$ is separable, each $\alpha_i$ is separable over $K$, so over $E_{i-1}$ by @prop:sepn-tower. Then $r_i = d_i$ for every $i$, and the count is $[L : K]$. Conversely, suppose that the count is $[L : K]$, and let $\alpha \in L$. The count does not depend on the generators, so we may take $\alpha_1 = \alpha$. Since $r_i \leq d_i$ for each $i$ and the products agree, $r_1 = d_1$. So $m_\alpha$ has distinct roots, and $\alpha$ is separable.
:::

::: lean thm:sepn-embeddings
:::

::: definition def:sepn-separable-degree (Separable degree)
Let $L/K$ be finite. The **separable degree** $[L : K]_s$ is the number of K-embeddings of $L$ into a field $M$ as above.
:::

::: lean def:sepn-separable-degree
:::

So $[L : K]_s \leq [L : K]$, with equality exactly when $L/K$ is separable. For $\mathbb{Q}(\sqrt[3]{2})/\mathbb{Q}$ both are 3. For the extension $K(\beta)/K$ of @ex:sepn-xp-t, with $K = \mathbb{F}_p(t)$ and $\beta^p = t$, the only root of $x^p - t$ is $\beta$. So $[K(\beta) : K]_s = 1$ while $[K(\beta) : K] = p$. Mathlib counts the embeddings as `Field.finSepDegree`.

## Towers

The proof counted extensions one step at a time, and the same count works for any intermediate field.

::: corollary cor:sepn-separable-tower (Separable degrees multiply)
Let $K \subseteq E \subseteq L$ with $L/K$ finite.

1. $[L : K]_s = [L : E]_s\,[E : K]_s$.
2. $L/K$ is separable exactly when $L/E$ and $E/K$ are separable.
3. If $L = K(\alpha_1, \dots, \alpha_n)$ with each $\alpha_i$ separable over $K$, then $L/K$ is separable.
:::

::: proof
1. Choose generators of $E$ over $K$ first, and then generators of $L$ over $E$. In the proof of @thm:sepn-embeddings, the product of the first $r_i$ is $[E : K]_s$ and the product of the rest is $[L : E]_s$. The field $M$ also serves for $L/E$, since $m_{\alpha, E}$ divides $m_{\alpha, K}$.

2. One direction is @prop:sepn-tower. If $L/E$ and $E/K$ are separable, then by part 1 and @thm:sepn-embeddings, $[L : K]_s = [L : E][E : K] = [L : K]$. So $L/K$ is separable.

3. In the proof of @thm:sepn-embeddings with these generators, each $\alpha_i$ is separable over $E_{i-1}$ by @prop:sepn-tower, so $r_i = d_i$. The count is $[L : K]$, and $L/K$ is separable.
:::

::: lean cor:sepn-separable-tower
:::

Part 3 means that we only check generators. $\mathbb{Q}(\sqrt[3]{2}, \omega)$ over $\mathbb{Q}$ is separable because $\sqrt[3]{2}$ and $\omega$ are, and in characteristic 0 this was clear anyway. The splitting field of a separable polynomial is a separable extension, since it is generated by roots of that polynomial.

## Automorphisms

An automorphism of $L$ over $K$ is a K-embedding of $L$ into $M$ whose image is $L$. So the count of embeddings bounds the group.

::: proposition prop:sepn-aut-equality (When the bound on automorphisms is reached)
Let $L/K$ be finite. Then
$$ \lvert\operatorname{Aut}(L/K)\rvert \leq [L : K]_s \leq [L : K] , $$
and $\lvert\operatorname{Aut}(L/K)\rvert = [L : K]$ exactly when $L/K$ is normal and separable.
:::

::: proof
Take $M$ as above with $L \subseteq M$, for instance a normal closure of $L/K$. Each element of $\operatorname{Aut}(L/K)$, followed by the inclusion $L \subseteq M$, is a K-embedding into $M$. This gives the inequalities.

Suppose that $L/K$ is normal and separable, and let $\sigma \colon L \to M$ be a K-embedding. For $\alpha \in L$, $\sigma(\alpha)$ is a root of $m_\alpha$, and all these roots lie in $L$ since $L/K$ is normal. So $\sigma(L) \subseteq L$. Both have degree $[L : K]$ over $K$, so $\sigma(L) = L$, and $\sigma$ is an automorphism. Hence $\lvert\operatorname{Aut}(L/K)\rvert = [L : K]_s = [L : K]$.

Suppose that $\lvert\operatorname{Aut}(L/K)\rvert = [L : K]$. Then $[L : K]_s = [L : K]$, so $L/K$ is separable. Also every K-embedding into $M$ comes from an automorphism, so it maps $L$ onto $L$. Let $\alpha \in L$ and let $\beta \in M$ be a root of $m_\alpha$. By @thm:splf-extension there is a K-embedding $K(\alpha) \to M$ with $\alpha \mapsto \beta$. It extends to $L$, since in the proof of @thm:sepn-embeddings each step has $r_i \geq 1$ extensions. Its image is $L$, so $\beta \in L$. Thus $m_\alpha$ splits over $L$, and $L/K$ is normal.
:::

::: lean prop:sepn-aut-equality
:::

For a splitting field the proposition sharpens @thm:splf-aut-bound: the equality holds for the splitting field of any separable polynomial, and for no extension that is not normal. These two cases are the two failures of the opening. $\mathbb{Q}(\sqrt[3]{2})$ has three embeddings and one automorphism, since it is separable and not normal. $K(\beta)$ over $\mathbb{F}_p(t)$ is normal, as the splitting field of $x^p - t$. It has one embedding and one automorphism, since it is not separable. Chapter 6 calls an extension that is normal and separable a Galois extension.

::: check chk:sepn-embeddings
1. How many embeddings of $\mathbb{Q}(\sqrt[4]{2})$ into $\mathbb{C}$ are there? How many automorphisms does $\mathbb{Q}(\sqrt[4]{2})$ have?
2. What is $[L : K]_s$ for $L = \mathbb{Q}(\sqrt 2, \sqrt 3)$ and $K = \mathbb{Q}$?
3. Let $K = \mathbb{F}_p(t)$ and $L = K(\beta)$ with $\beta^p = t$. Is $\operatorname{Aut}(L/K)$ trivial?
:::
