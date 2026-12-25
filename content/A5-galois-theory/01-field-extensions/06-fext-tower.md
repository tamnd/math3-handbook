---
title: Towers and composita
---

A2 proved the tower law (A2, @thm:fld-tower): if $K \subseteq E \subseteq L$ are fields, then
$$ [L : K] = [L : E] \cdot [E : K] , $$
with a basis of $L$ over $K$ made of the products of a basis of $L$ over $E$ and a basis of $E$ over $K$. In this chapter the law becomes a tool for computing degrees. Its main use is a divisibility.

::: corollary cor:fext-degree-divides (Degrees divide)
Let $L/K$ be a finite extension.

1. If $E$ is an intermediate field, then $[E : K]$ divides $[L : K]$.
2. If $\alpha \in L$, then $\deg m_{\alpha, K}$ divides $[L : K]$.
:::

::: proof
1 is the tower law. For 2, take $E = K(\alpha)$, whose degree over $K$ is $\deg m_{\alpha, K}$ by @thm:fext-degree-minpoly.
:::

::: lean cor:fext-degree-divides
:::

So an element of a field of degree 4 has degree 1, 2 or 4 over $\mathbb{Q}$, never 3. An intermediate field $E$ of $\mathbb{Q}(\sqrt 2, \sqrt 3)/\mathbb{Q}$ has degree 1, 2 or 4. Degree 1 means $E = \mathbb{Q}$, and degree 4 means $E = \mathbb{Q}(\sqrt 2, \sqrt 3)$ by the tower law, so every other one has degree 2, as @sec:fext-extensions promised. And a field of prime degree has no intermediate fields other than the two ends (@exr:fext-prime-degree).

## The field Q(∛2, ω)

The polynomial $x^3 - 2$ has the three complex roots $\theta$, $\omega\theta$ and $\omega^2\theta$, where $\theta = \sqrt[3]{2}$ is real and $\omega = e^{2\pi i/3}$ (@fig:fext-cube-roots). The smallest field that contains all three is $L = \mathbb{Q}(\theta, \omega)$: it contains them, and a field that contains $\theta$ and $\omega\theta$ contains their quotient $\omega$.

::: example ex:fext-cbrt2-omega (The degree of Q(∛2, ω) is 6)
The minimal polynomial of $\theta$ over $\mathbb{Q}$ is $x^3 - 2$ (@ex:fext-cbrt2-degree), so $[\mathbb{Q}(\theta) : \mathbb{Q}] = 3$. The number $\omega$ is a root of $x^2 + x + 1$ over $\mathbb{Q}(\theta)$. It is not in $\mathbb{Q}(\theta)$, since $\mathbb{Q}(\theta) \subset \mathbb{R}$ and $\omega$ is not real. So $x^2 + x + 1$ has no root in $\mathbb{Q}(\theta)$, and being of degree 2, it is irreducible over $\mathbb{Q}(\theta)$. Hence $[L : \mathbb{Q}(\theta)] = 2$ and
$$ [\mathbb{Q}(\sqrt[3]{2}, \omega) : \mathbb{Q}] = 2 \cdot 3 = 6 , $$
with the basis $1, \theta, \theta^2, \omega, \omega\theta, \omega\theta^2$. This is the left tower of @fig:fext-cbrt2-tower.
:::

::: figure fig:fext-cbrt2-tower {fig=a5-fext-cbrt2-tower width=0.8}
Two towers from $\mathbb{Q}$ to $\mathbb{Q}(\sqrt[3]{2}, \omega)$. Left: through $\mathbb{Q}(\sqrt[3]{2})$, with the degrees 3 and then 2. Right: through $\mathbb{Q}(\omega)$, with the degrees 2 and then 3. Both products are 6.
:::

The other tower in @fig:fext-cbrt2-tower goes through $\mathbb{Q}(\omega)$, of degree 2. The tower law with 6 gives $[L : \mathbb{Q}(\omega)] = 3$, so $x^3 - 2$ stays irreducible over $\mathbb{Q}(\omega)$, a fact that would be harder to check directly. The fields $\mathbb{Q}(\omega\theta)$ and $\mathbb{Q}(\omega^2\theta)$ are two more intermediate fields of degree 3. Chapter 6 shows that these four, with the two ends, are all of them.

## An element of degree 6

Let $\gamma = \sqrt 2 + \sqrt[3]{3}$. Its degree over $\mathbb{Q}$ is a degree of a field, and the tower law computes it without a single power of $\gamma$.

::: example ex:fext-sqrt2-cbrt3 (The degree of √2 + ∛3)
First, $\mathbb{Q}(\gamma) = \mathbb{Q}(\sqrt 2, \sqrt[3]{3})$. The inclusion $\subseteq$ is clear. For $\supseteq$, cube $\gamma - \sqrt 2 = \sqrt[3]{3}$:
$$ \gamma^3 - 3\sqrt 2\,\gamma^2 + 6\gamma - 2\sqrt 2 = 3 , \qquad\text{so}\qquad \sqrt 2 = \frac{\gamma^3 + 6\gamma - 3}{3\gamma^2 + 2} . $$
So $\sqrt 2 \in \mathbb{Q}(\gamma)$, and then $\sqrt[3]{3} = \gamma - \sqrt 2$ too. Now let $L = \mathbb{Q}(\sqrt 2, \sqrt[3]{3})$. It contains $\mathbb{Q}(\sqrt 2)$ of degree 2 and $\mathbb{Q}(\sqrt[3]{3})$ of degree 3, so 2 and 3 divide $[L : \mathbb{Q}]$ by @cor:fext-degree-divides, and so does 6. On the other hand, $\sqrt[3]{3}$ is a root of $x^3 - 3$ over $\mathbb{Q}(\sqrt 2)$, so $[L : \mathbb{Q}(\sqrt 2)] \le 3$ and $[L : \mathbb{Q}] \le 6$. Hence
$$ [\mathbb{Q}(\sqrt 2 + \sqrt[3]{3}) : \mathbb{Q}] = 6 . $$
:::

@fig:fext-tower shows the two towers that the argument uses.

So the minimal polynomial of $\gamma$ has degree 6. @exr:fext-sqrt2-cbrt3-minpoly computes it as
$$ x^6 - 6x^4 - 6x^3 + 12x^2 - 36x + 1 , $$
and the tests of `numfield` find the same polynomial by the method of the next section.

::: figure fig:fext-tower {fig=a5-fext-tower width=0.8}
The two towers of $\mathbb{Q}(\sqrt 2, \sqrt[3]{3})$. Through $\mathbb{Q}(\sqrt 2)$ the steps have the degrees 2 and 3; through $\mathbb{Q}(\sqrt[3]{3})$ they have the degrees 3 and 2. The degree 6 of the top is a multiple of 2 and of 3.
:::

## The compositum

In both examples the top field is the smallest field that contains two given fields.

::: definition def:fext-compositum (Compositum)
Let $E$ and $F$ be subfields of a field $L$. The **compositum** $EF$ is the smallest subfield of $L$ that contains $E$ and $F$, the intersection of all such subfields.
:::

::: lean def:fext-compositum
:::

If $E = K(\alpha_1, \dots, \alpha_r)$ and $F = K(\beta_1, \dots, \beta_s)$, then $EF = K(\alpha_1, \dots, \alpha_r, \beta_1, \dots, \beta_s)$. So $\mathbb{Q}(\sqrt 2)\mathbb{Q}(\sqrt 3) = \mathbb{Q}(\sqrt 2, \sqrt 3)$. The compositum depends on $L$: $E$ and $F$ must lie in one field before we can combine them. To bound its degree we need a lemma about domains.

::: lemma lem:fext-domain-field (A domain of finite dimension is a field)
Let $K$ be a field and $R$ an [[integral-domain|integral domain]] that contains $K$ as a subring. If $R$ has finite dimension as a space over $K$, then $R$ is a field.
:::

::: proof
Let $r \in R$ be nonzero. The map $\mu_r \colon R \to R$, $x \mapsto rx$, is $K$-linear. It is injective, since $rx = 0$ forces $x = 0$ in a domain. An injective linear map of a space of finite dimension to itself is surjective, so $rx = 1$ for some $x$.
:::

::: lean lem:fext-domain-field
:::

::: proposition prop:fext-compositum-degree (The degree of a compositum)
Let $E$ and $F$ be intermediate fields of $L/K$, with $E/K$ finite. Then:

1. $[EF : F] \le [E : K]$, and so $[EF : K] \le [E : K] \cdot [F : K]$.
2. If $[E : K]$ and $[F : K]$ are finite and coprime, then $[EF : K] = [E : K] \cdot [F : K]$.
:::

::: proof
1. Let $e_1, \dots, e_n$ be a basis of $E$ over $K$, and let $R$ be the set of sums $\sum_i f_ie_i$ with $f_i \in F$. It is closed under products, since each $e_ie_j$ lies in $E$ and is a $K$-combination of the $e_k$. So $R$ is a subring of $L$ that contains $E$ and $F$. It is a domain, as a subring of a field, and it has dimension at most $n$ over $F$. By @lem:fext-domain-field it is a field, so $EF \subseteq R$. The other inclusion holds since $EF$ is a field that contains the $f_i$ and the $e_i$. So $EF = R$ and $[EF : F] \le n$. The tower law over $F$ gives the second bound.
2. By 1, $[EF : K]$ is finite. By @cor:fext-degree-divides, $[E : K]$ and $[F : K]$ divide $[EF : K]$. They are coprime, so their product divides it, and 1 bounds it by that product.
:::

::: lean prop:fext-compositum-degree
:::

Part 2 gives the degree 6 of @ex:fext-sqrt2-cbrt3 again, with $E = \mathbb{Q}(\sqrt 2)$ and $F = \mathbb{Q}(\sqrt[3]{3})$. When the degrees are not coprime, the bound may be strict.

::: example ex:fext-compositum-strict (A compositum of degree 6, not 9)
Let $E = \mathbb{Q}(\theta)$ and $F = \mathbb{Q}(\omega\theta)$ with $\theta = \sqrt[3]{2}$, two fields of degree 3. Their compositum contains $\omega = \omega\theta/\theta$, so it is $\mathbb{Q}(\theta, \omega)$, of degree $6 < 3 \cdot 3$. Here $[EF : F] = 2$, less than $[E : K] = 3$.
:::

::: pitfall pit:fext-compositum-intersection (A trivial intersection does not make the degrees multiply)
For vector subspaces, $\dim(U + W) = \dim U + \dim W$ when $U \cap W = 0$. The analogue fails for fields. In @ex:fext-compositum-strict, $E \cap F$ has degree dividing 3 over $\mathbb{Q}$, and it is not 3 since $E \neq F$ ($E$ is real and $F$ is not). So $E \cap F = \mathbb{Q}$, and still $[EF : \mathbb{Q}] = 6$, not 9. Coprime degrees, as in @prop:fext-compositum-degree, are a safe test; a trivial intersection is not.
:::

::: check chk:fext-tower
1. Can an element of $\mathbb{Q}(\sqrt[3]{2}, \omega)$ have degree 4 over $\mathbb{Q}$?
2. Find $[\mathbb{Q}(\sqrt[4]{2}, i) : \mathbb{Q}]$, given that $x^4 - 2$ is irreducible over $\mathbb{Q}$.
3. What is the compositum of $\mathbb{Q}(\sqrt 2)$ and $\mathbb{Q}(\sqrt 8)$ in $\mathbb{R}$, and its degree?
:::
