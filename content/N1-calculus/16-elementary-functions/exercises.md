---
title: Exercises
---

::: exercise exr:elem-derivatives {level=1}
Find the derivatives, and say on which set each formula holds.

1. $e^{\sin x}$.
2. $\ln(\cos x)$.
3. $2^x$ and $x^{\sqrt 2}$.
4. $\arctan(e^x)$.
5. $x \ln x - x$.
:::

::: exercise exr:elem-series-values {level=1}
1. Compute $\exp(0.1)$ from the terms up to $x^3/3!$, and bound the error with the tail of the series.
2. Compute $\cos(0.5)$ from the terms up to $x^4/4!$, and bound the error with the next term, by @thm:alternating-series-test.
3. Compute $\sinh(0.2)$ from two terms of its series.
:::

::: exercise exr:elem-log-rules {level=1}
1. Simplify $\ln 8 / \ln 2$ and $e^{3 \ln 2 - \ln 4}$.
2. Solve $3^x = 7 \cdot 2^x$.
3. Solve $\ln x + \ln(x - 1) = \ln 6$ for $x > 1$.
4. Which is larger, $2^{100}$ or $10^{30}$? Use $\log_{10} 2 = 0.30103$.
:::

::: exercise exr:elem-limits {level=1}
Find each limit, with a reason from the chapter.

1. $\dfrac{e^x - 1}{x}$ as $x \to 0$.
2. $\dfrac{\ln(1 + x)}{x}$ as $x \to 0$.
3. $x \ln x$ as $x \to 0$ from the right.
4. $n^{1/n}$ as $n \to \infty$.
5. $\dfrac{x^{100}}{1.01^x}$ as $x \to \infty$.
:::

::: exercise exr:elem-special-values {level=1}
Use only the identities of @sec:elem-sin-cos to @sec:elem-irrational.

1. Find $\sin(\pi/3)$ and $\cos(\pi/3)$ from $\sin(\pi/6) = 1/2$.
2. Find $\sin(3\pi/4)$, $\cos(-2\pi/3)$ and $\tan(5\pi/6)$.
3. Find $\arctan \sqrt 3$ and $\arctan(-1)$.
:::

::: exercise exr:elem-exp-inequalities {level=2}
1. @prop:elem-exp-positive gives $e^x \ge 1 + x$. Prove that $e^x > 1 + x$ for all $x \ne 0$: apply @prop:derivative-sign-monotone to $e^x - 1 - x$ on $[0, \infty)$ and on $(-\infty, 0]$.
2. Deduce that $\ln(1 + x) < x$ and $\ln(1 + x) > x/(1 + x)$ for all $x > -1$ with $x \ne 0$.
3. Deduce that $(1 + 1/n)^n < e < (1 + 1/n)^{n+1}$ for $n \ge 1$.
:::

::: exercise exr:elem-double-angle {level=2}
1. Prove $\cos 3x = 4 \cos^3 x - 3 \cos x$ and $\sin^2 x = (1 - \cos 2x)/2$.
2. Prove $\tan 2x = 2 \tan x / (1 - \tan^2 x)$ where both sides are defined.
3. Find $\int_0^\pi \sin^2 x \, dx$ with part 1.
:::

::: exercise exr:elem-arcsin {level=2}
1. Prove that $\sin$ is strictly increasing on $[-\pi/2, \pi/2]$, with image $[-1, 1]$.
2. Let $\arcsin : [-1, 1] \to [-\pi/2, \pi/2]$ be its inverse. Prove that $\arcsin' y = 1/\sqrt{1 - y^2}$ for $-1 < y < 1$.
3. Explain why the formula fails at $y = \pm 1$.
:::

::: exercise exr:elem-exp-unique {level=2}
1. Let $f$ be differentiable on $\mathbb{R}$ with $f' = f$ and $f(0) = 1$. Prove that $f = \exp$. Differentiate $f(x) e^{-x}$.
2. Let $f' = c f$ for a constant $c$. Prove that $f(x) = f(0) e^{cx}$.
3. Prove in the same way that a function with $f'' = -f$, $f(0) = 0$ and $f'(0) = 1$ is $\sin$. Differentiate $(f - \sin)^2 + (f' - \cos)^2$.
:::

::: exercise exr:elem-ln2-series {level=2 compute=true}
1. Let $L(t) = \ln \dfrac{1 + t}{1 - t}$ for $|t| < 1$. Prove that $L'(t) = \dfrac{2}{1 - t^2}$, and deduce with @thm:power-series-differentiable that $L(t) = 2\big(t + t^3/3 + t^5/5 + \cdots\big)$.
2. With $t = 1/3$, show that $\ln 2 = 2 \sum_{k \ge 0} \dfrac{1}{(2k + 1)\, 3^{2k+1}}$. Bound the tail after $n$ terms by a geometric series.
3. Compute the partial sums for $n = 1, 2, 3, 5, 10$ with a program, and compare them with $\ln 2 = 0.693147180559945$. How many terms give an error below $10^{-15}$?
4. Which $t$ gives $\ln m$, and how large can $|t|$ be for $m \in [1/\sqrt2, \sqrt2)$, as in the function `Log` of @sec:elem-powers?
:::

::: exercise exr:elem-hyperbolic {level=2}
1. Prove $\cosh 2x = \cosh^2 x + \sinh^2 x$ and $\sinh 2x = 2 \sinh x \cosh x$.
2. Let $\tanh x = \sinh x / \cosh x$. Prove that $\tanh$ is a strictly increasing bijection of $\mathbb{R}$ onto $(-1, 1)$, and that its inverse is $\operatorname{artanh} y = \tfrac12 \ln \dfrac{1 + y}{1 - y}$.
3. Compare part 2 with the function $L$ of @exr:elem-ln2-series.
:::

::: exercise exr:elem-tan-addition {level=2}
1. Prove $\tan(x + y) = \dfrac{\tan x + \tan y}{1 - \tan x \tan y}$ where all terms are defined.
2. Deduce $\arctan \tfrac12 + \arctan \tfrac13 = \pi/4$. Check first that the sum lies in $(0, \pi/2)$.
3. Prove Machin's formula $4 \arctan \tfrac15 - \arctan \tfrac1{239} = \pi/4$. Compute $\tan(2 \arctan \tfrac15) = \tfrac5{12}$ and $\tan(4 \arctan \tfrac15) = \tfrac{120}{119}$ first.
:::

::: exercise exr:elem-addition-series {level=3}
Prove the addition formula $\sin(x + y) = \sin x \cos y + \cos x \sin y$ straight from the series, as @thm:exp-add does for $\exp$. Write the right side as a sum of two Cauchy products, collect the terms of degree $2n + 1$, and use the binomial theorem.
:::

::: exercise exr:elem-log-integral-route {level=3}
Walk the other route of @rem:elem-two-routes. Define $L(x) = \int_1^x dt/t$ for $x > 0$, and use no series.

1. Prove that $L(xy) = L(x) + L(y)$. Fix $y$ and differentiate $L(xy)$ in $x$.
2. Prove that $L$ is strictly increasing, that $L(2^n) = n L(2)$, and that the image of $L$ is $\mathbb{R}$.
3. Let $E$ be the inverse of $L$. Prove that $E' = E$ and $E(0) = 1$, and deduce from @exr:elem-exp-unique that $E = \exp$.
:::

::: exercise exr:elem-functional-equation {level=3}
Let $f : \mathbb{R} \to \mathbb{R}$ be continuous, not identically 0, with $f(x + y) = f(x) f(y)$ for all $x$ and $y$.

1. Prove that $f(x) > 0$ for all $x$ and that $f(0) = 1$.
2. Let $a = f(1)$. Prove that $f(r) = a^r$ for each rational $r$.
3. Deduce that $f(x) = a^x$ for all real $x$.
4. Find all continuous $g : (0, \infty) \to \mathbb{R}$ with $g(xy) = g(x) + g(y)$.
:::

::: exercise exr:elem-e-bounds {level=3}
1. From @exr:elem-exp-inequalities, prove that $0 < e - (1 + 1/n)^n < e/n$.
2. Prove the sharper statement $n\big(e - (1 + 1/n)^n\big) \to e/2$. Use $\ln(1 + x) = x - x^2/2 + R(x)$ with $|R(x)| \le |x|^3$ for $|x| \le \tfrac12$.
3. Compare: how many terms of $\sum 1/k!$, and how large an $n$ in $(1 + 1/n)^n$, give an error below $10^{-6}$ for $e$?
:::

::: exercise exr:elem-pi-three {level=3}
Let $s_n = n \sin(\pi/n)$ and $t_n = n \tan(\pi/n)$ for $n \ge 3$.

1. Prove $t_{2n} = \dfrac{2 s_n t_n}{s_n + t_n}$ and $s_{2n} = \sqrt{s_n t_{2n}}$. Use $\tan(x/2) = \sin x / (1 + \cos x)$.
2. Start from $s_6 = 3$ and $t_6 = 2\sqrt3$, and compute $s_{12}, t_{12}, s_{24}, t_{24}$ with these two rules. Compare with the table of @sec:elem-irrational.
3. Prove that $t_{2n} - s_{2n} < (t_n - s_n)/2$, so that the method converges.
:::

::: exercise exr:elem-float-cos-tan {level=3 compute=true}
1. Write a function `Cos` in the style of `Sin` of @sec:elem-pi, with the same reduction and the same series, and test it against `math.Cos` on $[-10^5, 10^5]$. Which case of the `switch` changes?
2. In `float64`, the nearest number to $\pi/2$ is `math.Pi/2` $= 1.5707963267948966$, and it differs from $\pi/2$ by about $6.12 \times 10^{-17}$. Predict $\tan$ of this number with $\tan(\pi/2 - h) = 1/\tan h \approx 1/h$, and compare with `math.Tan(math.Pi/2)`.
3. Explain why `math.Cos(math.Pi/2)` is not 0, and find its value from part 2.
:::

::: exercise exr:elem-pi-squared {level=4 source=aigner2018}
Prove that $\pi^2$ is irrational. Suppose $\pi^2 = a/b$, take $f(x) = x^n (1 - x)^n / n!$, and study
$$ G(x) = b^n \big(\pi^{2n} f(x) - \pi^{2n-2} f''(x) + \pi^{2n-4} f^{(4)}(x) - \cdots + (-1)^n f^{(2n)}(x)\big) . $$
Show that $G(0)$ and $G(1)$ are integers, that $\big(G'(x) \sin \pi x - \pi G(x) \cos \pi x\big)' = \pi^2 a^n f(x) \sin \pi x$, and that $\pi a^n \int_0^1 f(x) \sin \pi x \, dx$ is an integer strictly between 0 and 1 for large $n$.
:::

## Talk about it

- School defines $\sin$ with triangles and this chapter defines it with a series. Discuss with a partner which facts each definition makes easy, and which facts each one must work hard for. Where does the triangle definition use a notion that we have not defined?
- The number $\pi$ here is twice the first zero of a series. Discuss why this is the same number as the ratio of the length of a circle to its diameter, and what is still missing to prove it.
- Explain to a friend, with @fig:elem-exp-partial-sums, why the series of $\exp$ converges for each $x$, and why the computer still reduces $x$ to a small $r$ before it sums the series.
- A small project: write a program that computes $\pi$ with the series of Leibniz, with the polygons of Archimedes as in @exr:elem-pi-three, and with Machin's formula. For each method, print the number of correct digits after 10, 100 and 1000 steps, and draw the three curves on one plot.
