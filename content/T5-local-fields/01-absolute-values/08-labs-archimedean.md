---
title: Complete fields with an archimedean absolute value
---

## A weaker triangle inequality

How much of the triangle inequality do we need? The next lemma says that the factor $2$ is the border.

::: lemma lem:labs-factor-two (The factor two)
Let $K$ be a field, and let $x \mapsto \lvert x \rvert$ be a function from $K$ to the real numbers $\geq 0$ with $\lvert x \rvert = 0$ only for $x = 0$, with $\lvert xy \rvert = \lvert x \rvert \lvert y \rvert$, and with
$$ \lvert x + y \rvert \leq 2\max(\lvert x \rvert, \lvert y \rvert) $$ {#eq:labs-factor-two}
for all $x, y \in K$. Then $\lvert x + y \rvert \leq \lvert x \rvert + \lvert y \rvert$ for all $x, y$. So the function is an absolute value.
:::

::: proof
We use @eq:labs-factor-two $m$ times and get $\lvert x_1 + \dots + x_{2^m} \rvert \leq 2^m\max_i \lvert x_i \rvert$. For $n$ terms we choose $m$ with $n \leq 2^m < 2n$ and add zeros. So
$$ \lvert x_1 + \dots + x_n \rvert \leq 2n\max_i \lvert x_i \rvert . $$ {#eq:labs-many-terms}
In particular $\lvert n \cdot 1 \rvert \leq 2n$ for integers $n \geq 1$. The binomial formula has $n + 1$ terms, and a maximum is at most the sum. Hence
$$ \lvert x + y \rvert^n \leq 2(n + 1)\max_i \Bigl( 2\binom ni \lvert x \rvert^i\lvert y \rvert^{n - i} \Bigr) \leq 4(n + 1)(\lvert x \rvert + \lvert y \rvert)^n . $$
We take the $n$-th root and let $n \to \infty$.
:::

Conversely, every absolute value satisfies @eq:labs-factor-two. So a function with the first two properties and $\lvert x + y \rvert \leq C\max(\lvert x \rvert, \lvert y \rvert)$ for some $C$ is a power of an absolute value: we take $s > 0$ with $C^s \leq 2$, and then $\lvert x \rvert^s$ is one. For $\lvert z \rvert_\infty^2$ on $\mathbb{C}$ the best constant is $C = 4$, and $s = \frac12$.

## Ostrowski's second theorem

::: theorem thm:labs-archimedean (Ostrowski's theorem on complete fields)
Let $K$ be a complete valued field with an archimedean absolute value. Then there are an isomorphism of fields $\sigma$ from $K$ onto $\mathbb{R}$ or onto $\mathbb{C}$ and a number $s$ with $0 < s \leq 1$ such that
$$ \lvert x \rvert = \lvert \sigma(x) \rvert_\infty^s \quad \text{for all } x \in K . $$ {#eq:labs-archimedean}
:::

This is **Ostrowski's theorem on complete fields**. The plan has four steps. First we replace the absolute value by a power that is the usual one on $\mathbb{Q}$. Then $K$ contains $\mathbb{R}$, as the closure of $\mathbb{Q}$. In the third step, the heart of the proof, we show that each $\xi \in K$ is the zero of a real polynomial of degree $2$. So $K$ is an algebraic extension of $\mathbb{R}$. In the last step we compare the absolute values.

For the third step we need an idea of how to find the polynomial. In $\mathbb{C}$ the element $\xi$ is a zero of $X^2 - (z + \bar z)X + z\bar z$ exactly for $z = \xi$ and $z = \bar\xi$. We do not know whether $K$ lies in $\mathbb{C}$. But these polynomials are real, so we can put any $\xi \in K$ into all of them. We look for the smallest value (@fig:labs-archimedean).

::: figure fig:labs-archimedean {fig=t5-labs-archimedean width=0.75}
The function $f(z) = \lvert \xi^2 - (z + \bar z)\xi + z\bar z \rvert$ over the plane of $z$, for $K = \mathbb{C}$ and $\xi = 1 + i$. The curves are the levels $f = \frac14, \frac12, 1, 2, 4, 8$. Here $f(z) = \lvert z - \xi \rvert \lvert z - \bar\xi \rvert$, and the two zeros are $1 + i$ and $1 - i$. The proof shows that such zeros exist for every $K$.
:::

::: proof
*Step 1: a good power.* By @prop:labs-characteristic-p, $\mathbb{Q} \subseteq K$, and $\lvert x \rvert = \lvert x \rvert_\infty^s$ on $\mathbb{Q}$ with $0 < s \leq 1$. We claim that $\lvert x \rvert^{1/s}$ is an absolute value on $K$. Let $M = \max(\lvert x \rvert, \lvert y \rvert)$. The binomial coefficients are positive integers of at most $2^n$, so their size is at most $2^{ns}$, and
$$ \lvert x + y \rvert^n \leq \sum_{i = 0}^n \Bigl\lvert \binom ni \Bigr\rvert \lvert x \rvert^i\lvert y \rvert^{n - i} \leq (n + 1)2^{ns}M^n . $$
With the $n$-th root and $n \to \infty$ this gives $\lvert x + y \rvert \leq 2^sM$. So $\lvert x + y \rvert^{1/s} \leq 2M^{1/s}$, and @lem:labs-factor-two proves the claim. The two absolute values have the same Cauchy sequences and the same limits. So we may replace $\lvert x \rvert$ by $\lvert x \rvert^{1/s}$ and assume that $\lvert x \rvert = \lvert x \rvert_\infty$ on $\mathbb{Q}$. We have to find $\sigma$ with $\lvert x \rvert = \lvert \sigma(x) \rvert_\infty$.

*Step 2: the real numbers.* The closure of $\mathbb{Q}$ in $K$ is complete, and $\mathbb{Q}$ is dense in it. So it is a completion of $\mathbb{Q}$ for the usual distance. By the uniqueness of the [[completion]] (N3, @thm:cmpl-completion-exists) there is a bijection from it to $\mathbb{R}$ that respects distances and is the identity on $\mathbb{Q}$. It respects sums and products, because these are continuous. So we may write $\mathbb{R} \subseteq K$, with the usual absolute value on $\mathbb{R}$.

*Step 3: a polynomial for each element.* Let $\xi \in K$. For $z \in \mathbb{C}$ let
$$ f(z) = \lvert \xi^2 - (z + \bar z)\xi + z\bar z \rvert . $$ {#eq:labs-minimum}
The numbers $z + \bar z$ and $z\bar z$ are real, so this is defined in $K$. We show that $f$ has a zero.

The function $f$ is continuous on $\mathbb{C}$, and $f(z) \geq \lvert z \rvert_\infty^2 - 2\lvert z \rvert_\infty\lvert \xi \rvert - \lvert \xi \rvert^2$. The right side goes to infinity with $\lvert z \rvert_\infty$. So $f$ takes a smallest value $m$, and the set $S = \{z \in \mathbb{C} : f(z) = m\}$ is not empty, closed and bounded. We choose $z_0 \in S$ with the largest $\lvert z_0 \rvert_\infty$.

Suppose that $m > 0$. Let $0 < \varepsilon < m$, and let
$$ g(X) = X^2 - (z_0 + \bar z_0)X + z_0\bar z_0 + \varepsilon . $$
For real $X$ this is $\lvert X - z_0 \rvert_\infty^2 + \varepsilon > 0$. So $g$ has no real zero, and its zeros are $z_1$ and $\bar z_1$ with $z_1\bar z_1 = z_0\bar z_0 + \varepsilon$. Hence $\lvert z_1 \rvert_\infty > \lvert z_0 \rvert_\infty$, so $z_1 \notin S$ and $f(z_1) > m$.

For $n \geq 1$ let $G(X) = (g(X) - \varepsilon)^n - (-\varepsilon)^n$. This is a monic real polynomial of degree $2n$, and $G(z_1) = 0$. Let $\alpha_1 = z_1, \alpha_2, \dots, \alpha_{2n}$ be its zeros in $\mathbb{C}$. Since $G$ is real,
$$ G(X)^2 = \prod_{i = 1}^{2n} (X - \alpha_i)(X - \bar\alpha_i) = \prod_{i = 1}^{2n} \bigl(X^2 - (\alpha_i + \bar\alpha_i)X + \alpha_i\bar\alpha_i\bigr) . $$
This is an identity between real polynomials, so we may put $X = \xi$. We get
$$ \lvert G(\xi) \rvert^2 = \prod_{i = 1}^{2n} f(\alpha_i) \geq f(z_1)\,m^{2n - 1} . $$
On the other side $\lvert g(\xi) - \varepsilon \rvert = f(z_0) = m$, so $\lvert G(\xi) \rvert \leq m^n + \varepsilon^n$. Together
$$ \frac{f(z_1)}{m} \leq \Bigl( 1 + \Bigl(\frac{\varepsilon}{m}\Bigr)^n \Bigr)^2 . $$
For $n \to \infty$ the right side converges to $1$. So $f(z_1) \leq m$, a contradiction. Hence $m = 0$.

*Step 4: the end.* By Step 3 every element of $K$ is algebraic over $\mathbb{R}$. By @thm:aclo-uniqueness there is a homomorphism $\sigma \colon K \to \mathbb{C}$ that is the identity on $\mathbb{R}$. Its image is a field between $\mathbb{R}$ and $\mathbb{C}$, so it is $\mathbb{R}$ or $\mathbb{C}$. If it is $\mathbb{R}$, we are done. If it is $\mathbb{C}$, let $i \in K$ be the element with $\sigma(i) = i$, and let $\xi = a + bi$ with $a, b \in \mathbb{R}$. From $i^4 = 1$ we get $\lvert i \rvert = 1$, so
$$ \lvert \xi \rvert \leq \lvert a \rvert_\infty + \lvert b \rvert_\infty \leq 2\lvert \sigma(\xi) \rvert_\infty . $$
We apply this to $\xi^n$, take the $n$-th root and let $n \to \infty$. The result is $\lvert \xi \rvert \leq \lvert \sigma(\xi) \rvert_\infty$. For $\xi \neq 0$ the same holds for $\xi^{-1}$, so we have equality.
:::

So a complete archimedean field cannot be larger than $\mathbb{C}$. For example, $\mathbb{C}(t)$ is not complete for any absolute value that extends the usual one of $\mathbb{C}$.

::: corollary cor:labs-archimedean-embedding (Archimedean places are embeddings)
Let $\lvert x \rvert$ be an archimedean absolute value on a field $K$. Then there are an embedding $\sigma \colon K \to \mathbb{C}$ and $s$ with $0 < s \leq 1$ such that $\lvert x \rvert = \lvert \sigma(x) \rvert_\infty^s$ for all $x \in K$.
:::

::: proof
The completion of $K$ is a complete valued field by @lem:padl-completion, and it is archimedean because it contains $K$. We apply @thm:labs-archimedean to it and restrict $\sigma$ to $K$.
:::

For a number field this gives the archimedean part of @thm:padl-places. For $\mathbb{Q}(t)$ it says that every archimedean place comes from a transcendental complex number, as in @ex:labs-first-list.

The fields $\mathbb{R}$ and $\mathbb{C}$ are called the archimedean local fields. In all other complete valued fields the strong triangle inequality holds, and the next chapters study them.

::: check chk:labs-archimedean
1. For which $s > 0$ is $\lvert z \rvert_\infty^s$ an absolute value on $\mathbb{C}$?
2. Let $K = \mathbb{C}$ and $\xi = 3$. Where does the function $f$ of @eq:labs-minimum have zeros?
3. The field $\mathbb{Q}(i)$ has archimedean absolute values. Why is this no contradiction to @thm:labs-archimedean?
:::
