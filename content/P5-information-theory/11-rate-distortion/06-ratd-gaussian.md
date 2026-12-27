---
title: Normal sources
---

A temperature or the pressure of a sound is a real number, and we store it with finitely many bits. So the distortion can never be 0. We measure the squared error and take the simplest model, independent numbers with a normal law.

@fig:ratd-gaussian shows the result of this section. The curve has a short formula: each extra bit for each number divides the squared error by 4.

::: figure fig:ratd-gaussian {fig=p5-ratd-gaussian width=1.0}
The bound $\frac12 \log \frac1D$ in bits for a normal variable with the variance 1. The full points are quantizers with 2, 3, 4 and 8 cells, found with the steps of Lloyd in @sec:ratd-quantizers; all cell numbers have the same fixed length. The hollow points are grids of the widths 2 and 1 with an ideal code for the cell numbers.
:::

The alphabet is now $\mathbb{R}$, so @def:ratd-code needs new words. A *code with $M$ words* has a table $c_1, \ldots, c_M$ of points of $\mathbb{R}^n$ and a map that chooses a row $c(x)$ for each $x \in \mathbb{R}^n$. We suppose that the cells of this map are such that the mean of the squared error exists. The mean distortion is $\frac1n \mathbb{E} \sum_i (X_i - c(X)_i)^2$.

::: theorem thm:ratd-gaussian (Normal source, squared error) {lean="none: not in Mathlib"}
Let $X_1, X_2, \ldots$ be independent with the law $\mathcal{N}(0, \sigma^2)$, $\sigma > 0$, and let $0 < D \le \sigma^2$.

1. For each $n \ge 1$, a code with $M$ words and a mean distortion of at most $D$ has
$$ \frac{\log M}n \ge \frac12 \log \frac{\sigma^2}D . $$ {#eq:ratd-gaussian}
2. For each $R > \frac12 \log \frac{\sigma^2}D$ and all large $n$ there is a code with $M \le 2^{nR}$ words and a mean distortion of at most $D$.
:::

For this source let $R(D)$ be the infimum of the rates of all codes with a mean distortion of at most $D$. The theorem says that $R(D) = \frac12 \log \frac{\sigma^2}D$ for $0 < D \le \sigma^2$. For $D \ge \sigma^2$ one word is enough, the word of zeros.

The plan has four steps.

1. For the converse we compare the source density with $M$ normal densities, one around each word. All have the integral 1.
2. For the codes we build the backward channel $V = aX + Z$ with normal noise.
3. We round $X$ and $V$ to finitely many values, so that @thm:ratd-coding applies.
4. Rounding does not raise the information, and it changes the distortion as little as we like.

## The converse

::: proof
*Part 1.* Let $f$ be the density of $\mathcal{N}(0, \sigma^2)$, and for a number $c$ let $f_c$ be the density of $\mathcal{N}(c, D)$. For real $x$ and $c$ put
$$ s(x, c) = \log \frac{f_c(x)}{f(x)} = \frac12 \log \frac{\sigma^2}D + \frac{\log e}2 \Big( \frac{x^2}{\sigma^2} - \frac{(x - c)^2}D \Big) . $$ {#eq:ratd-gaussian-score}
If $X$ has the law $\mathcal{N}(0, \sigma^2)$, then for each $c$
$$ \mathbb{E} \, 2^{s(X, c)} = \int f(x) \frac{f_c(x)}{f(x)} \, dx = \int f_c(x) \, dx = 1 . $$ {#eq:ratd-gaussian-one}

For a word $c = (c_1, \ldots, c_n)$ of the table let $S(x, c) = \sum_i s(x_i, c_i)$. The $X_i$ are independent, so the mean of the product $2^{S(X, c)}$ is a product of $n$ means of the form @eq:ratd-gaussian-one, and it is 1. Hence the finite sum $Y = \sum_c 2^{S(X, c)}$ over the $M$ words has the mean $M$.

The sum $Y$ is at least the term of the chosen word. The logarithm lies below its tangent at the point $M$. Together
$$ S(X, c(X)) \le \log Y \le \log M + \Big( \frac YM - 1 \Big) \log e . $$
Take the mean. The right side becomes $\log M$. Let $D'$ be the mean distortion of the code. By @eq:ratd-gaussian-score and $\mathbb{E} X_i^2 = \sigma^2$ the left side is
$$ \frac n2 \log \frac{\sigma^2}D + \frac{n \log e}2 \Big( 1 - \frac{D'}D \Big) , $$
and $D' \le D$ makes the last term nonnegative. This proves part 1.

*Part 2.* First let $D < \sigma^2$. We prove that for each $\delta > 0$ and each $R > R_0 = \frac12 \log \frac{\sigma^2}D$ codes with $M \le 2^{nR}$ words and a mean distortion of at most $D + \delta$ exist for all large $n$. Then we use this for a slightly smaller $D$, as in @cor:ratd-achievable, and $\delta$ disappears. For $D = \sigma^2$ the word of zeros works.

*The backward channel.* Let $a = 1 - \frac D{\sigma^2}$, so $0 < a < 1$. Let $Z$ have the law $\mathcal{N}(0, aD)$, independent of $X$, and let $V = aX + Z$. By @ex:jd-normal-sum, $V$ is normal with the variance $a^2 \sigma^2 + aD = a(\sigma^2 - D) + aD = a \sigma^2$. And
$$ \mathbb{E} (X - V)^2 = (1 - a)^2 \sigma^2 + aD = \frac{D}{\sigma^2} D + aD = D . $$

*Rounding.* Let $k \ge 1$ be a whole number and $\Delta = \frac1k$. Cut $[-k, k)$ into cells of the width $\Delta$, and add the two tails $(-\infty, -k)$ and $[k, \infty)$. The map $\rho$ sends a cell to its midpoint and the tails to $-k$ and $k$. Let $X' = \rho(X)$ and $\hat X = \rho(V)$. Both have finitely many values, and each value $x'$ has a positive probability.

*The information.* For a value $x'$ let $g_{x'}$ be the density of $V$ given $X' = x'$, and let $g$ be the density of $V$. So $g = \sum_{x'} \mathbb{P}(X' = x') \, g_{x'}$. Given $X' = x'$, the variable $V$ is $Z$ plus an independent variable, and this variable has a tame density on an interval. By @prop:gchn-sum, $g_{x'}$ is tame and
$$ h(V \mid X' = x') := - \int g_{x'} \log g_{x'} \ge h(Z) . $$ {#eq:ratd-gaussian-entropy}
Let $B$ be a cell, $t_0 = \frac{\mathbb{P}(V \in B \mid X' = x')}{\mathbb{P}(V \in B)}$ and $\phi(t) = t \log t$. The number $t_0$ is positive, because the density $g_{x'}$ is positive. The convex function $\phi$ lies above its tangent at $t_0$. Put $t = \frac{g_{x'}(v)}{g(v)}$, multiply by $g(v)$ and integrate over $B$. The linear term of the tangent has the integral 0, so
$$ \int_B g_{x'} \log \frac{g_{x'}}g \, dv \ge \mathbb{P}(V \in B) \, \phi(t_0) = \mathbb{P}(V \in B \mid X' = x') \log \frac{\mathbb{P}(V \in B \mid X' = x')}{\mathbb{P}(V \in B)} . $$ {#eq:ratd-gaussian-cells}
This is the log sum inequality for one cell. Add over the cells, multiply by $\mathbb{P}(X' = x')$ and add over $x'$. The right sides give $I(X'; \hat X)$. The integrals of $g_{x'} |\log g|$ converge by @lem:gchn-tame, so the left sides give $h(V) - \sum_{x'} \mathbb{P}(X' = x') \, h(V \mid X' = x')$. By @eq:ratd-gaussian-entropy
$$ I(X'; \hat X) \le h(V) - h(Z) = \frac12 \log \frac{2 \pi e \, a \sigma^2}{2 \pi e \, a D} = R_0 . $$ {#eq:ratd-gaussian-information}

*The distortion.* The finite source $X'$ gets the distortion function $d(x', \hat x) = \mathbb{E} \big( (X - \hat x)^2 \mid X' = x' \big)$. It is a finite table of finite numbers, because $X$ has a second moment. Let $X^\circ$ be a second draw of $X$ from the same cell: given $X'$, it is independent of $X$ and $V$ and has the law of $X$ given $X'$. By @thm:tower-rule, $\mathbb{E} \, d(X', \hat X) = \mathbb{E} (X^\circ - \hat X)^2$. Write
$$ X^\circ - \hat X = (X - V) + w \qquad \text{with } w = (X^\circ - X) + (V - \hat X) . $$
For each $\theta > 0$ we have $(u + w)^2 \le (1 + \theta) u^2 + (1 + \frac1\theta) w^2$, so
$$ \mathbb{E} \, d(X', \hat X) \le (1 + \theta) D + \Big( 1 + \frac1\theta \Big) \mathbb{E} \, w^2 . $$ {#eq:ratd-gaussian-distortion}
On the bounded cells $|X^\circ - X|$ and $|V - \hat X|$ are at most $\Delta$. In a tail, $(X^\circ - X)^2 \le X^2 + (X^\circ)^2$ and $(V - \hat X)^2 \le V^2$. On the event $|X| \ge k$ we have $X^2 \le \frac{X^4}{k^2}$, and $V$ is treated in the same way. So
$$ \mathbb{E} \, w^2 \le 2 \, \mathbb{E} (X^\circ - X)^2 + 2 \, \mathbb{E} (V - \hat X)^2 \le 4 \Delta^2 + \frac{4 \, \mathbb{E} X^4 + 2 \, \mathbb{E} V^4}{k^2} . $$
The fourth moments are finite, so $\mathbb{E} \, w^2 \to 0$ for $k \to \infty$. We choose first $\theta$ and then $k$ such that @eq:ratd-gaussian-distortion is at most $D + \frac\delta2$.

*The code.* For the finite source $X'$ and the table $d$, @eq:ratd-gaussian-information says that $R(D + \frac\delta2) \le R_0 < R$. By @thm:ratd-coding, for all large $n$ some code with $M \le 2^{nR}$ has $\mathbb{E} \, d(X'^n, \hat X^n) \le D + \delta$. We use it for the real source: round each $X_i$ to $X'_i$, and then apply the code. The answer depends on $X'^n$ only. Given $X'^n$, the number $X_i$ has the law of $X$ in the cell $X'_i$. So $\mathbb{E}(X_i - \hat X_i)^2 = \mathbb{E} \, d(X'_i, \hat X_i)$, and the mean distortion is at most $D + \delta$.
:::

The numbers $a$ and $V$ have a meaning. The best answers are not normal numbers with the variance $\sigma^2$. They have the smaller variance $\sigma^2 - D$, in the same way as the best answers for the coin of @ex:ratd-coin have fewer ones.

::: example ex:ratd-one-bit (One bit for each number)
Let $\sigma = 1$. With one bit for each number the bound is $D = \frac14$. The simple way stores the sign and answers $\pm \sqrt{2/\pi} = \pm 0.798$. Its squared error is $1 - \frac2\pi = 0.363$, as @sec:ratd-quantizers shows. For this error the bound asks for only $\frac12 \log \frac1{0.363} = 0.730$ bits. So a code for long words can save more than a quarter of the bits.
:::

The proof of the converse gives more than we used. For *every* code, with any mean distortion $D'$, it says that $\frac{\log M}n \ge \frac12 \log \frac{\sigma^2}D + \frac{\log e}2 (1 - \frac{D'}D)$. As a function of $D'$ the right side is the tangent of the curve at the point $D$. The next section uses such lines for any source.

::: check chk:ratd-gaussian
1. A normal variable has the standard deviation 8. How many bits for each number does the squared error 1 need?
2. You add one bit for each number. What happens to the typical size of the error, the root of $D$?
3. In part 2 of the proof, what are $a$ and the law of $V$ for $\sigma = 1$ and $D = \frac14$?
4. Why does the proof round $X$? Why can we not apply @thm:ratd-coding to $X$ itself?
:::
