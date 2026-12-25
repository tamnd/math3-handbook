---
title: CM fields
---

The fields $\mathbb{Q}(\sqrt2)$ and $\mathbb{Q}(\sqrt2, i)$ have degrees $2$ and $4$, but both have unit rank $1$. The larger field has more roots of unity. Does it have new units of infinite order? In this section we compare the units of two such fields.

::: definition def:unth-cm (CM field)
A **CM field** is a number field $K$ that has no real embedding and is an extension of degree $2$ of a [[totally-real-field|totally real]] field $K^+$.
:::

::: lean def:unth-cm
:::

Every imaginary quadratic field is a CM field with $K^+ = \mathbb{Q}$. The letters stand for *complex multiplication*, a theory that starts with elliptic curves, where the imaginary quadratic fields occur. If $K^+$ has degree $m$, then $K$ has degree $2m$ and the signature $(0, m)$. So both fields have the unit rank $m - 1$.

Write $K = K^+(\sqrt\delta)$ with $\delta \in K^+$. Since $K$ has no real embedding, $\delta$ is negative at every embedding of $K^+$. Let $c$ be the automorphism of $K$ over $K^+$ with $c(\sqrt\delta) = -\sqrt\delta$. For every embedding $\sigma$ of $K$ the number $\sigma(\sqrt\delta)$ is purely imaginary, and $\sigma(K^+) \subset \mathbb{R}$. So
$$ \sigma(c(\alpha)) = \overline{\sigma(\alpha)} \qquad \text{for all } \alpha \in K \text{ and all } \sigma . $$ {#eq:unth-conjugation}
In a CM field complex conjugation is thus one automorphism, the same at every embedding. We write $\bar\alpha$ for $c(\alpha)$. The field $K^+$ is the set of all $\alpha$ with $\bar\alpha = \alpha$, so it is determined by $K$. We call $K^+$ the *real subfield* of $K$.

::: proposition prop:unth-cm (Units of a CM field)
Let $K$ be a CM field, and let $E = \mathcal{O}_K^{\times}$ and $E^+ = \mathcal{O}_{K^+}^{\times}$.

1. For every $u \in E$ the quotient $u/\bar u$ is a root of unity.
2. The index $[E : \mu_KE^+]$ is $1$ or $2$. It is $2$ exactly when $u/\bar u$ is not a square in $\mu_K$ for some $u \in E$.
:::

::: lean prop:unth-cm
:::

The proof is @exr:unth-cm. Part 1 is Kronecker's theorem, since $u/\bar u$ has absolute value $1$ at every embedding. Part 2 studies the homomorphism $u \mapsto u/\bar u$ from $E$ to $\mu_K$. So up to a factor $2$ all units come from the real subfield and from the roots of unity. In general nothing of this kind is true. The field $\mathbb{Q}(\sqrt2, \sqrt3)$ has the unit rank $3$, and $\mathbb{Q}(\sqrt2)$ has the unit rank $1$.

The proposition also compares the regulators. A unit of $K^+$ has the coordinate $\log\lvert\sigma_i(u)\rvert$ in $\operatorname{Log}_{K^+}$, and $2\log\lvert\sigma_i(u)\rvert$ in $\operatorname{Log}_K$. So fundamental units of $K^+$ have the determinant $2^{m-1}R_{K^+}$ in $K$, and @eq:unth-index gives
$$ R_K = \frac{2^{m-1}}{[E : \mu_KE^+]}\,R_{K^+} . $$ {#eq:unth-cm-regulator}

::: example ex:unth-zeta-5 (The units of $\mathbb{Q}(\zeta_5)$)
Let $\zeta = \zeta_5$ and $K = \mathbb{Q}(\zeta)$. Then $\mathcal{O}_K = \mathbb{Z}[\zeta]$ (@ex:nrmd-cyclotomic) and $\mu_K = \{\pm\zeta^k\}$. Indeed the order of $\mu_K$ is a multiple of $10$ on which Euler's function has a value that divides $4$ (@prop:nfld-roots-of-unity), and only $10$ has this property. The number $\zeta + \zeta^{-1} = (\sqrt5 - 1)/2$ is real, so $K^+ = \mathbb{Q}(\sqrt5)$.

Let $u$ be a unit. We claim that $u/\bar u$ is $\zeta^k$ and not $-\zeta^k$. Let $\lambda = 1 - \zeta$. Its norm is the value of $x^4 + x^3 + x^2 + x + 1$ at $1$, which is $5$. Write $u = g(\zeta)$ with $g \in \mathbb{Z}[x]$. Modulo $\lambda$ we have $\zeta \equiv 1$, so $u \equiv g(1) \equiv \bar u$. If $u = -\zeta^k\bar u$, then $u \equiv -u$ and $2u \equiv 0$ modulo $\lambda$. But $u$ is a unit and $\mathcal{O}_K/(\lambda)$ has $5$ elements, so $2u \not\equiv 0$.

Hence $u = \zeta^k\bar u$. Choose $j$ with $2j \equiv k \pmod 5$. Then $\zeta^{-j}u$ is equal to its conjugate, so it is a real unit. The units of $\mathbb{Q}(\sqrt5)$ are $\pm\varphi^l$ with the golden ratio $\varphi = (1 + \sqrt5)/2$. Indeed a unit $(a + b\sqrt5)/2 > 1$ has $a, b \geq 1$, so $\varphi$ is the smallest one. We have found all units of $K$, and @fig:unth-cm shows some of them:
$$ u = \pm\zeta^j\varphi^l , \qquad 0 \leq j \leq 4, \quad l \in \mathbb{Z} . $$
The index is $1$, and $R_K = 2\log\varphi = 0.962\ldots$.
:::

::: figure fig:unth-cm {fig=t2-unth-cm width=0.6}
Units of $\mathbb{Q}(\zeta_5)$ in the complex plane. Each unit is a real unit $\varphi^l$, drawn on the positive axis, and a turn by a multiple of $36^\circ$. The circles belong to $l = -1, 0, 1, 2$, and the arc is the turn from $\varphi$ to $1 + \zeta_5$.
:::

The figure uses one embedding. The other embedding sends $\varphi$ to $-1/\varphi$, so it exchanges large and small circles. The argument used only that $\mathcal{O}_K = \mathbb{Z}[\zeta]$ and that $\lambda$ has an odd norm. So it holds for $\mathbb{Q}(\zeta_p)$ with every odd prime $p$: each unit is a root of unity times a real unit. Chapter 9 uses this for the equation of Fermat.

::: example ex:unth-zeta-12 (A CM field with index 2)
Let $\zeta = \zeta_{12}$ and $K = \mathbb{Q}(\zeta) = \mathbb{Q}(\sqrt3, i)$, with $K^+ = \mathbb{Q}(\sqrt3)$. The minimal polynomial of $\zeta$ is $x^4 - x^2 + 1$, with the value $1$ at $x = 1$. So $u = 1 - \zeta$ has norm $1$, and it is a unit. We compute
$$ \frac u{\bar u} = \frac{1 - \zeta}{1 - \zeta^{-1}} = -\zeta = \zeta^7 . $$
The group $\mu_K$ is generated by $\zeta$ and has order $12$, by the same reason as in @ex:unth-zeta-5, and $\zeta^7$ is not a square in it. So the index is $2$. The reason is visible in $u^2 = -\zeta\,u\bar u = -\zeta(2 - \sqrt3)$. The unit $2 - \sqrt3$ is not a square in $K^+$, but it becomes a square in $K$ after multiplication by a root of unity.
:::

::: check chk:unth-cm
1. Which of the fields $\mathbb{Q}(\sqrt{-5})$, $\mathbb{Q}(\sqrt[4]2)$, $\mathbb{Q}(\zeta_7)$ and $\mathbb{Q}(\sqrt2, \sqrt{-3})$ are CM fields? Find $K^+$ for those.
2. Write the unit $1 + \zeta_5$ as $\pm\zeta_5^j\varphi^l$.
3. Compute $R_K$ for $K = \mathbb{Q}(\zeta_{12})$.
:::
