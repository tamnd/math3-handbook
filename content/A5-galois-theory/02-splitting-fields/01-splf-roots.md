---
title: Where are the roots?
---

A polynomial over a field $K$ may have no root in $K$. Chapter 1 adjoined one root at a time. This section asks for all the roots at once, and starts with three small polynomials.

1. The polynomial $x^2 + 1$ has no root in $\mathbb{R}$, since a real square is not negative. In $\mathbb{C} = \mathbb{R}(i)$ it factors as $(x - i)(x + i)$.
2. The polynomial $x^2 - 2$ has no root in $\mathbb{Q}$. In $\mathbb{Q}(\sqrt 2)$ it factors as $(x - \sqrt 2)(x + \sqrt 2)$.
3. The polynomial $x^2 + x + 1$ has no root in $\mathbb{F}_2$, since it takes the value 1 at 0 and at 1. In $\mathbb{F}_4 = \mathbb{F}_2(\alpha)$ with $\alpha^2 = \alpha + 1$, it factors as $(x - \alpha)(x - \alpha - 1)$. Indeed $\alpha + (\alpha + 1) = 1$ and $\alpha(\alpha + 1) = \alpha^2 + \alpha = 1$, and these are the coefficients, since $-1 = 1$ in $\mathbb{F}_2$.

In each case one root was enough. Once the field contains one root of a monic quadratic, the other root is the coefficient of $x$ with its sign changed, minus the first root. So the field contains both roots.

::: definition def:splf-splits (Splitting of a polynomial)
Let $L/K$ be an extension and $f \in K[x]$ a polynomial of degree $n \geq 1$. Then $f$ **splits** over $L$ when
$$ f = c\,(x - \alpha_1)(x - \alpha_2) \cdots (x - \alpha_n) $$
with $c \in K$ and $\alpha_1, \dots, \alpha_n \in L$. A split polynomial over $L$ is one that splits over $L$.
:::

::: lean def:splf-splits
:::

The $\alpha_i$ need not be distinct, and $c$ is the leading coefficient of $f$. If $f$ splits over $L$, then $\alpha_1, \dots, \alpha_n$ are all its roots in $L$, and in every larger field. A root $\beta$ in a larger field gives $c\prod(\beta - \alpha_i) = 0$, so $\beta$ is one of the $\alpha_i$. By the factor theorem (A4, @prop:pring-factor-theorem), $f$ splits over $L$ exactly when it has $n$ roots in $L$ counted with multiplicity.

::: proposition prop:splf-split-factors (Splitting and factors)
Let $L/K$ be an extension and $f = gh$ with $g, h \in K[x]$ of degree at least 1. Then $f$ splits over $L$ exactly when $g$ and $h$ both split over $L$.
:::

::: proof
If $g$ and $h$ split, then multiplying their factorizations gives one of $f$. Conversely, let $f$ split as in @def:splf-splits. The ring $L[x]$ is a principal ideal domain, so it has unique factorization (A4, @thm:ufd-pid-ufd), and the irreducible factors of $f$ in $L[x]$ are the $x - \alpha_i$. So every factor of $f$ in $L[x]$, and in particular $g$ and $h$, is a constant times a product of some of them.
:::

::: lean prop:splf-split-factors
:::

## The cube roots of 2

Now take $f = x^3 - 2$ over $\mathbb{Q}$ and $\theta = \sqrt[3]{2}$. In $\mathbb{Q}(\theta)$ the polynomial has the root $\theta$, and division by $x - \theta$ gives
$$ x^3 - 2 = (x - \theta)(x^2 + \theta x + \theta^2) . $$
The quadratic factor has the discriminant $\theta^2 - 4\theta^2 = -3\theta^2 < 0$, so it has no real root. The field $\mathbb{Q}(\theta)$ lies in $\mathbb{R}$, so $x^3 - 2$ does not split over $\mathbb{Q}(\theta)$. The other two roots are $\omega\theta$ and $\omega^2\theta$, at the corners of the triangle of @fig:splf-opening. Here one root was not enough.

The same holds for the other two roots. The map $\mathbb{Q}[x]/(x^3 - 2) \to \mathbb{Q}(\omega\theta)$ that sends the class of $x$ to $\omega\theta$ is an isomorphism (@thm:fext-simple-structure). Compose it with the inverse of the same map for $\theta$. The result is an isomorphism $\mathbb{Q}(\theta) \to \mathbb{Q}(\omega\theta)$ that sends $\theta$ to $\omega\theta$. If $x^3 - 2$ split over $\mathbb{Q}(\omega\theta)$, then the isomorphism back would make it split over $\mathbb{Q}(\theta)$. So no field of degree 3 over $\mathbb{Q}$ contains all three roots.

A field with all three roots contains $\theta$ and $\omega = \omega\theta/\theta$, so it contains $\mathbb{Q}(\theta, \omega)$. That field has degree 6 over $\mathbb{Q}$ (@ex:fext-cbrt2-omega). So the answer to the question of the opening is 6, twice the degree of one root.

::: pitfall pit:splf-one-root (One root does not give all the roots)
For a quadratic, one root gives the other. For a cubic it may not: $\mathbb{Q}(\sqrt[3]{2})$ contains one root of $x^3 - 2$ and misses two. For some cubics one root is enough. @ex:splf-cubic-one-root shows that each root of $x^3 - 3x + 1$ is a polynomial in any other root.
:::

::: check chk:splf-roots
1. Does $x^2 + 1$ split over $\mathbb{F}_2$? Over $\mathbb{F}_3$? Over $\mathbb{F}_5$?
2. Factor $x^4 - 4$ over $\mathbb{Q}$, over $\mathbb{Q}(\sqrt 2)$ and over $\mathbb{Q}(\sqrt 2, i)$. Over which of these fields does it split?
3. Let $f \in K[x]$ have degree 2 with one root $\alpha \in L$. Write the other root in terms of $\alpha$ and the coefficients of $f$.
:::
