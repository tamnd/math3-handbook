---
title: Sub-Gaussian variables
---

Each entry of $Gx$ is a sum $\sum_j g_j x_j$ of independent terms. For a sign matrix the sum is not normal, but its tails fall as fast as normal tails. This section defines such variables by the moment generating function (@def:mgf), which the bound of Chernoff (@thm:chernoff-bound) turns into a tail bound.

## The definition

::: definition def:jll-subgaussian (Sub-Gaussian random variable)
Let $\sigma \ge 0$. A random variable $X$ is **sub-Gaussian** with the variance proxy $\sigma^2$ when $\operatorname{E} X = 0$ and
$$ \operatorname{E} e^{tX} \le e^{\sigma^2 t^2 / 2} \quad \text{for every } t \in \mathbb{R} . $$ {#eq:jll-subgaussian}
We write $X \in \operatorname{subG}(\sigma^2)$.
:::

The right side of @eq:jll-subgaussian is the moment generating function of a normal variable with the mean 0 and the variance $\sigma^2$ (@prop:mgf-normal). Three facts follow at once. If $X \in \operatorname{subG}(\sigma^2)$, then $cX \in \operatorname{subG}(c^2 \sigma^2)$ for each real $c$, and $X \in \operatorname{subG}(\tau^2)$ for each $\tau \ge \sigma$. The variance of $X$ is at most $\sigma^2$ (@exr:jll-variance-proxy).

::: proposition prop:jll-gaussian-bounded (Normal and bounded variables)
1. If $X$ is normal with the mean 0 and the variance $\sigma^2$, then $X \in \operatorname{subG}(\sigma^2)$.
2. If $a \le X \le b$ and $\operatorname{E} X = 0$, then $X \in \operatorname{subG}\big((b - a)^2/4\big)$.

In particular, a random sign and a variable uniform on $[-1, 1]$ lie in $\operatorname{subG}(1)$.
:::

::: proof
For part 1, @prop:mgf-normal gives $\operatorname{E} e^{tX} = e^{\sigma^2 t^2/2}$, so @eq:jll-subgaussian holds with equality. For part 2, Hoeffding's lemma (@lem:lln-hoeffding-lemma) gives
$$ \operatorname{E} e^{tX} \le e^{t^2 (b - a)^2 / 8} = e^{\sigma^2 t^2 / 2} \quad \text{with } \sigma^2 = \frac{(b - a)^2}{4} . $$
A random sign and the uniform variable have the mean 0 and lie in $[-1, 1]$, so $\sigma^2 = 2^2/4 = 1$.
:::

The proxy of part 2 is not always the least one. The uniform variable on $[-1, 1]$ has the variance $\frac13$, and it lies in $\operatorname{subG}(\frac13)$ (@exr:jll-uniform-proxy). For a sign the proxy 1 is the variance, so no smaller proxy exists.

## The tail bound

::: proposition prop:jll-subgaussian-tail (Sub-Gaussian tails)
Let $X \in \operatorname{subG}(\sigma^2)$ with $\sigma > 0$. For every $s \ge 0$,
$$ P(X \ge s) \le e^{-s^2/(2\sigma^2)} , \qquad P(\lvert X \rvert \ge s) \le 2 e^{-s^2/(2\sigma^2)} . $$ {#eq:jll-subgaussian-tail}
:::

::: proof
By the bound of Chernoff (@thm:chernoff-bound) and @eq:jll-subgaussian, for each $t \ge 0$,
$$ P(X \ge s) \le e^{-ts} \operatorname{E} e^{tX} \le \exp\Big( -ts + \frac{\sigma^2 t^2}{2} \Big) . $$
The exponent is least at $t = s/\sigma^2$, where it equals $-s^2/(2\sigma^2)$. This is the first bound. The variable $-X$ has the mean 0 and $\operatorname{E} e^{t(-X)} = \operatorname{E} e^{(-t)X} \le e^{\sigma^2 t^2/2}$, so $-X \in \operatorname{subG}(\sigma^2)$ and $P(X \le -s) \le e^{-s^2/(2\sigma^2)}$. The union bound (@thm:union-bound) adds the two tails.
:::

@fig:jll-subgaussian compares the bound with three exact tails.

::: figure fig:jll-subgaussian {fig=c5-jll-subgaussian width=1}
The two-sided tails $P(\lvert X \rvert \ge s)$ of three variables in $\operatorname{subG}(1)$ against $s$, on a logarithmic scale: a standard normal variable, a random sign and a variable uniform on $[-1, 1]$. The dashed curve is the bound $2 e^{-s^2/2}$ of @prop:jll-subgaussian-tail. The sign and the uniform variable have no tail beyond $s = 1$.
:::

For a standard normal variable $Z$, $P(\lvert Z \rvert \ge 2) = 0.0455$ against the bound $2e^{-2} = 0.271$, and $P(\lvert Z \rvert \ge 3) = 0.0027$ against $2 e^{-4.5} = 0.0222$. The bound is too large by a factor that grows slowly with $s$, but it has the right exponent $-s^2/2$. For $s \le 1$ it is larger than 1.

## Sums of independent variables

::: theorem thm:jll-subgaussian-sum (Sums of sub-Gaussian variables)
Let $X_1, \dots, X_n$ be independent random variables with $X_i \in \operatorname{subG}(\sigma_i^2)$, and let $a_1, \dots, a_n$ be real numbers. Then
$$ \sum_{i=1}^n a_i X_i \in \operatorname{subG}\Big( \sum_{i=1}^n a_i^2 \sigma_i^2 \Big) . $$ {#eq:jll-subgaussian-sum}
:::

::: proof
The sum has the mean 0 by the linearity of the expectation (@thm:linearity-expectation). For each $t$ the variables $e^{t a_i X_i}$ are independent, so the expectation of their product is the product of their expectations (@thm:expectation-product-independent). With @eq:jll-subgaussian at the point $t a_i$,
$$ \operatorname{E} \exp\Big( t \sum_{i=1}^n a_i X_i \Big) = \prod_{i=1}^n \operatorname{E} e^{(t a_i) X_i} \le \prod_{i=1}^n e^{\sigma_i^2 a_i^2 t^2 / 2} = \exp\Big( \frac{t^2}{2} \sum_{i=1}^n a_i^2 \sigma_i^2 \Big) . $$
:::

The proof needs the independence. Without it, $X + X = 2X$ is in $\operatorname{subG}(4\sigma^2)$ and not in $\operatorname{subG}(2\sigma^2)$ in general (@exr:jll-independence).

The theorem gives Hoeffding's inequality of P1 (@thm:hoeffding) in two lines. Let $X_1, \dots, X_n$ be independent with $a_i \le X_i \le b_i$, and let $S = \sum_i X_i$. By @prop:jll-gaussian-bounded, $X_i - \operatorname{E} X_i \in \operatorname{subG}((b_i - a_i)^2/4)$. By @thm:jll-subgaussian-sum and @prop:jll-subgaussian-tail,
$$ P(S - \operatorname{E} S \ge s) \le \exp\Big( -\frac{2 s^2}{\sum_i (b_i - a_i)^2} \Big) . $$ {#eq:jll-hoeffding}

For 100 tosses of a fair coin, with $S$ the number of heads, $\sum_i (b_i - a_i)^2 = 100$, and the two tails give
$$ P(\lvert S - 50 \rvert \ge 10) \le 2 e^{-2 \cdot 100/100} = 2 e^{-2} = 0.271 . $$
This is the bound of @fig:jll-subgaussian at $s = 2$, since 10 heads are two standard deviations.

## One row of a projection

Let $g \in \mathbb{R}^d$ have independent entries in $\operatorname{subG}(1)$, normal or signs, and let $x \in \mathbb{R}^d$ be fixed. By @thm:jll-subgaussian-sum, $g^{\mathsf T} x \in \operatorname{subG}(\lVert x \rVert^2)$, and by @prop:jll-subgaussian-tail
$$ P\big( \lvert g^{\mathsf T} x \rvert \ge s \lVert x \rVert \big) \le 2 e^{-s^2/2} . $$
So each entry of $Gx$ has a normal tail on the scale $\lVert x \rVert$. The next section bounds the tail of $\lVert Gx \rVert^2$, a sum of $k$ independent squares of such entries.

::: check chk:jll-subgaussian
1. Let $X$ take the values $1$ and $-1$ with probability $\frac12$ each. Show that $\operatorname{E} e^{tX} = \cosh t$. Which proxy does @prop:jll-gaussian-bounded give, and which proxy does it give for $3X$?
2. Let $X \in \operatorname{subG}(\sigma^2)$. Is $X + X$ in $\operatorname{subG}(2\sigma^2)$? Which hypothesis of @thm:jll-subgaussian-sum fails?
3. For 100 tosses of a fair coin, what does @eq:jll-hoeffding give for $P(\lvert S - 50 \rvert \ge 20)$?
:::
