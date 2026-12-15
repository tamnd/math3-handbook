---
title: The exponential law
---

Return to the help desk of @sec:dl-rare-events, where calls come at random moments, on average 3 per minute. In the model with small time slots, the wait for the first call had the tail $\mathbb{P}(T_n > t) = (1 - 3/n)^{\lfloor nt \rfloor}$, and this tends to $e^{-3t}$ (@prop:dl-slots-limit). The limit is the tail of a law with a density, the exponential law. It describes waits for events that come without warning: the next call, the next decay of a radioactive atom, the failure of a part that does not wear out.

## The definition

::: definition def:exponential-law (Exponential distribution)
Let $\lambda > 0$. A random variable $X$ has the **exponential distribution** with the rate $\lambda$ if it has the density
$$ f(x) = \begin{cases} \lambda e^{-\lambda x} , & x \ge 0 , \\ 0 , & x < 0 . \end{cases} $$
We write $X \sim \operatorname{Exp}(\lambda)$.
:::

The integral of the density over $[0, b]$ is $1 - e^{-\lambda b}$, which tends to 1. So the distribution function and the tail are
$$ F(x) = 1 - e^{-\lambda x} , \qquad \mathbb{P}(X > x) = e^{-\lambda x} \qquad \text{for } x \ge 0 , $$ {#eq:cl-exponential-tail}
and $F(x) = 0$ for $x < 0$. Chapter 3 met this law as the image of a uniform variable, $-\frac1\lambda \ln U$ (@ex:rv-exponential-from-uniform). @fig:cl-exponential shows three densities. A large rate means short waits: the density starts high at $\lambda$ and falls fast.

::: figure fig:cl-exponential {fig=p1-exponential-density width=1}
(a) The exponential densities $\lambda e^{-\lambda t}$ for $\lambda = \frac12$, 1 and 2. Each starts at the height $\lambda$. (b) The tails $\mathbb{P}(G_n / n > t)$ of the scaled geometric variables with $G_n \sim \operatorname{Geom}(1/n)$, as staircases for $n = 3$ and $n = 12$, against their limit $e^{-t}$. The steps get finer and closer to the curve as $n$ grows.
:::

Examples of exponential variables, in the ideal case:

- the time to the next call at a help desk, when calls come at random moments at a constant rate;
- the life of a radioactive atom;
- the time between two clicks of a Geiger counter;
- the life of an electronic part that fails by accident, not by wear.

## Moments through the gamma function

The moments of the exponential law are values of the gamma function $\Gamma(x) = \int_0^\infty t^{x-1} e^{-t} \, dt$ of @def:gamma-function. Recall that $\Gamma(n + 1) = n!$ for integers $n \ge 0$ (@prop:gamma-factorial).

::: proposition prop:cl-exponential-moments (Moments of the exponential law)
Let $X \sim \operatorname{Exp}(\lambda)$ and let $s > -1$ be real. Then
$$ \mathbb{E}[X^s] = \frac{\Gamma(s + 1)}{\lambda^s} . $$
In particular $\mathbb{E}[X^k] = k! / \lambda^k$ for integers $k \ge 0$, $\mathbb{E}[X] = \dfrac1\lambda$ and $\operatorname{Var}(X) = \dfrac{1}{\lambda^2}$.
:::

::: proof
The variable $X^s$ is nonnegative, so by @thm:lotus its mean is $\int_0^\infty x^s \lambda e^{-\lambda x} \, dx$. Substitute $t = \lambda x$ on $[c, b]$ with $0 < c < b$ (@cor:ftc-linear-substitution), and let $c \to 0^+$ and $b \to \infty$:
$$ \int_0^\infty x^s \lambda e^{-\lambda x} \, dx = \int_0^\infty \Big( \frac{t}{\lambda} \Big)^s e^{-t} \, dt = \frac{1}{\lambda^s} \int_0^\infty t^{(s+1) - 1} e^{-t} \, dt = \frac{\Gamma(s + 1)}{\lambda^s} . $$
The last integral converges since $s + 1 > 0$. With $s = 1$ and $s = 2$ we get $\mathbb{E}[X] = 1/\lambda$ and $\mathbb{E}[X^2] = 2/\lambda^2$, so $\operatorname{Var}(X) = 2/\lambda^2 - 1/\lambda^2 = 1/\lambda^2$ by @prop:variance-formula.
:::

So the rate is the reciprocal of the mean wait, and the standard deviation equals the mean. If calls come at the rate of 3 per minute, the mean wait is 20 seconds. The median $m$ solves $e^{-\lambda m} = \frac12$, so $m = \ln 2 / \lambda$, which is about 69% of the mean. For a radioactive atom the median is the half-life. Carbon 14 has the half-life of about 5730 years, so its rate is $\lambda = \ln 2 / 5730 \approx 1.21 \cdot 10^{-4}$ per year, and the mean life of an atom is about 8270 years.

## The limit of geometric laws

The slot model of Chapter 5 makes the link between the two waiting times precise. A geometric wait counts slots of length $1/n$, and in the limit it becomes an exponential wait.

::: proposition prop:exponential-geometric-limit (The exponential law as a limit of geometric laws)
Let $\lambda > 0$, and for each integer $n > \lambda$ let $G_n \sim \operatorname{Geom}(\lambda / n)$. Then for each real $t$,
$$ \mathbb{P}\Big( \frac{G_n}{n} \le t \Big) \to F(t) \qquad (n \to \infty) , $$
where $F$ is the distribution function of $\operatorname{Exp}(\lambda)$. Also $\mathbb{E}[G_n / n] = 1/\lambda$ for each $n$.
:::

::: proof
For $t < 0$ both sides are 0, since $G_n \ge 1$. Let $t \ge 0$. The variable $G_n$ takes integer values, so $G_n > nt$ holds exactly when $G_n > \lfloor nt \rfloor$. By @eq:dl-geometric-tail,
$$ \mathbb{P}\Big( \frac{G_n}{n} > t \Big) = \Big( 1 - \frac{\lambda}{n} \Big)^{\lfloor nt \rfloor} = \exp\Big( \frac{\lfloor nt \rfloor}{n} \cdot n \ln\Big( 1 - \frac\lambda n \Big) \Big) . $$
As $n \to \infty$, $(1 - \lambda/n)^n \to e^{-\lambda}$ by @prop:elem-exp-limit, so $n \ln(1 - \lambda/n) \to -\lambda$, by the continuity of the logarithm. Also $nt - 1 < \lfloor nt \rfloor \le nt$, so $\lfloor nt \rfloor / n \to t$. The exponent tends to $-\lambda t$, and by the continuity of the exponential function the tail tends to $e^{-\lambda t}$. So $\mathbb{P}(G_n / n \le t) \to 1 - e^{-\lambda t} = F(t)$. The mean is $\frac1n \cdot \frac{n}{\lambda} = \frac1\lambda$ by @prop:dl-geometric-mean-variance.
:::

Panel (b) of @fig:cl-exponential shows the convergence for $\lambda = 1$. The variances converge too: $\operatorname{Var}(G_n / n) = (1 - \lambda/n) / \lambda^2 \to 1/\lambda^2$. Chapter 11 calls this kind of limit convergence in distribution.

## No memory

The geometric law has no memory (@thm:geometric-memoryless). The property survives the limit.

::: theorem thm:exponential-memoryless (The exponential law has no memory)
Let $X \sim \operatorname{Exp}(\lambda)$. Then for all $s, t \ge 0$,
$$ \mathbb{P}(X > s + t \mid X > s) = \mathbb{P}(X > t) . $$
Moreover, for $s \ge 0$, the conditional law of $X - s$ given $X > s$ is again $\operatorname{Exp}(\lambda)$.
:::

::: proof
The event $\{X > s + t\}$ is contained in $\{X > s\}$, and $\mathbb{P}(X > s) = e^{-\lambda s} > 0$. By @eq:cl-exponential-tail,
$$ \mathbb{P}(X > s + t \mid X > s) = \frac{\mathbb{P}(X > s + t)}{\mathbb{P}(X > s)} = \frac{e^{-\lambda (s + t)}}{e^{-\lambda s}} = e^{-\lambda t} = \mathbb{P}(X > t) . $$
So given $X > s$, the variable $X - s$ has the tail $e^{-\lambda t}$ for $t \ge 0$, and it is nonnegative. Its conditional distribution function is $1 - e^{-\lambda t}$ for $t \ge 0$ and 0 for $t < 0$, the distribution function of $\operatorname{Exp}(\lambda)$.
:::

@fig:cl-memoryless shows the proof as a picture. Cut the density at $s$, keep the part to the right, move it to 0 and divide it by $e^{-\lambda s}$. The result is the original density. An atom that has existed for a thousand years decays in the next year with the same probability as a new atom. Atoms do not age.

::: figure fig:cl-memoryless {fig=p1-memoryless-exponential width=1}
No memory for $\operatorname{Exp}(1)$. (a) The density $e^{-t}$, with the part where $T > s = 1$ shaded. (b) The shaded part moved by $s$ to the left and divided by $\mathbb{P}(T > s) = e^{-s}$. It covers the original density, drawn as a dashed outline.
:::

The memoryless property gives a second meaning to the rate. For a small $h > 0$,
$$ \mathbb{P}(X \le s + h \mid X > s) = 1 - e^{-\lambda h} = \lambda h + O(h^2) . $$
So in each short interval of length $h$, a part that still works fails with the probability of about $\lambda h$, whatever its age. Among the laws with a density on $[0, \infty)$, only the exponential laws have no memory (@exr:cl-memoryless-characterization). So if a waiting time has no memory, then its law is exponential, and only the rate remains to be found.

A non-example: the wait for a bus that comes every 10 minutes on a fixed timetable is $\operatorname{Unif}(0, 10)$ by @sec:cl-uniform. After 9 minutes of waiting, the bus comes within one minute for sure. The past wait tells much about the future wait. Human lives have a memory too: an old person is more likely to die in the next year than a young one.

## The first of several events

A machine has two parts. The first part fails after an $\operatorname{Exp}(\lambda)$ time and the second after an independent $\operatorname{Exp}(\mu)$ time. The machine stops at the first failure. When does it stop?

::: proposition prop:cl-exponential-minimum (The minimum of independent exponentials)
Let $X_1, \ldots, X_n$ be independent with $X_i \sim \operatorname{Exp}(\lambda_i)$. Then
$$ \min(X_1, \ldots, X_n) \sim \operatorname{Exp}(\lambda_1 + \cdots + \lambda_n) . $$
:::

::: proof
Let $M = \min(X_1, \ldots, X_n)$ and $t \ge 0$. The minimum exceeds $t$ exactly when each $X_i$ exceeds $t$. The events $\{X_i \le t\}$ are mutually independent, so their complements $\{X_i > t\}$ are too (@prop:cp-independent-complements). Hence
$$ \mathbb{P}(M > t) = \prod_{i=1}^n \mathbb{P}(X_i > t) = \prod_{i=1}^n e^{-\lambda_i t} = e^{-(\lambda_1 + \cdots + \lambda_n) t} . $$
For $t < 0$, $\mathbb{P}(M \le t) = 0$. This is the distribution function of $\operatorname{Exp}(\lambda_1 + \cdots + \lambda_n)$, so by @thm:cdf-determines-distribution $M$ has this law.
:::

The rates add. Suppose that calls from adults come at the rate of 2 per minute, and calls from children at the rate of 1 per minute, independently. Then the first call of either kind comes at the rate 3. This matches the slot model, where the two streams together give a stream with the rate 3.

::: example ex:cl-exponential-lamps (A worked example: two lamps)
A room has two lamps. Their lives are independent, with the means of 1000 and 500 hours, and they do not age. Find the mean time until the first lamp fails, and the probability that both still work after 400 hours.

The lives are $X \sim \operatorname{Exp}(\frac{1}{1000})$ and $Y \sim \operatorname{Exp}(\frac{1}{500})$, with the rates in failures per hour. By @prop:cl-exponential-minimum, the first failure is exponential with the rate $\frac{1}{1000} + \frac{2}{1000} = \frac{3}{1000}$. Its mean is $\frac{1000}{3} \approx 333$ hours. Both lamps work after 400 hours when the first failure comes after 400 hours, which has the probability $e^{-400 \cdot 3/1000} = e^{-1.2} \approx 0.30$.
:::

::: pitfall pit:cl-rate-or-mean (Rate or mean)
Books write the exponential law in two ways. This book and Mathlib (`ProbabilityTheory.expMeasure r`) use the rate $\lambda$, with the density $\lambda e^{-\lambda x}$ and the mean $1/\lambda$. Other books and some software use the mean $\theta = 1/\lambda$, with the density $\frac1\theta e^{-x/\theta}$. So "the exponential law with the parameter 2" has the mean $\frac12$ in one book and 2 in the other. Check which one is meant before you compute.
:::

::: check chk:cl-exponential
1. Let $X \sim \operatorname{Exp}(2)$. Find $\mathbb{P}(X > 1)$, $\mathbb{P}(1 < X \le 2)$ and the median of $X$.
2. A part has an exponential life with the mean 4 years. It has worked for 3 years. Find the probability that it works for 2 more years.
3. Three independent servers fail after exponential times with the means 10, 20 and 20 days. Find the law of the time to the first failure, and its mean.
:::
