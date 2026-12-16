---
title: Exercises
---

::: exercise exr:nle-by-hand {level=1}
Let $f(x) = x^3 - x - 1$, with the root $p = 1.3247180$. Do three steps of each method, and give the errors.

1. Bisection from $[1, 2]$.
2. Regula falsi from $[1, 2]$, and the secant method from $x_0 = 1$, $x_1 = 2$. Why do they agree at first?
3. Newton's method from $x_0 = 1.5$.
:::

::: exercise exr:nle-half-plus {level=1}
Find the order and the asymptotic error constant of the iteration $x_{n + 1} = x_n/2 + 1/x_n$ at its positive fixed point. Which method is it?
:::

::: exercise exr:nle-reciprocal {level=1}
1. Derive the step $x_{n + 1} = x_n (2 - a x_n)$ of Newton's method for $1/x - a$, where $a > 0$.
2. For which $x_0$ does it converge? Use $r_{n + 1} = r_n^2$ with $r_n = 1 - a x_n$.
3. Compute $1/3$ from $x_0 = 0.3$ in three steps.
:::

::: exercise exr:nle-stopping {level=1}
Let $f(x) = (x - 1)^{10}$. Explain what goes wrong with each stopping test of @sec:nle-brackets: the residual test with $\tau = 10^{-12}$, the step test for Newton's method, and the bracket test.
:::

::: exercise exr:nle-falsi-sqrt2 {level=2}
1. Run regula falsi for $x^2 - 2$ from $[1, 2]$ by hand, and show that the first three points are $4/3$, $7/5$ and $24/17$.
2. Show that the rate @eq:nle-falsi-rate is $3 - 2\sqrt{2} \approx 0.1716$, and compare with the quotients of your errors.
:::

::: exercise exr:nle-aitken-secant {level=2}
1. Show that $\hat{x}_n$ of @eq:nle-aitken is the secant step for $f(x) = g(x) - x$ from $x_n$ and $x_{n + 1}$, where $x_{n + 1} = g(x_n)$ and $x_{n + 2} = g(x_{n + 1})$.
2. Compute $\hat{x}_n$ for $x_n = 1/(n + 1)$, and show that $\hat{x}_n/x_n \to 1/2$. Why does @prop:nle-aitken not apply?
:::

::: exercise exr:nle-triple {level=2}
1. Show that Newton's method for $f(x) = (x - 1)^3$ gives $x_{n + 1} - 1 = \frac{2}{3} (x_n - 1)$ exactly, and that the step $x - 3 f/f'$ finds the root in one step.
2. A program sees the quotients $e_{n + 1}/e_n$ tend to $0.75$. What multiplicity does it guess?
:::

::: exercise exr:nle-cos-forms {level=2}
Three fixed point forms of $x = \cos x$ are $g_1(x) = \cos x$, $g_2(x) = \arccos x$ and $g_3(x) = (x + \cos x)/2$. Find $\lvert g_i'(p) \rvert$ for each. Which iterations converge near $p$, and which is fastest?
:::

::: exercise exr:nle-system-circle {level=2}
Solve $x^2 + y^2 = 2$, $x = y$ by Newton's method for systems from $(2, 0)$. Do three steps, and check that the errors behave as @thm:nle-newton-system predicts.
:::

::: exercise exr:nle-cost-digits {level=2}
A start has one correct digit, and we want 16. Count the steps and the cost of Newton's method and of the secant method when $f'$ costs $\theta = 0.25$ and when it costs $\theta = 1$ times as much as $f$. Compare with @eq:nle-cost.
:::

::: exercise exr:nle-secant-full {level=3}
Under the assumptions of @thm:nle-secant-order with $f''(p) \ne 0$ and $e_n \ne 0$, show that
$$ \frac{\lvert e_{n + 1} \rvert}{\lvert e_n \rvert^\phi} \to \lvert C \rvert^{1/\phi} , \qquad C = \frac{f''(p)}{2 f'(p)} . $$
:::

::: exercise exr:nle-halley {level=3}
Halley's method is $x_{n + 1} = x_n - \dfrac{2 f(x_n) f'(x_n)}{2 f'(x_n)^2 - f(x_n) f''(x_n)}$. Show that it has order 3 at a simple root when $f$ is three times continuously differentiable.
:::

::: exercise exr:nle-convex-everywhere {level=3}
Let $f$ be twice differentiable on $\mathbb{R}$ with $f' > 0$, $f'' \ge 0$ and a root $p$. Show that Newton's method converges to $p$ from every $x_0 \in \mathbb{R}$. Give an example where $x_1$ is much farther from $p$ than $x_0$.
:::

::: exercise exr:nle-double-condition {level=3}
Let $p(r) = p'(r) = 0 \ne p''(r)$.

1. Show that $p(x) - \varepsilon$ has two roots $r \pm \sqrt{2 \varepsilon / p''(r)} + O(\varepsilon)$ for small $\varepsilon$ with $\varepsilon / p''(r) > 0$.
2. Conclude that a double root of a polynomial whose coefficients carry relative errors of size $u$ is found to about $\sqrt{u}$ only, and compare with @fig:nle-multiple-root.
:::

::: exercise exr:nle-brent-guarantee {level=4 source=brent1973}
Prove that Brent's method converges for every continuous $f$ with a change of sign on $[a, b]$. Prove also that it needs at most about $N^2$ values of $f$, where $N$ is the number for bisection with the same tolerance.
:::

::: exercise exr:nle-illinois-order {level=4 source=dowell1971}
Show that the Illinois method has the order $3^{1/3} \approx 1.442$ at a simple root where $f'' \ne 0$.
:::

::: exercise exr:nle-basins-four {level=2 compute=true}
Change the Go program of @fig:nle-newton-basins to $z^4 = 1$. Colour each start by its root and count the steps to reach it within $10^{-8}$. Show that starts on the diagonals $y = \pm x$ never converge, and explain why.
:::

## Talk about it

- Explain to a friend why a fast method needs a slow one as a guard, with Brent's method as the example.
- Newton's method doubles the digits in each step, but only near the root. Discuss how you would find a good start for a new problem.
- Is a stopping test on the residual or on the step better? Discuss with the examples of @sec:nle-brackets and @sec:nle-newton.
- Small project: write a Go program that finds all roots of a polynomial with real roots by Newton's method and deflation, in a stable order, and compare with the eigenvalues of the companion matrix.
