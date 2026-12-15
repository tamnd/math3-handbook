---
title: Sums of independent variables
---

Roll two dice and add the numbers. The sum is 7 for the six outcomes $(1, 6), (2, 5), \ldots, (6, 1)$, which lie on one diagonal of the $6 \times 6$ table of outcomes. So $\mathbb{P}(S = 7) = \frac{6}{36}$. In general, to get the probability of a sum $s$ we walk along the diagonal $x + y = s$ and add the probabilities of the cells. When the dice are independent, each cell is the product of two probabilities. This operation on two laws, "multiply and add along diagonals", has a name.

## Convolution

::: definition def:jd-convolution (Convolution)
1. Let $p$ and $q$ be functions on the integers $\mathbb{Z}$ with $\sum_j |p(j)| < \infty$ and $\sum_j |q(j)| < \infty$. Their **convolution** is the function
$$ (p * q)(k) = \sum_{j \in \mathbb{Z}} p(j) \, q(k - j) , \qquad k \in \mathbb{Z} . $$
2. Let $f$ and $g$ be piecewise continuous functions on $\mathbb{R}$ with $\int |f| < \infty$ and $\int |g| < \infty$. Their convolution is the function
$$ (f * g)(s) = \int_{-\infty}^{\infty} f(x) \, g(s - x) \, dx , \qquad s \in \mathbb{R} , $$
at each $s$ where the integral converges.
:::

The substitution $j \mapsto k - j$ shows that $p * q = q * p$, and the same holds for densities with $x \mapsto s - x$.

::: proposition prop:jd-convolution-pmf (The pmf of a sum)
Let $X$ and $Y$ be independent random variables with values in $\mathbb{Z}$. Then $X + Y$ has the pmf $p_{X+Y} = p_X * p_Y$:
$$ \mathbb{P}(X + Y = k) = \sum_{j \in \mathbb{Z}} \mathbb{P}(X = j) \, \mathbb{P}(Y = k - j) . $$
:::

::: proof
The event $\{X + Y = k\}$ is the disjoint union of the events $\{X = j, Y = k - j\}$, $j \in \mathbb{Z}$. By countable additivity and independence, $\mathbb{P}(X + Y = k) = \sum_j \mathbb{P}(X = j) \, \mathbb{P}(Y = k - j)$.
:::

For two fair dice, $p * p (k)$ counts the cells on the diagonal $x + y = k$, divided by 36: it is $(k - 1)/36$ for $2 \le k \le 7$ and $(13 - k)/36$ for $7 \le k \le 12$. @fig:jd-convolution-dice shows this triangle.

::: figure fig:jd-convolution-dice {fig=p1-convolution-dice width=1}
The sum of two dice as a convolution. (a) The 36 equally likely outcomes, with the diagonals $x + y = k$; the diagonal of the sum 7 is dark. (b) The pmf of the sum: the bar at $k$ is the number of cells on the diagonal $k$, divided by 36.
:::

## Sums of Poisson variables

Calls arrive at a help desk from two independent sources: on average 2 per minute from the city and 1 per minute from the country, each with a Poisson count. The total count is Poisson with the mean 3. This was an exercise in Chapter 5 (@exr:dl-poisson-sum), and we can now prove it as a convolution.

::: theorem thm:jd-poisson-sum (Sums of independent Poisson variables)
Let $X \sim \operatorname{Poisson}(\lambda)$ and $Y \sim \operatorname{Poisson}(\mu)$ be independent. Then $X + Y \sim \operatorname{Poisson}(\lambda + \mu)$. More generally, if $X_1, \ldots, X_n$ are independent and $X_i \sim \operatorname{Poisson}(\lambda_i)$, then $X_1 + \cdots + X_n \sim \operatorname{Poisson}(\lambda_1 + \cdots + \lambda_n)$.
:::

::: proof
By @prop:jd-convolution-pmf, for $k \ge 0$ only the terms $0 \le j \le k$ contribute, and
$$ \mathbb{P}(X + Y = k) = \sum_{j=0}^{k} e^{-\lambda} \frac{\lambda^j}{j!} \, e^{-\mu} \frac{\mu^{k-j}}{(k - j)!} = \frac{e^{-(\lambda + \mu)}}{k!} \sum_{j=0}^{k} \binom{k}{j} \lambda^j \mu^{k-j} = e^{-(\lambda + \mu)} \frac{(\lambda + \mu)^k}{k!} , $$
by the binomial theorem. For $n$ variables use induction on $n$. The sum $S = X_1 + \cdots + X_{n-1}$ is a function of $(X_1, \ldots, X_{n-1})$, so it is independent of $X_n$ by @prop:jd-functions-independent. By induction $S \sim \operatorname{Poisson}(\lambda_1 + \cdots + \lambda_{n-1})$, and the case of two variables finishes the proof.
:::

The binomial law has the same property for a fixed success probability: if $X \sim \operatorname{Bin}(m, p)$ and $Y \sim \operatorname{Bin}(n, p)$ are independent, then $X + Y \sim \operatorname{Bin}(m + n, p)$. Without any computation, $X$ counts the successes in $m$ trials and $Y$ in $n$ further trials, independent of the first ones. @exr:jd-binomial-sum gets the same result from the convolution. The theorem also fits the law of rare events of Chapter 5: two independent sources of rare events, together, are one source of rare events.

## The density of a sum

For variables with densities, the sum over a diagonal becomes an integral along the line $x + y = s$.

::: theorem thm:convolution-density (Convolution of densities)
Let $X$ and $Y$ be independent, with the densities $f_X$ and $f_Y$. Then $X + Y$ has the density $f_X * f_Y$:
$$ f_{X+Y}(s) = \int_{-\infty}^{\infty} f_X(x) \, f_Y(s - x) \, dx . $$
:::

::: proof
By @thm:independence-product-density, $(X, Y)$ has the joint density $f_X(x) f_Y(y)$. The event $\{X + Y \le t\}$ is the event that $(X, Y)$ is in the half-plane below the line $x + y = t$. Compute its probability as an iterated integral, with the integral in $y$ inside:
$$ \mathbb{P}(X + Y \le t) = \int_{-\infty}^{\infty} f_X(x) \Big( \int_{-\infty}^{t - x} f_Y(y) \, dy \Big) dx = \int_{-\infty}^{\infty} f_X(x) \Big( \int_{-\infty}^{t} f_Y(s - x) \, ds \Big) dx , $$
where we put $y = s - x$ in the inner integral, for fixed $x$. The integrand $f_X(x) f_Y(s - x)$ is at least 0, so we can exchange the order of the two integrals:
$$ \mathbb{P}(X + Y \le t) = \int_{-\infty}^{t} \Big( \int_{-\infty}^{\infty} f_X(x) f_Y(s - x) \, dx \Big) ds = \int_{-\infty}^{t} (f_X * f_Y)(s) \, ds . $$
This holds for each $t$, so $f_X * f_Y$ is a density of $X + Y$ (@def:density).
:::

::: example ex:jd-uniform-sum (A worked example: the sum of two uniform numbers)
Let $U_1$ and $U_2$ be independent and uniform on $[0, 1]$, with the density $f = \mathbf{1}_{[0, 1]}$. The integrand $f(x) f(s - x)$ is 1 when $0 \le x \le 1$ and $0 \le s - x \le 1$, that is, when $x \in [0, 1] \cap [s - 1, s]$, and 0 otherwise. So $(f * f)(s)$ is the length of this interval:
$$ f_{U_1 + U_2}(s) = \begin{cases} s , & 0 \le s \le 1 , \\ 2 - s , & 1 \le s \le 2 , \\ 0 & \text{otherwise.} \end{cases} $$
The density is a triangle with the top at 1, the mean. For three variables, convolve the triangle with $f$ once more: $f_{U_1 + U_2 + U_3}(s) = \int_{s-1}^{s} f_{U_1 + U_2}(x) \, dx$, which gives
$$ f_{U_1 + U_2 + U_3}(s) = \begin{cases} s^2 / 2 , & 0 \le s \le 1 , \\ (-2s^2 + 6s - 3)/2 , & 1 \le s \le 2 , \\ (3 - s)^2 / 2 , & 2 \le s \le 3 . \end{cases} $$
Here we used that $U_1 + U_2$ is independent of $U_3$. The three pieces join without corners, and the graph already looks like a bell, as @fig:jd-convolution-uniforms shows.
:::

::: figure fig:jd-convolution-uniforms {fig=p1-convolution-uniforms width=1}
(a) The convolution $(f * f)(s)$ for the uniform density $f$ on $[0, 1]$ is the length of the overlap of $[0, 1]$ with the shifted interval $[s - 1, s]$, here for $s = 1.4$. (b) The densities of $U_1$, of $U_1 + U_2$ and of $U_1 + U_2 + U_3$: a step, a triangle and three pieces of parabolas.
:::

For exponential waiting times the convolution gives the gamma law of Chapter 6 (@def:gamma-law). If $X$ and $Y$ are independent with the density $\lambda e^{-\lambda t}$ on $t > 0$, then $X + Y$ has the density $\lambda^2 s e^{-\lambda s}$ on $s > 0$ (@exr:jd-exponential-sum). It is the continuous partner of the negative binomial law: the time of the second event, where the negative binomial law counts the trials up to the second success.

::: example ex:jd-normal-sum (Sums of independent normal variables)
Let $X \sim \mathcal{N}(0, \sigma_1^2)$ and $Y \sim \mathcal{N}(0, \sigma_2^2)$ be independent, with the normal densities of @def:normal-law. Put $\sigma^2 = \sigma_1^2 + \sigma_2^2$. The exponent of $f_X(x) f_Y(s - x)$ is $-\frac12 Q$ with
$$ Q = \frac{x^2}{\sigma_1^2} + \frac{(s - x)^2}{\sigma_2^2} = \frac{\sigma^2}{\sigma_1^2 \sigma_2^2} \Big( x - \frac{\sigma_1^2}{\sigma^2} s \Big)^2 + \frac{s^2}{\sigma^2} , $$
as you can check by expanding both sides. The integral over $x$ of $e^{-\frac12 Q}$ is a normal integral, $\sqrt{2\pi} \, \sigma_1 \sigma_2 / \sigma \cdot e^{-s^2 / (2\sigma^2)}$. With the constants $1 / (2\pi \sigma_1 \sigma_2)$ of the two densities,
$$ f_{X+Y}(s) = \frac{1}{\sqrt{2\pi} \, \sigma} e^{-s^2 / (2\sigma^2)} . $$
So $X + Y \sim \mathcal{N}(0, \sigma_1^2 + \sigma_2^2)$. With @thm:normal-affine for the means: a sum of independent normal variables is normal, and its mean and variance are the sums of the means and of the variances.
:::

::: pitfall pit:jd-convolution-needs-independence (The law of a sum needs the joint law)
The convolution gives the law of $X + Y$ only for independent $X$ and $Y$. For $Y = X$ uniform on $[0, 1]$, the sum $2X$ is uniform on $[0, 2]$, not the triangle. For $Y = 1 - X$, the sum is the constant 1. The laws of $X$ and $Y$ are the same in the three cases. Only the joint law decides.
:::

::: check chk:jd-sums
1. Let $X$ and $Y$ be independent, each uniform on $\{0, 1, 2\}$. Find the pmf of $X + Y$.
2. Calls come from three independent Poisson sources with the means 0.5, 1 and 1.5 per minute. Find the probability of no call in a minute.
3. With @thm:convolution-density, find $\mathbb{P}(U_1 + U_2 \le 0.5)$ for two independent uniform numbers. Check it with the area of a triangle.
:::
