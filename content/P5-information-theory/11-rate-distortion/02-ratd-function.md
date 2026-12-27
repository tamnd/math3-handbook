---
title: The rate distortion function
---

A letter $x$ comes in, and the answer $\hat x$ comes out. The answer costs us something, and this cost is a number that depends on both letters.

::: definition def:ratd-distortion (Distortion function) {lean="none: not in Mathlib"}
Let $\mathcal{X}$ and $\hat{\mathcal{X}}$ be finite alphabets, the *source letters* and the *answers*. A **distortion function** is a function $d : \mathcal{X} \times \hat{\mathcal{X}} \to [0, \infty)$. For words of length $n$ we take the mean over the places:
$$ d(x^n, \hat x^n) = \frac1n \sum_{i=1}^n d(x_i, \hat x_i) . $$ {#eq:ratd-word-distortion}
:::

The first choice for two equal alphabets is $d(x, \hat x) = 0$ for $\hat x = x$ and $d(x, \hat x) = 1$ otherwise. Then $d(x^n, \hat x^n)$ is the share of the wrong letters. We call it the *share of errors*. For real numbers one often takes the *squared error* $(x - \hat x)^2$. A table with an extra answer "unknown" is also allowed.

Now let the answer be random. A transition matrix $W$ from $\mathcal{X}$ to $\hat{\mathcal{X}}$ gives for each $x$ a law $W(\cdot \mid x)$ on the answers. Together with the law $p$ of the source it has a mean distortion and a mutual information. Two matrices can have the same first number and a different second one.

::: example ex:ratd-two-channels (Two ways to lose a quarter)
Let $X$ be a fair bit, with the share of errors. We allow the mean distortion $\frac14$.

1. *Flip.* The answer is the wrong bit with the chance $\frac14$, whatever $x$ is. By @ex:mutu-noisy-bit, $I(X; \hat X) = 1 - h(\frac14) = 0.189$.
2. *Drop ones.* A zero stays. A one becomes a zero with the chance $\frac12$. The mean distortion is $\frac12 \cdot \frac12 = \frac14$ again. The answer is one with the chance $\frac14$, so $I(X; \hat X) = h(\frac14) - \frac12 \cdot 1 = 0.311$.

The first answer tells less about $X$, and it does the same damage. So it is the better one. We pay for information, and we want as little of it as the distortion allows.
:::

::: definition def:ratd-function (Rate distortion function) {lean="none: a new tie, not in Mathlib"}
Let $p$ be a law on $\mathcal{X}$ and $d$ a distortion function. A transition matrix $W$ from $\mathcal{X}$ to $\hat{\mathcal{X}}$ is called a **test channel**. Its mean distortion is
$$ d(p, W) = \sum_{x, \hat x} p(x) \, W(\hat x \mid x) \, d(x, \hat x) = \mathbb{E} \, d(X, \hat X) , $$ {#eq:ratd-mean-distortion}
where $X$ has the law $p$ and $\hat X$ is the output of $W$. The least possible value is $D_{\min} = \sum_x p(x) \min_{\hat x} d(x, \hat x)$. For $D \ge D_{\min}$ the **rate distortion function** is
$$ R(D) = \min \big\{ I(p, W) : d(p, W) \le D \big\} . $$ {#eq:ratd-function}
For $D < D_{\min}$ there is no such $W$, and $R(D)$ is not defined.
:::

The value $D_{\min}$ belongs to the matrix that gives each $x$ a closest answer. If each letter has an answer without damage, then $D_{\min} = 0$. At the other end stands the best answer that does not look at $x$. Its distortion is
$$ D_{\max} = \min_{\hat x} \sum_x p(x) \, d(x, \hat x) . $$ {#eq:ratd-dmax}
For $D \ge D_{\max}$ this constant answer is allowed. It has no information about $X$, so $R(D) = 0$. For the fair bit $D_{\max} = \frac12$.

The definition says "min". We must show that there is a smallest value, and we collect the shape of $R$ at the same time.

::: theorem thm:ratd-function (Shape of the rate distortion function) {lean="none: not in Mathlib"}
Let $p$ be a law on $\mathcal{X}$ and $d$ a distortion function.

1. For each $D \ge D_{\min}$ the minimum in @eq:ratd-function exists, and $0 \le R(D) \le H(p)$.
2. $R$ is convex on $[D_{\min}, \infty)$ and does not increase.
3. $R$ is continuous on $[D_{\min}, \infty)$, also at the end $D_{\min}$.
:::

::: proof
*Part 1.* The test channels form a subset of $\mathbb{R}^{\mathcal{X} \times \hat{\mathcal{X}}}$. Those with $d(p, W) \le D$ form a set $K_D$. The conditions are equations and weak inequalities between continuous functions of the entries, and each entry lies in $[0, 1]$. So $K_D$ is closed and bounded, hence compact (@thm:cpt-heine-borel). It is not empty for $D \ge D_{\min}$. The function $W \mapsto I(p, W)$ is continuous by @prop:mutu-continuous, so it has a smallest value on $K_D$ (@thm:mcont-extreme-value). A mutual information lies between 0 and $H(p)$.

*Part 2.* If $D$ grows, the set $K_D$ grows, so the minimum does not increase. For the convexity let $W_0$ and $W_1$ be best matrices for $D_0$ and $D_1$, and let $0 \le \lambda \le 1$. The matrix $W = (1 - \lambda) W_0 + \lambda W_1$ has the distortion $(1 - \lambda) d(p, W_0) + \lambda d(p, W_1) \le (1 - \lambda) D_0 + \lambda D_1$. The information is convex in the matrix, by @thm:mutu-concave-convex. So
$$ R\big( (1 - \lambda) D_0 + \lambda D_1 \big) \le I(p, W) \le (1 - \lambda) R(D_0) + \lambda R(D_1) . $$ {#eq:ratd-convex}

*Part 3, from the right.* Let $D \ge D_{\min}$, and let $D_k > D$ fall to $D$. Let $W_k$ be a best matrix for $D_k$. All $W_k$ lie in a compact set, so a subsequence converges to a matrix $W$ (@prop:cpt-rm-sequential). Then $d(p, W) \le \lim D_k = D$, and along the subsequence $I(p, W) = \lim R(D_k)$. So $R(D) \le \lim R(D_k)$. Since $R$ does not increase, $R(D_k) \le R(D)$. So the limit is $R(D)$.

*Part 3, from the left.* Let $D > D_{\min}$ and $D_{\min} \le D' < D$. By @eq:ratd-convex with the points $D_{\min}$ and $D$,
$$ R(D) \le R(D') \le \frac{D - D'}{D - D_{\min}} \, R(D_{\min}) + \frac{D' - D_{\min}}{D - D_{\min}} \, R(D) . $$
For $D' \to D$ the right side goes to $R(D)$.
:::

The convexity has a meaning. Take a code for $D_0$ and a code for $D_1$. Use the first one for one half of the letters and the second one for the other half. The mixture has the mean rate and the mean distortion of the two. So the best rate at the middle is at most the mean of the best rates.

A convex curve that ends at 0 has no flat piece before. Suppose $R(D') = R(D) > 0$ for some $D < D'$. Then the line between the point of the curve at $D$ and a point of the curve beyond $D_{\max}$ lies below $R(D')$ at the place $D'$, against the convexity. So $R$ falls strictly until it reaches 0.

::: remark rem:ratd-duality (Capacity and rate distortion)
In Chapter 7 the matrix $W$ was given by nature, and we chose the law $p$. We looked for the largest $I(p, W)$, and $I$ is concave in $p$. Now nature gives $p$, and we choose $W$. We look for the smallest $I(p, W)$, and $I$ is convex in $W$. Both problems are well behaved, for the two reasons of @thm:mutu-concave-convex.
:::

::: check chk:ratd-function
1. The source has the letters 1, 2, 3 with equal chances. The answers are 1 and 3, and $d(x, \hat x) = (x - \hat x)^2$. Find $D_{\min}$ and $D_{\max}$.
2. Let $d(x, \hat x) = 0$ for all pairs. What is $R$?
3. You replace $d$ by $2d$. How does $R$ change?
4. Show that $R(D_{\min})$ is 0 if some answer is a closest one for each letter $x$ with $p(x) > 0$.
:::
