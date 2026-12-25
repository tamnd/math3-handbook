---
title: Krasner's lemma
---

A coefficient of a polynomial over $\mathbb{Q}_p$ is known only up to a small error. What happens to the roots, and to the field that a root generates, if we change the coefficients a little? For the roots the answer is an estimate. As in Chapter 3, $\lVert g \rVert$ is the largest absolute value of a coefficient of $g(x)$.

::: lemma lem:lext-continuity (Roots depend continuously on the coefficients) {lean="none: the proof is long and is left to a later pass"}
Let $M$ be a nonarchimedean valued field. Let $g, h \in M[x]$ be monic of degree $n$, and suppose that $h(x)$ is a product of linear factors over $M$. For each root $\alpha \in M$ of $g(x)$ there is a root $\beta$ of $h(x)$ with
$$ \lvert \alpha - \beta \rvert \leq \bigl( \lVert g - h \rVert \cdot \max(1, \lvert \alpha \rvert)^{n - 1} \bigr)^{1/n} . $$ {#eq:lext-continuity}
:::

::: proof
Let $h(x) = \prod_i(x - \beta_i)$. The polynomial $g - h$ has degree at most $n - 1$, so
$$ \prod_{i = 1}^{n} \lvert \alpha - \beta_i \rvert = \lvert h(\alpha) \rvert = \lvert h(\alpha) - g(\alpha) \rvert \leq \lVert g - h \rVert \cdot \max(1, \lvert \alpha \rvert)^{n - 1} . $$
At least one of the $n$ factors on the left is not larger than the $n$-th root of the right side.
:::

The exponent $\frac1n$ is needed. For $g = x^n$ and $h = x^n - \pi$ the root $0$ of $g(x)$ has the distance $\lvert \pi \rvert^{1/n}$ from each root of $h(x)$.

For real numbers, a small change of $x^2$ to $x^2 + \varepsilon$ changes the field of a root from $\mathbb{R}$ to $\mathbb{C}$. For a polynomial with a multiple root this happens over $\mathbb{Q}_p$ too: the roots of $x^2 - \varepsilon$ generate different fields for different small $\varepsilon$. If the roots are different, the field is stable. The reason is the next theorem.

::: theorem thm:lext-krasner (Krasner's lemma)
Let $K$ be complete and nonarchimedean, and let $a, b \in \bar K$ with $a$ [[separable-element|separable]] over $K$. Suppose that
$$ \lvert b - a \rvert < \lvert a' - a \rvert \quad \text{for all conjugates } a' \neq a \text{ of } a \text{ over } K . $$ {#eq:lext-krasner}
Then $K(a) \subseteq K(b)$.
:::

::: proof
Let $a''$ be a conjugate of $a$ over $K(b)$. There is an isomorphism $\sigma \colon K(b, a) \to K(b, a'')$ over $K(b)$ with $\sigma(a) = a''$. It keeps the absolute value (@cor:lext-conjugates), so
$$ \lvert b - a'' \rvert = \lvert \sigma(b - a) \rvert = \lvert b - a \rvert . $$
Then $\lvert a'' - a \rvert \leq \max(\lvert a'' - b \rvert, \lvert b - a \rvert) = \lvert b - a \rvert$. Also $a''$ is a conjugate of $a$ over $K$. By @eq:lext-krasner this is possible only for $a'' = a$. So $a$ has no other conjugate over $K(b)$. Since $a$ is separable over $K(b)$, it lies in $K(b)$.
:::

::: lean thm:lext-krasner
:::

**Krasner's lemma** says that a point $b$ which is close to $a$ knows $a$: from $b$ and the elements of $K$ we can compute $a$ with field operations. @fig:lext-krasner shows the disk. It is as large as it can be with no other conjugate in it.

::: figure fig:lext-krasner {fig=t5-lext-krasner width=0.9}
The conjugates $a$, $a'$, $a''$ of $a = \sqrt[3]2$ over $\mathbb{Q}_2$. Each two have the distance $2^{-1/3}$. The open disk around $a$ with this radius contains no other conjugate. For each algebraic $b$ in this disk the field $K(b)$ contains $K(a)$. The element $a$ is the only one of the three that $K(b)$ must contain.
:::

::: proposition prop:lext-near-polynomials (Near polynomials give the same fields) {lean="none: the proof needs the continuity of the roots, which this library has not stated yet"}
Let $K$ be complete and nonarchimedean, and let $g \in K[x]$ be monic, irreducible and separable of degree $n \geq 2$. Let $a$ be a root of $g(x)$ in $\bar K$, let $\rho$ be the smallest distance of $a$ from another root, and $R = \max(1, \lvert a \rvert)$. Let $h \in K[x]$ be monic of degree $n$ with
$$ \lVert g - h \rVert < \frac{\rho^n}{R^{n - 1}} . $$ {#eq:lext-krasner-bound}
Then $h(x)$ is irreducible and separable, and it has a root $b$ with $\lvert a - b \rvert < \rho$ and $K(b) = K(a)$.
:::

::: proof
By @lem:lext-continuity in $\bar K$ there is a root $b$ of $h(x)$ with $\lvert a - b \rvert < \rho$. By Krasner's lemma $K(a) \subseteq K(b)$. Hence
$$ n = [K(a) : K] \leq [K(b) : K] \leq n , $$
so $K(a) = K(b)$, and $h(x)$ is the minimal polynomial of $b$. An element of the separable extension $K(a)$ is separable, so $h(x)$ is separable.
:::

The numbers $\rho$ and $R$ do not depend on the choice of the root $a$, since conjugates have the same size.

::: example ex:lext-near-cubic (The fields near $\sqrt[3]2$)
Let $g(x) = x^3 - 2$ over $\mathbb{Q}_2$. The roots are $a$, $a\zeta$ and $a\zeta^2$ with $\zeta^2 + \zeta + 1 = 0$. Now $1 - \zeta$ is a unit, because its norm is $3$. So $\rho = \lvert a \rvert = 2^{-1/3}$ and $R = 1$, and the bound is $\rho^3 = \frac12$. We can change the three coefficients by multiples of $4$, and the field $\mathbb{Q}_2(\sqrt[3]2)$ stays. For example, $x^3 + 4x + 6$ has a root in $\mathbb{Q}_2(\sqrt[3]2)$ which generates this field.

The bound is sufficient but not necessary. In @sec:lunr-tame we show that every cubic polynomial whose Newton polygon has only one side, of slope $-\frac13$, gives the same field, for example $x^3 + 2x + 2$.
:::

::: corollary cor:lext-number-field (Local fields come from number fields) {lean="none: the proof needs the proposition on near polynomials, which this library has not stated yet"}
Let $E$ be an extension of $\mathbb{Q}_p$ of finite degree $n$. There is a number field $F \subseteq E$ of degree $n$ over $\mathbb{Q}$ that is dense in $E$. So $E$ is the completion of $F$ at a place over $p$.
:::

::: proof
For $n = 1$ take $F = \mathbb{Q}$. Let $n \geq 2$, and $E = \mathbb{Q}_p(a)$ with the minimal polynomial $g(x)$ of $a$ (@thm:sepn-primitive-element). Since $\mathbb{Q}$ is dense in $\mathbb{Q}_p$, there is a monic $h \in \mathbb{Q}[x]$ of degree $n$ with @eq:lext-krasner-bound. It has a root $b$ with $\mathbb{Q}_p(b) = E$, and it is irreducible over $\mathbb{Q}_p$, so also over $\mathbb{Q}$. Hence $F = \mathbb{Q}(b)$ has the degree $n$. The elements $1, b, \dots, b^{n - 1}$ are a basis of $E$ over $\mathbb{Q}_p$, and $\mathbb{Q}$ is dense in $\mathbb{Q}_p$. So $F = \bigoplus \mathbb{Q}b^i$ is dense in $E$, and we apply @cor:lcmp-recognize.
:::

So every local field of characteristic $0$ is a completion of a number field (@thm:lcdv-classification).

::: check chk:lext-krasner
1. Let $a = \sqrt3 \in \bar{\mathbb{Q}}_5$. For which radius does Krasner's lemma apply? Give a $b \in \mathbb{Q}_5(\sqrt3)$, $b \neq a$, in this disk.
2. Let $K = \mathbb{F}_p((t))$, $a^p = t$ and $b = 0$. Which hypothesis of the theorem fails, and does the conclusion hold?
3. Compute the bound of @prop:lext-near-polynomials for $x^2 - 5$ over $\mathbb{Q}_2$. Show with $x^2 - 9$ that it is sharp here.
:::
