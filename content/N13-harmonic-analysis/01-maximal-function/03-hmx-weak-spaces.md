---
title: How large is a function?
---

The weak bound does not speak about an integral of $Mf$. It speaks about the measure of the set where $Mf$ is above a height. We now treat this measure as a function of the height.

::: definition def:hmx-distribution (Distribution function)
Let $\mu$ be a measure on $X$, and let $f$ be a measurable function on $X$ with real, infinite or complex values. The **distribution function of a measurable function** $f$ is
$$ d_f(\alpha) = \mu\{x \in X : |f(x)| > \alpha\} , \qquad \alpha > 0 . $$ {#eq:hmx-distribution}
:::

The function $d_f$ has values in $[0, \infty]$. It decreases, and it is continuous from the right, since the sets $\{|f| > \alpha + \frac1i\}$ grow to $\{|f| > \alpha\}$. It does not see where $f$ is large, but only on how much of the space. In terms of $d_f$, the formula @eq:hmx-layer-cake for a σ-finite measure is
$$ \int |f|^p \, d\mu = p \int_0^\infty \alpha^{p-1} d_f(\alpha) \, d\alpha \qquad (0 < p < \infty) . $$ {#eq:hmx-power}
So $d_f$ determines every norm $\lVert f \rVert_p$. For $p = 1$ it says that the area below the graph of $|f|$ is the area below the graph of $d_f$. @fig:hmx-distribution shows this for a step function. One area is cut into columns, the other into layers.

::: figure fig:hmx-distribution {fig=n13-hmx-distribution width=0.95}
Left: a step function $f$ on the line with the values $1$, $3$, $2$ and the lengths $2$, $1$, $1.5$ of its steps. Right: its distribution function, with the values $4.5$, $2.5$ and $1$. Both shaded areas are $8$. The dark layer has the height from $1$ to $2$ in both pictures, and the area $2.5$.
:::

If $|f| \le |g|$, then $d_f \le d_g$. For sums, $|f + g| > \alpha + \beta$ is possible only where $|f| > \alpha$ or $|g| > \beta$, so
$$ d_{f + g}(\alpha + \beta) \le d_f(\alpha) + d_g(\beta) . $$ {#eq:hmx-distribution-sum}
By [[markov-inequality-measure|Markov's inequality]], $d_f(\alpha) \le \alpha^{-p} \lVert f \rVert_p^p$. The functions that satisfy such an inequality, with any constant on the right, form a space of their own.

::: definition def:hmx-weak-lp (Weak $L^p$)
Let $0 < p < \infty$. The **weak $L^p$ space** $L^{p,\infty}(\mu)$ is the set of the measurable functions $f$, up to equality almost everywhere, with
$$ \lVert f \rVert_{p,\infty} = \sup_{\alpha > 0} \alpha \, d_f(\alpha)^{1/p} < \infty . $$ {#eq:hmx-weak-norm}
We put $L^{\infty,\infty} = L^\infty$.
:::

So $\lVert f \rVert_{p,\infty} \le \lVert f \rVert_p$, and $L^p$ is a subspace of weak $L^p$. The inequality of Hardy and Littlewood says that $\lVert Mf \rVert_{1,\infty} \le 3^n \lVert f \rVert_1$.

Let $f(x) = |x|^{-n}$ on $\mathbb{R}^n$. Then $|f| > \alpha$ exactly on the ball of radius $\alpha^{-1/n}$ without its center, so $d_f(\alpha) = \omega_n / \alpha$ and $\lVert f \rVert_{1,\infty} = \omega_n$. But $f$ is in no $L^p$: the integral of $|x|^{-np}$ is infinite near $0$ for $p \ge 1$ and far from $0$ for $p \le 1$ (@prop:cvar-power-integrable). In the same way $|x|^{-n/p}$ is in weak $L^p$ with $\lVert \, |x|^{-n/p} \rVert_{p,\infty} = \omega_n^{1/p}$, and it is in no $L^q$.

::: pitfall
The number $\lVert f \rVert_{p,\infty}$ is not a norm, although we write it like one. On $(0, 1)$ let $f(x) = \frac1x$ and $g(x) = \frac{1}{1 - x}$. Both have the weak $L^1$ number $1$. But $f + g = \frac{1}{x(1 - x)} \ge 4$ on the whole interval, so $\lVert f + g \rVert_{1,\infty} \ge 4 > 1 + 1$.
:::

There is a triangle inequality with a constant. From @eq:hmx-distribution-sum with $\beta = \alpha$ we get $(2\alpha)^p d_{f+g}(2\alpha) \le 2^p \big( \lVert f \rVert_{p,\infty}^p + \lVert g \rVert_{p,\infty}^p \big)$. For $p \ge 1$ this gives $\lVert f + g \rVert_{p,\infty} \le 2 \big( \lVert f \rVert_{p,\infty} + \lVert g \rVert_{p,\infty} \big)$. For $p > 1$ one can do better, and replace $\lVert \cdot \rVert_{p,\infty}$ by a norm of comparable size. This is @exr:hmx-weak-complete, and its proof rests on the next proposition.

## A weak bound gives strong bounds below

The function $|x|^{-n/p}$ fails to be in $L^p$ near $0$ only by a logarithm. So on a set of finite measure a function of weak $L^p$ is in $L^q$ for each $q < p$. The next inequality says how large its norm is there.

::: proposition prop:hmx-kolmogorov (Kolmogorov's inequality)
Let $0 < q < p < \infty$, let $f \in L^{p,\infty}(\mu)$, and let $E$ be a measurable set with $\mu(E) < \infty$. Then
$$ \int_E |f|^q \, d\mu \le \frac{p}{p - q} \, \mu(E)^{1 - q/p} \, \lVert f \rVert_{p,\infty}^q . $$ {#eq:hmx-kolmogorov}
:::

The proof is @exr:hmx-kolmogorov. In @eq:hmx-power there are two bounds for the measure of $E \cap \{|f| > \alpha\}$, namely $\mu(E)$ and $\lVert f \rVert_{p,\infty}^p \alpha^{-p}$. The first is better for small $\alpha$ and the second for large $\alpha$, and one changes from one to the other where they are equal. The constant is best possible: for $f = |x|^{-n/p}$ and $E = B_1(0)$ both sides are $\frac{p}{p - q} \omega_n$.

For $f \in L^1(\mathbb{R}^n)$ and $0 < q < 1$ it follows that $\int_E (Mf)^q \, dx \le \frac{1}{1 - q} |E|^{1-q} (3^n \lVert f \rVert_1)^q$. So $Mf$ is not integrable in general, but each power $(Mf)^q$ with $q < 1$ is integrable over each bounded set. Chapter 9 makes weights from these powers.

## Operators

Let $T$ be an operator that maps the functions of $L^p(\mu)$ to measurable functions on a measure space with the measure $\nu$. It has **strong type** $(p, q)$ if there is a constant $C$ with
$$ \lVert Tf \rVert_{L^q(\nu)} \le C \lVert f \rVert_{L^p(\mu)} \qquad \text{for all } f \in L^p(\mu) . $$ {#eq:hmx-strong-type}
It has weak type $(p, q)$ if the same holds with $\lVert Tf \rVert_{q,\infty}$ on the left. Strong type $(p, q)$ implies weak type $(p, q)$ with the same constant. In these words, $M$ and each $M_d^\mu$ have strong type $(p, p)$ for $1 < p \le \infty$ and weak type $(1, 1)$, and $M$ does not have strong type $(1, 1)$.

The proof of part 2 of @thm:hmx-dyadic turned a weak bound at $p = 1$ and a trivial bound at $p = \infty$ into strong bounds between them. Chapter 2 does this for any two exponents and for a large class of operators.

::: check chk:hmx-weak-spaces
1. Find $d_f$ for $f(x) = e^{-x}$ on $(0, \infty)$, and check @eq:hmx-power for $p = 1$.
2. Let $f = c \, 1_E$ with $c > 0$ and $0 < \mu(E) < \infty$. Compare $\lVert f \rVert_{p,\infty}$ with $\lVert f \rVert_p$.
3. Is the function $\frac{1}{x \, |\log x|}$ on $(0, \frac12)$ in weak $L^1$? Is it in $L^1$?
:::
