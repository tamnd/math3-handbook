---
title: Exercises
---

::: exercise exr:mvt-extrema-practice {level=1}
Find the largest and the smallest value of each function on the given interval, and the points where they occur.

1. $x^3 - 6x^2 + 9x$ on $[0, 4]$.
2. $x + 4/x$ on $[1, 4]$.
3. $x\sqrt{1 - x^2}$ on $[-1, 1]$.
:::

::: exercise exr:mvt-rolle-practice {level=1}
For each function, check the hypotheses of the mean value theorem on the interval, and find all points $c$ that it gives.

1. $x^2 - 4x + 3$ on $[1, 3]$.
2. $x^3 - x$ on $[0, 2]$.
3. $1/x$ on $[1, 3]$.
4. $|x|$ on $[-1, 2]$.
:::

::: exercise exr:mvt-bounds {level=1}
1. Prove that $|\sqrt x - \sqrt y| \le \tfrac12 |x - y|$ for all $x, y \ge 1$.
2. Prove that $3 + \tfrac1{48} < \sqrt[3]{28} < 3 + \tfrac1{27}$.
3. With $\sin' = \cos$ and $|\cos t| \le 1$ from Chapter 16, prove that $|\sin x - \sin y| \le |x - y|$ for all real $x$ and $y$.
:::

::: exercise exr:mvt-monotone-practice {level=1}
Find the intervals on which each function increases and those on which it decreases, and its local extrema.

1. $x^3 - 3x^2 - 9x + 1$.
2. $x^4 - 8x^2$.
3. $x/(x^2 + 4)$.
4. Prove that $x^5 + x^3 + x$ is strictly increasing on $\mathbb{R}$.
:::

::: exercise exr:mvt-lhopital-practice {level=1}
Compute the limits.

1. $\displaystyle\lim_{x \to 1} \frac{x^3 - 3x + 2}{x^2 - 2x + 1}$.
2. $\displaystyle\lim_{x \to 0} \frac{\sqrt{1 + x} - \sqrt{1 - x}}{x}$.
3. $\displaystyle\lim_{x \to 8} \frac{\sqrt[3]{x} - 2}{x - 8}$.
4. $\displaystyle\lim_{x \to 0} \frac{\sin 3x}{\sin 5x}$, with the derivatives of Chapter 16.
:::

::: exercise exr:mvt-poly-roots {level=2}
1. Prove by induction on $n$ that a polynomial of degree $n \ge 0$ that is not the zero polynomial has at most $n$ real roots. Use Rolle's theorem, not the division of polynomials.
2. Prove that for each real $c$ the equation $x^4 + 4x + c = 0$ has at most two real roots.
:::

::: exercise exr:mvt-exp-unique {level=2}
Let $f$ be differentiable on $\mathbb{R}$ with $f' = f$ and $f(0) = 0$.

1. Let $M$ be the largest value of $|f|$ on $[0, \tfrac12]$. Use the mean value theorem to prove that $|f(x)| \le M/2$ for $x \in [0, \tfrac12]$, and conclude that $f = 0$ on $[0, \tfrac12]$.
2. Prove that $f = 0$ on $\mathbb{R}$.
3. Deduce that two functions with $f' = f$ on $\mathbb{R}$ and the same value at 0 are equal. Chapter 16 uses this for the exponential function.
:::

::: exercise exr:mvt-inequalities {level=2}
1. Prove that $1 + \tfrac x2 - \tfrac{x^2}8 \le \sqrt{1 + x} \le 1 + \tfrac x2$ for all $x \ge 0$.
2. Prove that $\dfrac{b - a}{2\sqrt b} < \sqrt b - \sqrt a < \dfrac{b - a}{2\sqrt a}$ for $0 < a < b$.
3. Prove that $(1 + x)^r \ge 1 + rx$ for $x > -1$ and each rational $r \ge 1$.
:::

::: exercise exr:mvt-cauchy-practice {level=2}
Let $f(x) = x^3$ and $g(x) = x^2$ on $[1, 2]$.

1. Find the point $c$ of Cauchy's mean value theorem.
2. Find the points $c_1$ and $c_2$ that the mean value theorem gives for $f$ and for $g$ separately. Show that dividing the two equations gives $\big(f(2) - f(1)\big)/\big(g(2) - g(1)\big) = f'(c_1)/g'(c_2)$ with $c_1 \ne c_2$, which is weaker than Cauchy's theorem.
:::

::: exercise exr:mvt-convex-practice {level=2}
1. Find the intervals on which $x^4 - 6x^2$ is convex and those on which it is concave, and its inflection points. Do the same for $1/(1 + x^2)$.
2. Let $f$ and $g$ be convex on $I$. Prove that $f + g$ and $\max(f, g)$ are convex on $I$.
3. Let $f$ be convex on $I$ with a local minimum at $c$. Prove that $f$ has its minimum on $I$ at $c$.
:::

::: exercise exr:mvt-cancellation {level=2 compute=true}
By @ex:mvt-lhopital, $q(x) = \big(\sqrt{1 + x} - 1 - x/2\big)/x^2$ tends to $-\tfrac18$ as $x \to 0$.

1. Compute $q(10^{-k})$ for $k = 1, \dots, 10$ in floating point numbers of double precision, as in Python or Go. For which $k$ does the result stop approaching $-0.125$?
2. Explain the error. The computed $\sqrt{1 + x}$ has a relative error of about $10^{-16}$.
3. Prove that $q(x) = -1/\big(2(1 + \sqrt{1 + x})^2\big)$ for $x > -1$, $x \ne 0$, and compute $q(10^{-k})$ with this formula.
:::

::: exercise exr:mvt-positive-at-point {level=3}
Let $f(x) = x + 2x^2 \sin(1/x)$ for $x \ne 0$ and $f(0) = 0$. Use the derivatives of $\sin$ and $\cos$ from Chapter 16.

1. Prove that $f'(0) = 1$.
2. Prove that each interval $(-\delta, \delta)$ contains points where $f' < 0$, and deduce that $f$ is not increasing on any interval that contains 0.
:::

::: exercise exr:mvt-darboux-monotone {level=3}
1. Let $f$ be differentiable on an interval $I$ with $f'(x) \ne 0$ for all $x \in I$. Prove that $f$ is strictly monotone on $I$.
2. Let $f$ be differentiable on an interval $I$, and let $f'$ take only the values 0 and 1. Prove that $f(x) = c$ or $f(x) = x + c$ on $I$ for a constant $c$.
:::

::: exercise exr:mvt-jensen-amgm {level=3}
Use the function $\ln$ of Chapter 16, with $\ln(xy) = \ln x + \ln y$, $\ln'' (x) = -1/x^2$, and $\ln$ strictly increasing on $(0, \infty)$.

1. Prove that $\ln$ is concave, and deduce from @prop:jensen-finite that $\sqrt[n]{x_1 x_2 \cdots x_n} \le (x_1 + x_2 + \dots + x_n)/n$ for positive $x_1, \dots, x_n$.
2. Prove that equality holds only when all $x_i$ are equal. Use that $\ln$ is strictly concave.
:::

::: exercise exr:mvt-lhopital-infinity {level=3}
Let $f$ and $g$ be differentiable on $(a, b)$, with $g'(x) \ne 0$ for all $x \in (a, b)$. Let $|g(x)| \to \infty$ as $x \to a^+$, and let $f'(x)/g'(x) \to L$, a real number.

1. Prove that $f(x)/g(x) \to L$ as $x \to a^+$.
2. With $\ln' (x) = 1/x$ from Chapter 16, prove that $x^r \ln x \to 0$ as $x \to 0^+$, for each rational $r > 0$.
:::

::: exercise exr:mvt-contraction {level=3}
Let $f$ be differentiable on $\mathbb{R}$, with $|f'(x)| \le q$ for all $x$, for a number $q < 1$.

1. Prove that $f$ has at most one fixed point.
2. Let $x_0 \in \mathbb{R}$ and $x_{n+1} = f(x_n)$. Prove that $|x_{n+1} - x_n| \le q^n |x_1 - x_0|$, that $(x_n)$ is a Cauchy sequence, and that its limit is a fixed point of $f$.
3. Apply this to $f(x) = 1/(2 + x^2)$ with $x_0 = 0$, and compute $x_1, \dots, x_4$.
:::

::: exercise exr:mvt-convex-continuous {level=3}
Let $f$ be convex on an open interval $I$, and let $c \in I$.

1. Prove that the slope $s(c, x)$ decreases as $x$ decreases to $c$, and that it is bounded below. Deduce that the right derivative $f'_+(c)$ exists. Do the same for $f'_-(c)$, and prove $f'_-(c) \le f'_+(c)$.
2. Deduce that $f$ is continuous on $I$.
3. Give a convex function on $[0, 1]$ that is not continuous at 1.
:::

::: exercise exr:mvt-landau {level=4 source=landau1913}
1. Let $f$ be twice differentiable on $\mathbb{R}$, with $f'' \ge 0$, and let $f$ be bounded. Prove that $f$ is constant.
2. Let $f$ be twice differentiable on $(0, \infty)$, with $|f(x)| \le M_0$ and $|f''(x)| \le M_2$ for all $x > 0$. Let $x > 0$ and $h > 0$. Apply Cauchy's mean value theorem to $\varphi(t) = f(x + t) - f(x) - t f'(x)$ and $\psi(t) = t^2$ on $[0, 2h]$ to prove that $f(x + 2h) = f(x) + 2h f'(x) + 2h^2 f''(\xi)$ for some $\xi \in (x, x + 2h)$.
3. Deduce that $|f'(x)| \le M_0/h + h M_2$ for all $h > 0$, and that $|f'(x)|^2 \le 4 M_0 M_2$. This is the inequality of Landau of 1913.
:::
