---
title: Exercises
---

::: exercise exr:tech-table-practice {level=1}
Compute the integrals with the table of @sec:tech-table and the three rules that extend it.

1. $\int_0^1 (e^x + 2x) \, dx$
2. $\int_0^{\pi/4} \cos 2x \, dx$
3. $\int_1^e \frac{\ln x}{x} \, dx$
4. $\int_0^1 2x \, e^{x^2} \, dx$
5. $\int_0^3 \frac{dx}{\sqrt{1 + x}}$
:::

::: exercise exr:tech-parts-practice {level=1}
Compute the integrals by parts.

1. $\int_0^1 x \, e^x \, dx$
2. $\int_1^e x \ln x \, dx$
3. $\int_0^\pi x^2 \sin x \, dx$
4. $\int_0^{\pi/2} e^x \cos x \, dx$
:::

::: exercise exr:tech-pf-practice {level=1}
Compute the integrals with partial fractions.

1. $\int_2^3 \frac{dx}{x^2 - 1}$
2. $\int_0^1 \frac{x^2}{x + 1} \, dx$
3. $\int_1^2 \frac{dx}{x^2 (x + 1)}$
4. $\int_0^1 \frac{dx}{x^2 + x + 1}$. Complete the square, and use $\arctan \sqrt 3 = \pi/3$ and $\arctan(1/\sqrt 3) = \pi/6$ (@exr:elem-special-values).
:::

::: exercise exr:tech-improper-practice {level=1}
Decide whether each improper integral converges. Compute the value when it converges.

1. $\int_1^\infty \frac{dx}{x^3}$
2. $\int_0^1 \ln x \, dx$
3. $\int_0^\infty x \, e^{-x} \, dx$
4. $\int_2^\infty \frac{dx}{x \ln x}$
5. $\int_{-1}^{1} \frac{dx}{x^2}$
:::

::: exercise exr:tech-trig-powers {level=2}
Compute the integrals with @eq:tech-half-angle.

1. $\int_0^{\pi/2} \sin^4 x \, dx$
2. $\int_0^{\pi/2} \cos^5 x \, dx$. Write $\cos^5 = (1 - \sin^2)^2 \cos$.
3. $\int_0^{\pi} \sin^2 x \cos^2 x \, dx$
:::

::: exercise exr:tech-weierstrass {level=2}
Let $g(t) = 2 \arctan t$ for $t \in \mathbb{R}$.

1. Show that $\cos g(t) = \frac{1 - t^2}{1 + t^2}$ and $\sin g(t) = \frac{2t}{1 + t^2}$. Use $\cos 2\theta = \frac{1 - \tan^2 \theta}{1 + \tan^2 \theta}$ and $\sin 2\theta = \frac{2 \tan \theta}{1 + \tan^2 \theta}$, which follow from @prop:elem-addition.
2. Compute $\int_0^{\pi/2} \frac{dx}{2 + \cos x}$ with the substitution $x = g(t)$.
3. Explain why this substitution turns each integral of a rational function of $\sin x$ and $\cos x$ into an integral of a rational function of $t$.
:::

::: exercise exr:tech-quadratic-recursion {level=2}
For each integer $k \ge 1$ let $J_k = \int_0^1 \frac{dx}{(1 + x^2)^k}$.

1. Integrate $1 \cdot (1 + x^2)^{-k}$ by parts, and show that $2k \, J_{k+1} = 2^{-k} + (2k - 1) J_k$.
2. Compute $J_1$, $J_2$ and $J_3$. Compare $J_2$ with @ex:tech-tan-substitution.
3. Show in the same way that an antiderivative of $(1 + x^2)^{-k-1}$ is $\frac{x}{2k (1 + x^2)^k}$ plus $\frac{2k - 1}{2k}$ times an antiderivative of $(1 + x^2)^{-k}$.
:::

::: exercise exr:tech-sin-over-x {level=2}
1. Integrate by parts on $[1, b]$ and show that $\int_1^\infty \frac{\sin x}{x} \, dx$ converges.
2. Show that $|\sin x| \ge \sin^2 x = \frac{1 - \cos 2x}{2}$, and deduce that $\int_1^\infty \frac{|\sin x|}{x} \, dx$ diverges.
3. The function $\frac{\sin x}{x}$ tends to 1 as $x \to 0^+$. Explain why $\int_0^\infty \frac{\sin x}{x} \, dx$ converges, but not absolutely.
:::

::: exercise exr:tech-gamma-recursion {level=2}
1. Show that $\Gamma(x + 1) = x \, \Gamma(x)$ for each real $x > 0$. Integrate by parts on $[c, b]$, with $0 < c < b$, and use @prop:exp-dominates-polynomials for the limit at $\infty$.
2. Compute $\Gamma(\tfrac52)$ and $\Gamma(\tfrac72)$.
3. Show that $\Gamma(n + \tfrac12) = \frac{(2n)!}{4^n \, n!} \sqrt \pi$ for each integer $n \ge 0$.
:::

::: exercise exr:tech-which-converge {level=2}
Decide whether each improper integral converges. Compute the value where you can.

1. $\int_1^\infty \frac{dx}{x \sqrt{1 + x}}$
2. $\int_0^1 \frac{dx}{x (1 + x)}$
3. $\int_0^\infty \frac{dx}{\sqrt x \, (1 + x)}$. Substitute $x = u^2$.
4. $\int_0^1 \frac{\ln x}{\sqrt x} \, dx$
5. $\int_1^\infty \frac{\ln x}{x^2} \, dx$
6. $\int_0^{\pi/2} \frac{dx}{\sin x}$. Use $\sin x \le x$ for $x \ge 0$.
:::

::: exercise exr:tech-tail-not-zero {level=2}
1. Build a continuous function $f \ge 0$ on $[1, \infty)$ with $f(n) = 1$ for each integer $n \ge 2$ such that $\int_1^\infty f$ converges. Use a triangle of height 1 and area $1/n^2$ at each $n$.
2. Show that if $f \ge 0$ is decreasing on $[a, \infty)$ and $\int_a^\infty f$ converges, then $f(x) \to 0$ as $x \to \infty$. Compare $f(x)$ with $\frac{2}{x - a} \int_{(a+x)/2}^{x} f$.
3. Show that if $\int_a^\infty f$ converges and $f(x)$ tends to a limit $L$ as $x \to \infty$, then $L = 0$.
:::

::: exercise exr:tech-zeta-tails {level=2}
Use @eq:tech-tail-bounds.

1. How many terms of $\sum 1/k^2$ do you need for a tail below $10^{-6}$?
2. Show that $\sum_{k=1}^{n} \frac{1}{k^2} + \frac{1}{n + 1} \le \sum_{k=1}^{\infty} \frac{1}{k^2} \le \sum_{k=1}^{n} \frac{1}{k^2} + \frac1n$. How wide is this bracket for $n = 1000$?
3. How many terms of $\sum 1/k^4$ do you need for a tail below $10^{-6}$?
:::

::: exercise exr:tech-harmonic-compute {level=2 compute=true}
Use the program of @sec:tech-integral-test, or write your own.

1. Print $H_n - \ln n$ for $n = 10, 100, 1000, 10^4, 10^5, 10^6$, and check that the errors $\varepsilon_n$ are close to $\frac{1}{2n}$.
2. Find the least $n$ with $H_n \ge 10$, and compare with $e^{10 - \gamma}$.
3. The program adds the terms from $k = n$ down to $k = 1$. Add them in the other order with 32-bit floats for $n = 10^7$, and compare. Explain the difference.
:::

::: exercise exr:tech-gaussian-moments {level=2}
1. Integrate by parts and show that $\int_{-\infty}^{\infty} x^2 e^{-x^2} \, dx = \frac{\sqrt \pi}{2}$.
2. Show that $\int_0^\infty x^{2n} e^{-x^2} \, dx = \frac12 \Gamma(n + \tfrac12)$ for each integer $n \ge 0$. Substitute $t = x^2$.
3. Show that $\int_{-\infty}^{\infty} x^2 \frac{e^{-x^2/2}}{\sqrt{2\pi}} \, dx = 1$. In the volume on probability, this says that the normal law of @ex:tech-normal-density has the variance 1.
:::

::: exercise exr:tech-limit-comparison {level=2}
Let $f$ and $g$ be continuous and positive on $[a, \infty)$, with $f(x)/g(x) \to L$ as $x \to \infty$ for some $L > 0$.

1. Show that $\int_a^\infty f$ converges if and only if $\int_a^\infty g$ converges. Use @prop:improper-comparison with $\frac L2 g \le f \le 2L g$ for large $x$.
2. Decide the convergence of $\int_1^\infty \frac{dx}{\sqrt{x^3 + 1}}$ and of $\int_1^\infty \frac{x + 1}{x^2 + 5} \, dx$.
3. Decide the convergence of $\int_1^\infty \frac{\sqrt{x + 1} - \sqrt x}{x} \, dx$.
:::

::: exercise exr:tech-euler-constant {level=3}
Let $d_n = H_n - \ln n$ and $\varepsilon_n = d_n - \gamma$, as in @sec:tech-integral-test. For $k \ge 1$ let $t_k = \frac12 \big( \frac1k + \frac{1}{k + 1} \big) - \int_k^{k+1} \frac{dx}{x}$, the area between the chord and the graph of $1/x$.

1. Show that $d_k - d_{k+1} = \frac12 \big( \frac1k - \frac{1}{k + 1} \big) - t_k$, and deduce that $\varepsilon_n = \frac{1}{2n} - \sum_{k \ge n} t_k$.
2. Use convexity to show that $t_k \ge 0$, and that $\int_k^{k+1} \frac{dx}{x} \ge \frac{2}{2k + 1}$, the value at the midpoint. Deduce that $0 \le t_k \le \frac{1}{2k (k + 1)(2k + 1)}$.
3. Show that $\frac{1}{2k (k + 1)(2k + 1)} \le \frac18 \big( \frac{1}{k^2} - \frac{1}{(k + 1)^2} \big)$, and deduce that $\frac{1}{2n} - \frac{1}{8n^2} \le \varepsilon_n \le \frac{1}{2n}$.
4. With $H_{10} - \ln 10 \approx 0.6263832$, show that $0.5763 < \gamma < 0.5777$.
:::

::: exercise exr:tech-central-binomial {level=3}
Let $W_n$ be the integrals of @eq:tech-wallis-integrals.

1. Show that $n \, W_n W_{n-1} = \frac\pi2$ for each $n \ge 1$.
2. Show that $W_{2n} = \frac\pi2 \binom{2n}{n} 4^{-n}$.
3. Use $W_{2n+1} \le W_{2n} \le W_{2n-1}$ to show that
$$ \frac{4^n}{\sqrt{\pi (n + \frac12)}} \le \binom{2n}{n} \le \frac{4^n}{\sqrt{\pi n}} . $$
4. Check the bounds for $n = 10$, where $\binom{20}{10} = 184756$.
:::

::: exercise exr:tech-dirichlet-test {level=3}
Let $f$ be continuous on $[a, \infty)$, and let $F(x) = \int_a^x f$ be bounded, with $|F| \le M$. Let $g$ have a continuous derivative on $[a, \infty)$, decrease, and tend to 0.

1. Integrate by parts and show that $\int_a^\infty f g$ converges. Use $|F g'| \le -M g'$ and @prop:improper-comparison.
2. Deduce that $\int_1^\infty \frac{\sin x}{x^p} \, dx$ converges for each $p > 0$.
3. For which $p > 0$ does it converge absolutely?
:::

::: exercise exr:tech-stirling-bounds {level=4 source=stirling1730}
Let $a_k = (k + \tfrac12) \ln(1 + \tfrac1k) - 1$, as in the proof of @thm:stirling.

1. Show that the ratio $r_n = \frac{n!}{\sqrt{2\pi n} \, (n/e)^n}$ is $e^{\sum_{k \ge n} a_k}$.
2. Show that $a_k \le \frac{1}{12 k (k + 1)}$.
3. Deduce that $1 \le r_n \le e^{1/(12n)}$ for each $n \ge 1$.
4. Compute $\sqrt{100\pi} \, (50/e)^{50}$ and $e^{1/600}$ times it, and compare them with $50! \approx 3.0414 \times 10^{64}$. Which bound is closer?
:::

## Talk about it

- The table of @sec:tech-table has a reason in each row, and @sec:tech-table ends with integrals that have no antiderivative in closed form. Discuss with a partner what "closed form" means, and why $\ln$ and $\arctan$ count as closed forms but $\int_0^x e^{-t^2} \, dt$ does not.
- An improper integral is a limit of integrals, and an infinite series is a limit of sums. Make a list of the results of this chapter that have a twin in Chapter 4, and explain to a friend which ones fail for integrals.
- The integral test compares a sum with an integral in both directions. Discuss why the proof needs $f$ to decrease, and find a function $f \ge 0$ for which $\sum f(k)$ converges but $\int_1^\infty f$ diverges.
- In the proof of @thm:stirling, the constant $\sqrt{2\pi}$ comes from Wallis's product, which comes from integrals of $\sin^n$. Discuss why a question about factorials leads to the number $\pi$.
- A small project: write a program that prints $n!$, Stirling's estimate and their ratio for $n = 1, \dots, 170$. What goes wrong after $n = 170$ in 64-bit floats, and how do logarithms fix it?
