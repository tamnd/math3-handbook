---
title: Polynomials from coin tosses
---

In Chapter 14 of N1 we met the Bernstein polynomial of a function $f$ on $[0, 1]$ (@def:bernstein-polynomial),
$$ B_n f(x) = \sum_{k=0}^n f\!\left(\frac kn\right) \binom nk x^k (1 - x)^{n-k} , $$
and we proved that $B_n f \to f$ uniformly for each continuous $f$ (@thm:weierstrass-approximation). Sergei Bernstein found these polynomials in 1912, and he found them with probability [@bernstein1912]. His proof is the weak law of large numbers, used for all coins at once. In this section we read the N1 proof again in this language.

Fix $x \in [0, 1]$, and toss $n$ times a coin that shows heads with the probability $x$. Let $S_n$ be the number of heads. Then $S_n$ is binomial with the parameters $n$ and $x$ (@def:binomial), so $\mathbb{P}(S_n = k) = \binom nk x^k (1 - x)^{n-k}$. By @thm:lotus,
$$ B_n f(x) = \mathbb{E}\Big[ f\Big( \frac{S_n}{n} \Big) \Big] . $$ {#eq:lln-bernstein-mean}
So $B_n f(x)$ is the mean of $f$ at the frequency of heads. By the weak law, the frequency $\frac{S_n}{n}$ is close to $x$ with a high probability. A continuous $f$ changes little near $x$, so $f(\frac{S_n}{n})$ is close to $f(x)$ with a high probability, and so is its mean. The only work is to make the bounds independent of $x$.

::: proposition prop:bernstein-polynomials (Bernstein polynomials by the weak law)
Let $f$ be continuous on $[0, 1]$, with $|f| \le M$. Let $\varepsilon > 0$, and let $\delta > 0$ be such that $|f(s) - f(t)| \le \varepsilon$ whenever $|s - t| < \delta$. Then for all $n \ge 1$ and all $x \in [0, 1]$,
$$ |B_n f(x) - f(x)| \le \varepsilon + \frac{M}{2n\delta^2} . $$
So $B_n f \to f$ uniformly on $[0, 1]$.
:::

::: proof
Such a $\delta$ exists by @thm:heine-cantor, since $f$ is continuous on a closed bounded interval (@def:uniformly-continuous). Fix $x$, and let $A$ be the event $\{|\frac{S_n}{n} - x| \ge \delta\}$. The frequency $\frac{S_n}{n}$ has the mean $x$ and the variance $\frac{x(1 - x)}{n} \le \frac{1}{4n}$, so Chebyshev's inequality gives
$$ \mathbb{P}(A) \le \frac{x(1 - x)}{n\delta^2} \le \frac{1}{4n\delta^2} . $$
This bound does not depend on $x$. By @eq:lln-bernstein-mean and the monotonicity of the expectation,
$$ |B_n f(x) - f(x)| = \Big| \mathbb{E}\Big[ f\Big(\frac{S_n}{n}\Big) - f(x) \Big] \Big| \le \mathbb{E}\Big[ \Big| f\Big(\frac{S_n}{n}\Big) - f(x) \Big| \Big] . $$
Split the last mean on $A$ and on its complement. Outside $A$ the integrand is at most $\varepsilon$. On $A$ it is at most $2M$. So
$$ |B_n f(x) - f(x)| \le \varepsilon + 2M \, \mathbb{P}(A) \le \varepsilon + \frac{2M}{4n\delta^2} = \varepsilon + \frac{M}{2n\delta^2} . $$
For a given $\varepsilon$, the right side is below $2\varepsilon$ for all $n > \frac{M}{2\varepsilon\delta^2}$, for all $x$ at once.
:::

::: lean prop:bernstein-polynomials
:::

The proof is the N1 proof, line for line. The third sum of @lem:fs-bernstein-moments is the variance of $\frac{S_n}{n}$, and the step that splits the indices $k$ is Chebyshev's inequality. Probability gives the reason why the sums work: $B_n f(x)$ is an average of $f$ near $x$, with the weights of a binomial law. @fig:lln-bernstein shows the polynomials and the weights.

::: figure fig:lln-bernstein {fig=p1-bernstein width=1}
(a) The function $f(x) = \sin(2\pi x)$ (grey) and its Bernstein polynomials for $n = 5$ (dotted), $20$ (dashed) and $100$ (solid). The largest errors are $0.54$, $0.18$ and $0.039$, between $x = 0.27$ and $x = 0.3$, and at the mirror points. (b) The weights $\binom nk x^k (1 - x)^{n-k}$ at $x = 0.3$, against $\frac kn$, for $n = 20$ (bars) and $n = 100$ (dots). The weight outside $[0.2, 0.4]$ falls from $0.22$ to $0.021$.
:::

::: example ex:lln-bernstein-sine (How fast for a smooth function)
For $f(x) = \sin(2\pi x)$ we can take $M = 1$, and $|f'| \le 2\pi$, so $\delta = \frac{\varepsilon}{2\pi}$ works. The bound of @prop:bernstein-polynomials is then $\varepsilon + \frac{2\pi^2}{n\varepsilon^2}$. The best choice $\varepsilon = (4\pi^2/n)^{1/3}$ gives the bound $\frac32 (4\pi^2/n)^{1/3}$, of order $n^{-1/3}$. For $n = 100$ it is about $1.10$. The true error for $n = 100$ is $0.039$. The bound is valid, but it is crude.

A better estimate uses a Taylor expansion of $f$ at $x$ (@thm:taylor-lagrange):
$$ f\Big(\frac{S_n}{n}\Big) = f(x) + f'(x) \Big( \frac{S_n}{n} - x \Big) + \frac12 f''(\xi) \Big( \frac{S_n}{n} - x \Big)^2 $$
for some $\xi$ between $x$ and $\frac{S_n}{n}$. Take means. The middle term has the mean 0, and the last term has the mean about $\frac12 f''(x) \frac{x(1 - x)}{n}$. At $x = \frac14$ this is $\frac12 (-4\pi^2) \frac{3}{16n} \approx -\frac{3.70}{n}$. For $n = 100$ the prediction is $-0.037$, and the computed value is $B_{100} f(\frac14) - 1 = -0.036$.
:::

Hoeffding's inequality improves the tail term. The frequency $\frac{S_n}{n}$ is a mean of $n$ independent variables with values in $[0, 1]$, so @thm:hoeffding gives $\mathbb{P}(A) \le 2e^{-2n\delta^2}$. The bound of @prop:bernstein-polynomials becomes $\varepsilon + 4M e^{-2n\delta^2}$. For a fixed $\delta$, the tail term now decreases exponentially in $n$, and the size of the error depends mostly on $\varepsilon$, that is, on the smoothness of $f$.

::: pitfall pit:lln-bernstein-interpolate (Bernstein polynomials do not interpolate)
$B_n f$ does not interpolate $f$: in general $B_n f(\frac kn) \ne f(\frac kn)$. It agrees with $f$ only at the ends, since $S_n = 0$ for $x = 0$ and $S_n = n$ for $x = 1$. Also, $B_n$ does not keep polynomials: $B_n f \ne f$ for $f(x) = x^2$ (@ex:fs-bernstein-small). Bernstein polynomials are a tool for proofs. For the best polynomial of a given degree, numerical analysis has better methods.
:::

::: check chk:lln-bernstein
1. Use @eq:lln-bernstein-mean and $\operatorname{Var}(\frac{S_n}{n}) = \frac{x(1 - x)}{n}$ to find $B_n f$ for $f(x) = x^2$.
2. Let $f$ be continuous and $f \ge 0$ on $[0, 1]$. Why is $B_n f \ge 0$ on $[0, 1]$?
3. For $f(x) = |x - \frac12|$, what is $B_n f(\frac12) - f(\frac12)$ in terms of $S_n$? Use Jensen's inequality to show that it is at most $\frac{1}{2\sqrt n}$.
:::
