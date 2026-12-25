---
title: An exact law
---

For a block $E$ of length $1$ we can solve $|H 1_E(x)| > \alpha$ exactly. With $k = e^{\pi \alpha}$ the condition is $|x| > k |x - 1|$ or $|x| < \frac1k |x - 1|$. The first set is the interval from $\frac{k}{k + 1}$ to $\frac{k}{k - 1}$, of length $\frac{2k}{k^2 - 1} = \frac{1}{\sinh \pi \alpha}$. The second is its mirror image about $\frac12$. So the measure is $\frac{2}{\sinh \pi \alpha}$. Stein and Weiss found that every set of measure $1$ gives the same number.

::: theorem thm:hht-stein-weiss (Stein-Weiss) {lean="none: Mathlib has no Hilbert transform"}
Let $E \subseteq \mathbb{R}$ be a measurable set of finite measure, and let $\alpha > 0$. Then
$$ |\{ x : |H 1_E(x)| > \alpha \}| = \frac{2 |E|}{\sinh \pi \alpha} . $$ {#eq:hht-stein-weiss}
:::

@fig:hht-stein-weiss compares three sets. For a finite union of intervals the set is given by the roots of two polynomials. Only the sum of the roots matters, and we read it from the coefficients.

::: proof
*Step 1: finite unions.* Let $E$ be the union of $(a_i, b_i)$, $1 \le i \le n$, with $a_1 < b_1 < a_2 < \dots < b_n$. Then $H 1_E = \frac1\pi \log |R|$ with
$$ R(x) = \prod_{i=1}^n \frac{x - a_i}{x - b_i} = 1 + \sum_{i=1}^n \frac{c_i}{x - b_i} , \qquad c_i = (b_i - a_i) \prod_{j \ne i} \frac{b_i - a_j}{b_i - b_j} . $$ {#eq:hht-rational}
In each factor with $j \ne i$ both differences have the same sign, so $c_i > 0$. Hence $R$ decreases on each interval between poles, and $R \to 1$ for $x \to \pm \infty$. Let $k = e^{\pi \alpha} > 1$.

*The set $R > k$.* Let $b_{n+1} = \infty$. On $(b_i, b_{i+1})$ the function $R$ decreases from $\infty$ to $-\infty$, or to $1$ for $i = n$. On $(-\infty, b_1)$ it is less than $1$. So $\{R > k\}$ is the union of the intervals $(b_i, r_i)$, where $r_i$ is the only root of $R = k$ in $(b_i, b_{i+1})$. The $n$ numbers $r_i$ are all the roots of the polynomial
$$ k \prod_i (x - b_i) - \prod_i (x - a_i) = (k - 1) x^n - \Big( k \sum_i b_i - \sum_i a_i \Big) x^{n-1} + \cdots . $$
So $\sum r_i = \frac{1}{k-1} \big( k \sum b_i - \sum a_i \big)$, and
$$ |\{ R > k \}| = \sum_i (r_i - b_i) = \frac{1}{k - 1} \sum_i (b_i - a_i) = \frac{|E|}{k - 1} . $$ {#eq:hht-outside}

*The set $R < -k$.* Let $b_0 = -\infty$. In the same way it is the union of the intervals $(s_i, b_i)$, where $s_i$ is the only root of $R = -k$ in $(b_{i-1}, b_i)$. The $s_i$ are the roots of $k \prod (x - b_i) + \prod (x - a_i)$. So $\sum s_i = \frac{1}{k + 1} \big( k \sum b_i + \sum a_i \big)$, and $|\{ R < -k \}| = \frac{|E|}{k + 1}$.

Together $|\{ H 1_E > \alpha \}| = |E| \big( \frac{1}{k-1} + \frac{1}{k+1} \big) = \frac{|E|}{\sinh \pi \alpha}$. By @eq:hht-symmetry the set $\{ H 1_E < -\alpha \}$ is the mirror image of $\{ H 1_{-E} > \alpha \}$, and $|-E| = |E|$. So it has the same measure.

*Step 2: all sets.* Let $|E| < \infty$ and $n \ge 1$. By @exr:omeas-finite-union there is a finite union $E_n$ of intervals with $|E \mathbin{\triangle} E_n| \le \frac1n$. We may change finitely many points, so that $E_n$ has the form of Step 1. The function $u_n = 1_E - 1_{E_n}$ satisfies $\lVert H u_n \rVert_2^2 = \lVert u_n \rVert_2^2 \le \frac1n$. For $0 < \delta < \alpha$ the triangle inequality gives
$$ |\{ |H 1_{E_n}| > \alpha + \delta \}| - \frac{1}{n \delta^2} \le |\{ |H 1_E| > \alpha \}| \le |\{ |H 1_{E_n}| > \alpha - \delta \}| + \frac{1}{n \delta^2} , $$
because $|\{ |H u_n| > \delta \}| \le \frac{1}{n \delta^2}$. We insert the law for $E_n$ and let $n \to \infty$, with $|E_n| \to |E|$. So the measure is between $\frac{2 |E|}{\sinh \pi (\alpha + \delta)}$ and $\frac{2 |E|}{\sinh \pi (\alpha - \delta)}$. Now $\delta \to 0$.
:::

::: example ex:hht-law (One interval of length 1)
The measure is $\frac{2}{\sinh (\pi / 2)} = 0.86907$ for $\alpha = \frac12$ and $\frac{2}{\sinh \pi} = 0.17318$ for $\alpha = 1$. For $E = [0, 1] \cup [2, 3]$ and $\alpha = \frac12$ it is $2 \cdot 0.86907 = 1.73815$, as for one interval of length $2$. By the proof, and since $R$ is negative inside $E$ and positive outside, the part inside $E$ has the measure $\frac{2|E|}{e^{\pi \alpha} + 1}$, and the part outside has $\frac{2|E|}{e^{\pi \alpha} - 1}$. The mirror image gives the same split for $H 1_E < -\alpha$.
:::

::: figure fig:hht-stein-weiss {fig=n13-hht-stein-weiss width=0.95}
Three sets $E$ of measure $1$ (thin bars) with one, three and eight intervals, and below each the set where $|H 1_E| > \frac12$ (thick bars). There is one thick bar around each end point of $E$. The total length of the thick bars is $0.86907$ in each row.
:::

## Consequences

By @eq:hmx-power, the law gives every norm of $H 1_E$ (@exr:hht-growth). It is also a bound of restricted weak type $(q, q)$ for each $q \ge 1$, because $\alpha^q / \sinh \pi \alpha$ is bounded for $\alpha > 0$:
$$ \lVert H 1_E \rVert_{q, \infty} \le C_q |E|^{1/q} , \qquad C_q = \sup_{\alpha > 0} \alpha \Big( \frac{2}{\sinh \pi \alpha} \Big)^{1/q} . $$ {#eq:hht-restricted}
Let $1 < p < \infty$, and choose $q_0$ and $q_1$ with $1 < q_0 < p < q_1 < \infty$. Then @thm:hip-restricted gives $\lVert Hf \rVert_p \le C \lVert f \rVert_p$ for $f \in S(\mathbb{R})$. This is a third proof of @thm:hht-riesz. It uses indicator functions only.

The law decides the question about exponentials for indicator functions. Let $0 < |E| < \infty$, $c > 0$ and let $B$ be a bounded set. As in @eq:hmx-power,
$$ \int_B e^{c |H 1_E|} \, dx = |B| + c \int_0^\infty e^{c \alpha} \, |\{ x \in B : |H 1_E(x)| > \alpha \}| \, d\alpha \le |B| + c \int_0^\infty e^{c \alpha} \min \Big( |B| , \frac{2 |E|}{\sinh \pi \alpha} \Big) \, d\alpha . $$
The last integral is finite for $c < \pi$. For a block and $c = \pi$ the left side is infinite if $B$ contains an end point of the block in its interior.

::: check chk:hht-stein-weiss
1. For which $\alpha$ is the measure in @eq:hht-stein-weiss equal to $|E|$?
2. Let $E$ and $F$ be disjoint sets of measure $1$. What is the measure of $\{ |H 1_E + H 1_F| > \alpha \}$?
3. Why does the law not hold for $|H(2 \cdot 1_E)|$ in the same form? What is the law then?
:::
