---
title: The extension of the absolute value
---

Now we construct the extension. The case of an archimedean complete field is short. By @thm:labs-archimedean the field is $\mathbb{R}$ or $\mathbb{C}$ with a power of the usual absolute value. The only proper finite extension is $\mathbb{C}$ over $\mathbb{R}$, and $\lvert z \rvert = \lvert z\bar z \rvert^{1/2} = \lvert N_{\mathbb{C}/\mathbb{R}}(z) \rvert^{1/2}$. So the formula holds there. In the rest of this section the absolute values are nonarchimedean.

We need the norm of an element that does not generate $L$. Let $a \in L$ have the minimal polynomial $f(x) = x^m + \dots + a_1x + a_0$ over $K$, and let $n = [L : K]$. As a vector space over $K(a)$, $L$ is a sum of $n/m$ copies of $K(a)$. So multiplication by $a$ has on $L$ the determinant
$$ N_{L/K}(a) = \bigl( (-1)^ma_0 \bigr)^{n/m} , $$ {#eq:lext-norm-power}
by part 4 of @prop:fext-norm-multiplicative.

::: theorem thm:lext-extension (Extension of an absolute value)
Let $K$ be complete with a nonarchimedean absolute value, and let $L$ be an extension of $K$ of finite degree $n$. Then
$$ \lvert a \rvert = \lvert N_{L/K}(a) \rvert^{1/n} , \qquad a \in L , $$ {#eq:lext-extension}
is the only absolute value on $L$ that extends the one of $K$. It is nonarchimedean, and $L$ is complete. The valuation ring $\mathcal{O}_L$ is the [[integral-closure]] of $\mathcal{O}_K$ in $L$.
:::

::: proof
**Plan.** Uniqueness and completeness are @cor:lext-unique. For the existence we show that the elements with $\lvert a \rvert \leq 1$ are the integral ones. These form a ring, and this gives the triangle inequality.

**Integral elements.** Let $B$ be the integral closure of $\mathcal{O}_K$ in $L$. We claim, for $a \in L$,
$$ a \in B \iff N_{L/K}(a) \in \mathcal{O}_K . $$ {#eq:lext-integral}
Let $f(x)$ be the minimal polynomial of $a$, with the constant term $a_0$. By @eq:lext-norm-power the norm of $a$ is in $\mathcal{O}_K$ exactly when $a_0$ is. If $a \in B$, then $f(x) \in \mathcal{O}_K[x]$ by @lem:intx-minpoly, because a valuation ring is integrally closed. So $a_0 \in \mathcal{O}_K$. Conversely, let $a_0 \in \mathcal{O}_K$. The polynomial $f(x)$ is irreducible and monic, so $f(x) \in \mathcal{O}_K[x]$ by part 2 of @cor:lhen-ends. This is the step that needs a complete field. Hence $a \in B$.

**The absolute value.** The function @eq:lext-extension is multiplicative, it is $0$ only at $0$, and for $c \in K$ it gives $\lvert c^n \rvert^{1/n} = \lvert c \rvert$. Let $a, b \in L$ with $\lvert a \rvert \leq \lvert b \rvert$ and $b \neq 0$. Then $\lvert a/b \rvert \leq 1$, so $a/b \in B$ by @eq:lext-integral. The set $B$ is a ring, so $1 + a/b \in B$, and $\lvert 1 + a/b \rvert \leq 1$. We multiply by $\lvert b \rvert$ and get $\lvert a + b \rvert \leq \lvert b \rvert = \max(\lvert a \rvert, \lvert b \rvert)$. By @eq:lext-integral again, $\mathcal{O}_L = B$.
:::

::: lean thm:lext-extension
:::

The absolute value does not depend on the field $L$ in which we compute it. If $a$ has the minimal polynomial $x^m + \dots + a_0$ over $K$, then
$$ \lvert a \rvert = \lvert a_0 \rvert^{1/m} , \qquad v(a) = \tfrac1m v(a_0) . $$ {#eq:lext-from-minpoly}
This also follows from @eq:lext-norm-power. So the absolute value extends to every algebraic extension, finite or not.

::: corollary cor:lext-conjugates (The algebraic closure)
Let $K$ be complete and nonarchimedean, and let $\bar K$ be an [[algebraic-closure]] of $K$.

1. There is exactly one absolute value on $\bar K$ that extends the one of $K$.
2. Let $M$ and $M'$ be fields between $K$ and $\bar K$, and let $\sigma \colon M \to M'$ be a homomorphism that is the identity on $K$. Then $\lvert \sigma(x) \rvert = \lvert x \rvert$ for all $x \in M$. In particular, conjugate elements over $K$ have the same absolute value.
3. If the valuation of $K$ is discrete and $v = v_K$ on $K$, then $v(\bar K^\times) = \mathbb{Q}$.
:::

::: proof
1. Each two elements of $\bar K$ lie in a finite extension of $K$, so @eq:lext-from-minpoly defines an absolute value on $\bar K$. It is the only one, since it is the only one on each finite extension.
2. The elements $x$ and $\sigma(x)$ have the same minimal polynomial over $K$.
3. By @eq:lext-from-minpoly the values are rational. A root of $x^m = \pi$ has the valuation $\frac1m$, so all rational numbers occur.
:::

::: lean cor:lext-conjugates
:::

::: example ex:lext-sizes (Four sizes)
1. Over $\mathbb{Q}_2$ the element $6 + \sqrt2$ has the norm $34$. So $\lvert 6 + \sqrt2 \rvert = \lvert 34 \rvert^{1/2} = 2^{-1/2}$.
2. Let $\zeta$ be a root of unity of order $3$ in $\bar{\mathbb{Q}}_3$, and $a = \zeta - 1$. Then $a$ is a root of $(x + 1)^2 + (x + 1) + 1 = x^2 + 3x + 3$. This is irreducible over $\mathbb{Q}_3$, since its discriminant $-3$ has an odd valuation and is not a square. So $\lvert \zeta - 1 \rvert = 3^{-1/2}$.
3. Let $a \in \bar{\mathbb{Q}}_2$ be a root of $x^2 - x + 8$. This polynomial is reducible over $\mathbb{Q}_2$: it is $x(x - 1)$ modulo $2$, and Hensel's lemma gives two roots in $\mathbb{Z}_2$. Their product is $8$ and their sum is $1$, so one has the size $\frac18$ and the other the size $1$. The formula @eq:lext-from-minpoly is not for this polynomial.
:::

::: pitfall pit:lext-minimal (First check that the polynomial is irreducible)
The last example shows the usual error. The constant term gives the size of a root only for an irreducible polynomial over $K$. For a reducible polynomial it gives only the product of the sizes of all roots. @sec:lext-newton-polygon shows how to find the sizes of all roots without a factorization.
:::

::: check chk:lext-extension
1. Compute $\lvert 2 + i \rvert$ in $\mathbb{Q}_5(i)$. Why is the answer not decided by the norm $5$ of $2 + i$ over $\mathbb{Q}$?
2. Which hypothesis of the theorem fails for $\mathbb{Q}(\sqrt2)$ and the $7$-adic absolute value, and which step of the proof fails?
3. Let $K$ be complete and nonarchimedean, and let $a \in \bar K$ with $\lvert a \rvert < 1$. Show that all coefficients of the minimal polynomial of $a$, except the first, are in $\mathfrak{m}_K$.
:::
