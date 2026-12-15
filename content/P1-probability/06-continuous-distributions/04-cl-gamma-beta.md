---
title: The gamma and beta laws
---

At the help desk, calls come at the rate of 3 per minute. The wait for the first call is $\operatorname{Exp}(3)$. How long is the wait for the third call? In Chapter 5 the wait for the $r$-th success had the negative binomial law. Its limit in the slot model is the gamma law. The beta law describes a different type of result, a proportion between 0 and 1. The two laws are related through the gamma function and the beta function.

## The wait for the r-th event

Take the slot model of @sec:dl-rare-events with the rate $\lambda$, and let $T_r^{(n)}$ be the time of the $r$-th event. The $r$-th event comes after the time $t$ exactly when at most $r - 1$ events come up to $t$. So, with the count $N_n(t)$ of @prop:dl-slots-limit,
$$ \mathbb{P}\big( T_r^{(n)} > t \big) = \mathbb{P}\big( N_n(t) \le r - 1 \big) \to \sum_{k=0}^{r-1} e^{-\lambda t} \frac{(\lambda t)^k}{k!} \qquad (n \to \infty) , $$
since each of the $r$ probabilities $\mathbb{P}(N_n(t) = k)$ tends to the Poisson probability. Call the limit $Q(t)$, for $t \ge 0$. Its derivative is a telescoping sum:
$$ Q'(t) = \sum_{k=0}^{r-1} \Big( -\lambda e^{-\lambda t} \frac{(\lambda t)^k}{k!} + \lambda e^{-\lambda t} \frac{(\lambda t)^{k-1}}{(k-1)!} \Big) = -\lambda e^{-\lambda t} \frac{(\lambda t)^{r-1}}{(r-1)!} , $$
where the second term is absent for $k = 0$. So $1 - Q$ is a distribution function with the density $\lambda^r t^{r-1} e^{-\lambda t} / (r - 1)!$ on $(0, \infty)$. For $r = 1$ this is the exponential density. The factorial $(r - 1)! = \Gamma(r)$ invites a real exponent in place of $r$.

## The gamma law

::: definition def:gamma-law (Gamma distribution)
Let $\alpha > 0$ and $\lambda > 0$. A random variable $X$ has the **gamma distribution** with the shape $\alpha$ and the rate $\lambda$ if it has the density
$$ f(x) = \begin{cases} \dfrac{\lambda^\alpha}{\Gamma(\alpha)} \, x^{\alpha - 1} e^{-\lambda x} , & x > 0 , \\[1ex] 0 , & x \le 0 . \end{cases} $$
We write $X \sim \operatorname{Gamma}(\alpha, \lambda)$.
:::

The substitution $t = \lambda x$ turns $\int_0^\infty \lambda^\alpha x^{\alpha - 1} e^{-\lambda x} \, dx$ into $\int_0^\infty t^{\alpha - 1} e^{-t} \, dt = \Gamma(\alpha)$, so $f$ is a density. The law $\operatorname{Gamma}(1, \lambda)$ is $\operatorname{Exp}(\lambda)$. For an integer $\alpha = r$, the law is the limit law of the wait for the $r$-th event, which we found above. It is also called the Erlang law. Chapter 7 proves that a sum of $r$ independent $\operatorname{Exp}(\lambda)$ variables has the law $\operatorname{Gamma}(r, \lambda)$, the continuous partner of @prop:dl-negative-binomial-sum.

The shape parameter controls the form of the density (@fig:cl-gamma). For $\alpha < 1$ the density is unbounded near 0. For $\alpha = 1$ it falls from the value $\lambda$ at 0. For $\alpha > 1$ it starts at 0, rises to its largest value at $(\alpha - 1)/\lambda$, and falls again. The rate only changes the scale: if $X \sim \operatorname{Gamma}(\alpha, \lambda)$ and $c > 0$, then $cX \sim \operatorname{Gamma}(\alpha, \lambda / c)$, by @thm:density-transform with $g(x) = cx$ on $(0, \infty)$.

::: figure fig:cl-gamma {fig=p1-gamma-family width=1}
Gamma densities. (a) $\operatorname{Gamma}(\alpha, 1)$ for $\alpha = \frac12$, 1, 2 and 5. For $\alpha = \frac12$ the density is unbounded at 0, for $\alpha = 1$ it is the exponential density, and for $\alpha > 1$ it has its peak at $\alpha - 1$. (b) $\operatorname{Gamma}(\alpha, \alpha)$ for $\alpha = 1$, 4 and 16. All three have the mean 1, and the variance $1/\alpha$ makes the bell narrower as $\alpha$ grows.
:::

::: theorem thm:gamma-mean-variance (Moments of the gamma law)
Let $X \sim \operatorname{Gamma}(\alpha, \lambda)$ and let $s > -\alpha$ be real. Then
$$ \mathbb{E}[X^s] = \frac{\Gamma(\alpha + s)}{\Gamma(\alpha) \, \lambda^s} . $$
In particular $\mathbb{E}[X] = \dfrac{\alpha}{\lambda}$ and $\operatorname{Var}(X) = \dfrac{\alpha}{\lambda^2}$.
:::

::: proof
By @thm:lotus and the substitution $t = \lambda x$,
$$ \mathbb{E}[X^s] = \frac{\lambda^\alpha}{\Gamma(\alpha)} \int_0^\infty x^{\alpha + s - 1} e^{-\lambda x} \, dx = \frac{\lambda^\alpha}{\Gamma(\alpha)} \cdot \frac{1}{\lambda^{\alpha + s}} \int_0^\infty t^{\alpha + s - 1} e^{-t} \, dt = \frac{\Gamma(\alpha + s)}{\Gamma(\alpha) \, \lambda^s} , $$
where the integral converges because $\alpha + s > 0$. For the mean and the variance we need $\Gamma(x + 1) = x \Gamma(x)$ for real $x > 0$. Integrate $t^x e^{-t}$ by parts on $[c, b]$ with $0 < c < b$, as in the proof of @prop:gamma-factorial: the boundary terms $c^x e^{-c}$ and $b^x e^{-b}$ tend to 0, and $x \int_c^b t^{x-1} e^{-t} \, dt$ tends to $x \Gamma(x)$ (@exr:tech-gamma-recursion). So $\mathbb{E}[X] = \Gamma(\alpha + 1) / (\Gamma(\alpha) \lambda) = \alpha / \lambda$ and $\mathbb{E}[X^2] = (\alpha + 1) \alpha / \lambda^2$. By @prop:variance-formula, $\operatorname{Var}(X) = (\alpha^2 + \alpha - \alpha^2) / \lambda^2 = \alpha / \lambda^2$.
:::

For the wait for the $r$-th call the mean is $r / \lambda$, which is $r$ times the mean of one wait, and the variance is $r / \lambda^2$, which is $r$ times the variance of one wait. Chapter 7 explains this: the wait is a sum of $r$ independent exponential waits, and their variances add.

::: example ex:cl-third-call (A worked example: the third call)
Calls come at the rate of $\lambda = 3$ per minute. Find the probability that the third call comes after more than one minute, and the mean and the standard deviation of its time.

The time is $T_3 \sim \operatorname{Gamma}(3, 3)$. From the tail $Q$ above, with $\lambda t = 3$,
$$ \mathbb{P}(T_3 > 1) = e^{-3} \Big( 1 + 3 + \frac{9}{2} \Big) = 8.5 \, e^{-3} \approx 0.423 . $$
So in 42% of the minutes the desk gets at most two calls. By @thm:gamma-mean-variance the mean is $\frac33 = 1$ minute, and the standard deviation is $\sqrt 3 / 3 \approx 0.58$ minutes.
:::

A non-example: an office gets e-mails at the rate of 3 per minute, but they come in bursts, because one message often triggers several answers. The counts in disjoint intervals are then not independent, the slot model fails, and the wait for the third e-mail is not gamma. It is often much shorter than the gamma law predicts.

## The beta function and the beta law

A machine fills bottles, and some fraction of the bottles is underfilled. The fraction is a number in $[0, 1]$ that changes from day to day. The beta laws are flexible models for such proportions. They also arise from uniform numbers. If $U_1, \ldots, U_n$ are independent and uniform on $[0, 1]$, their maximum $M$ has the distribution function $x^n$ on $[0, 1]$, and the density $n x^{n-1}$ (@exr:rv-max-uniforms). This density has the form $x^{\alpha - 1} (1 - x)^{\beta - 1}$ up to a constant, with $\alpha = n$ and $\beta = 1$.

For $\alpha > 0$ and $\beta > 0$ the beta function is
$$ \mathrm{B}(\alpha, \beta) = \int_0^1 x^{\alpha - 1} (1 - x)^{\beta - 1} \, dx . $$ {#eq:cl-beta-function}
The integral is improper at 0 when $\alpha < 1$ and at 1 when $\beta < 1$. It converges, by comparison (@prop:improper-comparison): on $(0, \frac12]$ the integrand is at most $2^{\lvert \beta - 1 \rvert} x^{\alpha - 1}$, and on $[\frac12, 1)$ it is at most $2^{\lvert \alpha - 1 \rvert} (1 - x)^{\beta - 1}$. The calculus course studied the integrals $\int_0^1 x^m (1 - x)^n \, dx$ for integers $m, n \ge 0$, which are $\mathrm{B}(m + 1, n + 1)$ (@exr:ftc-beta).

::: proposition prop:cl-beta-function (The beta function)
Let $\alpha, \beta > 0$. Then:

1. $\mathrm{B}(\alpha, \beta) = \mathrm{B}(\beta, \alpha)$;
2. $\mathrm{B}(\alpha + 1, \beta) = \dfrac{\alpha}{\alpha + \beta} \, \mathrm{B}(\alpha, \beta)$;
3. for integers $m, n \ge 1$, $\mathrm{B}(m, n) = \dfrac{(m - 1)! \, (n - 1)!}{(m + n - 1)!}$.
:::

::: proof
1. Substitute $x = 1 - u$ in @eq:cl-beta-function, on $[c, d]$ with $0 < c < d < 1$, and let $c \to 0$ and $d \to 1$.
2. Since $x^{\alpha} = x^{\alpha - 1} - x^{\alpha - 1}(1 - x)$, we have $\mathrm{B}(\alpha + 1, \beta) = \mathrm{B}(\alpha, \beta) - \mathrm{B}(\alpha, \beta + 1)$. Now integrate $\mathrm{B}(\alpha + 1, \beta)$ by parts on $[c, d]$, with the factors $x^\alpha$ and $(1 - x)^{\beta - 1} = \big( -(1 - x)^\beta / \beta \big)'$:
$$ \int_c^d x^\alpha (1 - x)^{\beta - 1} \, dx = \Big[ -\frac{x^\alpha (1 - x)^\beta}{\beta} \Big]_c^d + \frac{\alpha}{\beta} \int_c^d x^{\alpha - 1} (1 - x)^\beta \, dx . $$
As $c \to 0$ and $d \to 1$ the bracket tends to 0, since $\alpha, \beta > 0$. So $\mathrm{B}(\alpha + 1, \beta) = \frac\alpha\beta \mathrm{B}(\alpha, \beta + 1) = \frac\alpha\beta \big( \mathrm{B}(\alpha, \beta) - \mathrm{B}(\alpha + 1, \beta) \big)$. Solve for $\mathrm{B}(\alpha + 1, \beta)$: it equals $\frac{\alpha}{\alpha + \beta} \mathrm{B}(\alpha, \beta)$.
3. For $m = 1$, $\mathrm{B}(1, n) = \int_0^1 (1 - x)^{n - 1} \, dx = \frac1n = \frac{(n - 1)!}{n!}$. If the formula holds for $m$, then part 2 gives $\mathrm{B}(m + 1, n) = \frac{m}{m + n} \cdot \frac{(m - 1)! (n - 1)!}{(m + n - 1)!} = \frac{m! \, (n - 1)!}{(m + n)!}$, which is the formula for $m + 1$.
:::

Part 3 suggests the general identity
$$ \mathrm{B}(\alpha, \beta) = \frac{\Gamma(\alpha) \, \Gamma(\beta)}{\Gamma(\alpha + \beta)} , $$ {#eq:cl-beta-gamma}
which holds for all $\alpha, \beta > 0$. Its proof writes $\Gamma(\alpha)\Gamma(\beta)$ as an integral over a quarter plane and changes the variables. Chapter 7 gives it, with the joint densities that it needs. In this chapter we use @eq:cl-beta-gamma only in remarks and exercises.

::: definition def:beta-law (Beta distribution)
Let $\alpha > 0$ and $\beta > 0$. A random variable $X$ has the **beta distribution** with the parameters $\alpha$ and $\beta$ if it has the density
$$ f(x) = \begin{cases} \dfrac{x^{\alpha - 1} (1 - x)^{\beta - 1}}{\mathrm{B}(\alpha, \beta)} , & 0 < x < 1 , \\[1ex] 0 , & \text{otherwise.} \end{cases} $$
We write $X \sim \operatorname{Beta}(\alpha, \beta)$.
:::

The law $\operatorname{Beta}(1, 1)$ is $\operatorname{Unif}(0, 1)$. The maximum of $n$ independent uniform numbers is $\operatorname{Beta}(n, 1)$, since $\mathrm{B}(n, 1) = \frac1n$. If $X \sim \operatorname{Beta}(\alpha, \beta)$, then $1 - X \sim \operatorname{Beta}(\beta, \alpha)$, by @thm:density-transform and part 1 of @prop:cl-beta-function. @fig:cl-beta shows the shapes. For $\alpha = \beta$ the density is symmetric about $\frac12$. It is U-shaped when both parameters are below 1, and it has one hump when both are above 1.

::: figure fig:cl-beta {fig=p1-beta-family width=1}
Beta densities. (a) The symmetric laws $\operatorname{Beta}(a, a)$ for $a = \frac12$, 1, 2 and 8: a U shape, the flat uniform density, a hump and a narrow hump around $\frac12$. (b) $\operatorname{Beta}(2, 5)$ and its mirror image $\operatorname{Beta}(5, 2)$, with their means $\frac27$ and $\frac57$ marked.
:::

::: proposition prop:cl-beta-moments (Mean and variance of the beta law)
If $X \sim \operatorname{Beta}(\alpha, \beta)$, then
$$ \mathbb{E}[X] = \frac{\alpha}{\alpha + \beta} , \qquad \operatorname{Var}(X) = \frac{\alpha \beta}{(\alpha + \beta)^2 (\alpha + \beta + 1)} . $$
:::

::: proof
By @thm:lotus, $\mathbb{E}[X] = \mathrm{B}(\alpha + 1, \beta) / \mathrm{B}(\alpha, \beta) = \frac{\alpha}{\alpha + \beta}$, by part 2 of @prop:cl-beta-function. Apply part 2 twice: $\mathbb{E}[X^2] = \mathrm{B}(\alpha + 2, \beta) / \mathrm{B}(\alpha, \beta) = \frac{(\alpha + 1) \alpha}{(\alpha + \beta + 1)(\alpha + \beta)}$. Then
$$ \operatorname{Var}(X) = \frac{\alpha (\alpha + 1)}{(\alpha + \beta)(\alpha + \beta + 1)} - \frac{\alpha^2}{(\alpha + \beta)^2} = \frac{\alpha \big( (\alpha + 1)(\alpha + \beta) - \alpha (\alpha + \beta + 1) \big)}{(\alpha + \beta)^2 (\alpha + \beta + 1)} , $$
and the bracket in the numerator is $\beta$.
:::

The mean of $\operatorname{Beta}(\alpha, \beta)$ is the fraction of $\alpha$ in $\alpha + \beta$. When both parameters grow with a fixed ratio, the variance tends to 0 and the law concentrates near its mean. So $\operatorname{Beta}(2, 5)$ and $\operatorname{Beta}(20, 50)$ have the same mean $\frac27$, but the second law is much more certain. The maximum of 10 uniform numbers has the mean $\frac{10}{11}$, by the case $\alpha = 10$, $\beta = 1$.

::: pitfall pit:cl-gamma-parameters (Two gammas and two conventions)
The gamma function $\Gamma(x)$ is a number for each $x > 0$. The gamma law $\operatorname{Gamma}(\alpha, \lambda)$ is a distribution, and $\Gamma(\alpha)$ is only its normalizing constant. Also, the second parameter of the gamma law is a rate in this book and in Mathlib (`ProbabilityTheory.gammaMeasure a r`), but many books and programs use the scale $\theta = 1/\lambda$. With the scale, the mean is $\alpha\theta$. Check the convention before you use a formula or a program.
:::

::: check chk:cl-gamma-beta
1. Let $X \sim \operatorname{Gamma}(4, 2)$. Find $\mathbb{E}[X]$, $\operatorname{Var}(X)$ and $\mathbb{E}[1/X]$.
2. Compute $\mathrm{B}(2, 3)$ and the density of $\operatorname{Beta}(2, 3)$. Find its mean and its largest value.
3. Ten independent numbers are uniform on $[0, 1]$. Find the law of their maximum and the probability that the maximum is below 0.8.
:::
