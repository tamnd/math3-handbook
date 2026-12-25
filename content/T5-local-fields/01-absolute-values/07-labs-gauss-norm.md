---
title: The Gauss norm
---

## The largest term

Now let the field of constants have an absolute value of its own, like $\mathbb{Q}_2$. How large should a polynomial be? We decide how large $x$ is, and then take the size of the largest term.

Let $K$ be a nonarchimedean valued field and $r > 0$ a real number. For $g = a_0 + a_1x + \dots + a_nx^n \in K[x]$ we set
$$ \lVert g \rVert_r = \max_{0 \leq i \leq n} \lvert a_i \rvert r^i . $$ {#eq:labs-gauss-norm}
For $r = 1$ we write $\lVert g \rVert$, the largest size of a coefficient.

::: example ex:labs-gauss-two (The norms of $2x^2 + x + 2$)
Let $K = \mathbb{Q}_2$ and $g = 2x^2 + x + 2$. The three terms have the sizes $\frac12$, $r$ and $\frac{r^2}{2}$. So
$$ \lVert g \rVert_r = \begin{cases} \frac12 & \text{if } r \leq \frac12 , \\ r & \text{if } \frac12 \leq r \leq 2 , \\ \frac{r^2}{2} & \text{if } r \geq 2 . \end{cases} $$
At $r = \frac12$ the terms $2$ and $x$ are equally large, and at $r = 2$ the terms $x$ and $2x^2$ are. For all other $r$ exactly one term is the largest. On a logarithmic scale the norm is a chain of three straight pieces with the slopes $0$, $1$, $2$ (@fig:labs-gauss-norm).
:::

::: figure fig:labs-gauss-norm {fig=t5-labs-gauss-norm width=0.8}
The Gauss norm of $2x^2 + x + 2$ over $\mathbb{Q}_2$. Horizontal: $\log_2 r$. Vertical: $\log_2$ of the size of each term, $-1$, $\log_2 r$ and $2\log_2 r - 1$. The norm is the thick upper edge, with corners at $r = \frac12$ and $r = 2$.
:::

The two corners have a meaning. Let $\xi$ be a zero of $g$ in $\mathbb{Q}_2$ or in a larger valued field. Three terms with the sum $0$ cannot have exactly one largest term. So $\lvert \xi \rvert$ is $\frac12$ or $2$. Both occur: the discriminant $-15$ is $1$ modulo $8$, so it is a square in $\mathbb{Q}_2$ (@prop:padl-squares). The two zeros have the product $1$ and the sum $-\frac12$ of size $2$, so their sizes are $2$ and $\frac12$. Chapter 5 turns this into a method, the Newton polygon.

## The norm is multiplicative

::: theorem thm:labs-gauss-norm (Gauss norm)
Let $K$ be a nonarchimedean valued field and $r > 0$.

1. We have $\lVert gh \rVert_r = \lVert g \rVert_r \lVert h \rVert_r$ and $\lVert g + h \rVert_r \leq \max(\lVert g \rVert_r, \lVert h \rVert_r)$ for all $g, h \in K[x]$. Hence $\bigl\lVert \frac gh \bigr\rVert_r = \frac{\lVert g \rVert_r}{\lVert h \rVert_r}$ is a well-defined nonarchimedean absolute value on $K(x)$. It extends the one of $K$, and $\lVert x \rVert_r = r$.
2. Let $\lvert f \rvert'$ be a nonarchimedean absolute value on $K(x)$ that extends the one of $K$, with $\lvert x \rvert' \leq r$. Then $\lvert g \rvert' \leq \lVert g \rVert_r$ for all $g \in K[x]$.
3. For $r = 1$ the residue field of $K(x)$ is $k(\bar x)$, where $k$ is the residue field of $K$, and $\bar x$ is transcendental over $k$.
:::

::: lean thm:labs-gauss-norm
:::

This absolute value is the **Gauss norm** for the radius $r$. Only the product rule needs an idea. The products in a coefficient of $gh$ could cancel. So we look for a coefficient in which one product is larger than all others.

::: proof
1. The rule for the sum follows from the strong triangle inequality for each coefficient. For $g = 0$ or $h = 0$ the product rule is true. Let $g = \sum a_ix^i$ and $h = \sum b_jx^j$ be nonzero. Each product satisfies $\lvert a_ib_j \rvert r^{i + j} \leq \lVert g \rVert_r \lVert h \rVert_r$, so $\lVert gh \rVert_r \leq \lVert g \rVert_r \lVert h \rVert_r$.

For the other direction let $m$ be the smallest index with $\lvert a_m \rvert r^m = \lVert g \rVert_r$, and $n$ the smallest index with $\lvert b_n \rvert r^n = \lVert h \rVert_r$. The coefficient of $x^{m + n}$ in $gh$ is the sum of all $a_ib_j$ with $i + j = m + n$. If $(i, j) \neq (m, n)$, then $i < m$ or $j < n$. So one of the two factors $\lvert a_i \rvert r^i$, $\lvert b_j \rvert r^j$ is smaller than the norm, and
$$ \lvert a_ib_j \rvert r^{m + n} < \lVert g \rVert_r \lVert h \rVert_r = \lvert a_mb_n \rvert r^{m + n} . $$
The sum has exactly one largest term. By @eq:padl-isosceles its size is $\lvert a_mb_n \rvert$. So $\lVert gh \rVert_r \geq \lVert g \rVert_r \lVert h \rVert_r$.

If $\frac gh = \frac{g_1}{h_1}$, then $gh_1 = g_1h$, and the product rule shows that the quotient of the norms is the same. For a sum we write two fractions with one denominator $h$. Then $\bigl\lVert \frac{g + g_1}{h} \bigr\rVert_r \leq \max\bigl(\bigl\lVert \frac gh \bigr\rVert_r, \bigl\lVert \frac{g_1}{h} \bigr\rVert_r\bigr)$.

2. By the strong triangle inequality $\lvert g \rvert' \leq \max_i \lvert a_i \rvert (\lvert x \rvert')^i \leq \lVert g \rVert_r$.

3. Let $f \in K(x)$ with $\lVert f \rVert \leq 1$. We write $f = \frac gh$ and divide $g$ and $h$ by a largest coefficient of $h$. Then $\lVert h \rVert = 1$ and $\lVert g \rVert \leq 1$. So both have coefficients in $\mathcal{O}_K$, and we can reduce them to $\bar g, \bar h \in k[\bar x]$ with $\bar h \neq 0$. The quotient $\bar f = \frac{\bar g}{\bar h} \in k(\bar x)$ depends only on $f$, since $gh_1 = g_1h$ gives $\bar g\bar h_1 = \bar g_1\bar h$. The map $f \mapsto \bar f$ is a homomorphism of rings onto $k(\bar x)$. Its kernel is given by $\bar g = 0$, that is, by $\lVert f \rVert < 1$.
:::

The theorem allows the trivial absolute value on $K$. Then $\lVert g \rVert_r$ is the largest $r^i$ with $a_i \neq 0$. For $r < 1$ this is the place $x$ of $K(x)$, for $r > 1$ it is the place $\infty$, and for $r = 1$ it is trivial. For $K = \mathbb{Q}$ with $\lvert x \rvert_p$ we get one place of $\mathbb{Q}(x)$ for each radius $r > 0$. These are uncountably many places over one prime $p$.

## Gauss's lemma in one line

Let $R$ be a unique factorization domain with the field of fractions $K$. For a prime element $\pi$ of $R$ let $\lVert g \rVert$ be the Gauss norm for the $\pi$-adic absolute value. For $g \in R[x]$ this norm is the $\pi$-adic size of the [[polynomial-content|content]] of $g$ (@def:pring-content). So the product rule for all $\pi$ says that $\operatorname{cont}(gh)$ and $\operatorname{cont}(g)\operatorname{cont}(h)$ are associated (@prop:pring-content-product). In particular the product of two primitive polynomials is primitive, which is @thm:pring-gauss-lemma.

::: corollary cor:labs-monic-factors (Monic factors are integral)
Let $K$ be a nonarchimedean valued field, let $g \in \mathcal{O}_K[x]$ be monic, and let $g = g_1g_2$ with monic $g_1, g_2 \in K[x]$. Then $g_1$ and $g_2$ have coefficients in $\mathcal{O}_K$.
:::

::: proof
A monic polynomial has a coefficient $1$, so $\lVert g_1 \rVert \geq 1$ and $\lVert g_2 \rVert \geq 1$. The product is $\lVert g \rVert = 1$. So both norms are $1$.
:::

::: lean cor:labs-monic-factors
:::

::: pitfall pit:labs-max-points (The norm is not the largest value)
For $x_0 \in \mathcal{O}_K$ we have $\lvert g(x_0) \rvert \leq \lVert g \rVert$, but the bound need not be reached. Over $\mathbb{Q}_2$ the polynomial $g = x^2 - x$ has $\lVert g \rVert = 1$. For $x_0 \in \mathbb{Z}_2$ the number $x_0(x_0 - 1)$ is even, so all values have size at most $\frac12$. The reason is that $\bar g = \bar x^2 - \bar x$ is not zero but vanishes on all of $\mathbb{F}_2$. If the residue field is infinite, there is $x_0 \in \mathcal{O}_K$ with $\lvert g(x_0) \rvert = \lVert g \rVert$.
:::

::: check chk:labs-gauss-norm
1. Compute $\lVert 6x^3 + x + 4 \rVert_r$ over $\mathbb{Q}_2$ for $r = \frac14$, $1$ and $4$.
2. For which $r$ do two terms of this polynomial have the largest size?
3. Where does the proof of part 1 fail for the usual absolute value on $\mathbb{Q}$? Test $g = h = x + 1$ with $r = 1$.
:::
