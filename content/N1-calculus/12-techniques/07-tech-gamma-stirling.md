---
title: The gamma function, Wallis's product and Stirling's formula
---

The factorial $n! = 1 \cdot 2 \cdots n$ is defined for integers. Is there a natural value for $(\tfrac12)!$? Euler answered with an improper integral. The same circle of ideas gives two classical formulas for $\pi$ and for $n!$.

## The gamma function

::: definition def:gamma-function (Gamma function)
For a real $x > 0$, the **gamma function** is
$$ \Gamma(x) = \int_0^\infty t^{x-1} e^{-t} \, dt . $$ {#eq:tech-gamma}
:::

The integral is improper at both ends when $x < 1$, and at $\infty$ for each $x$. It converges for each $x > 0$. We split it at 1, as in @def:improper-converges. On $(0, 1]$, $0 < t^{x-1} e^{-t} \le t^{x-1}$, and $\int_0^1 t^{x-1} \, dt$ converges for $x > 0$ by part 2 of @ex:tech-power-integrals with $p = 1 - x < 1$. On $[1, \infty)$, take an integer $n \ge x + 1$. Then $t^{x+1} \le t^n$ for $t \ge 1$, and $t^n e^{-t} \to 0$ as $t \to \infty$ by @prop:exp-dominates-polynomials. So there is a $t_0$ with $t^{x+1} e^{-t} \le 1$ for $t \ge t_0$, that is $t^{x-1} e^{-t} \le t^{-2}$. The integral over $[t_0, \infty)$ converges by comparison with $t^{-2}$, and the integral over $[1, t_0]$ is an ordinary integral of a continuous function.

::: proposition prop:gamma-factorial (The gamma function extends the factorial)
$\Gamma(1) = 1$, and $\Gamma(n + 1) = n \, \Gamma(n)$ for each integer $n \ge 1$. So $\Gamma(n + 1) = n!$ for each integer $n \ge 0$.
:::

::: proof
$\Gamma(1) = \int_0^\infty e^{-t} \, dt = 1$ by @ex:tech-exponential-tail. Let $n \ge 1$. For $n \ge 1$ the integrand $t^n e^{-t}$ is continuous on $[0, \infty)$, so the integral is improper at $\infty$ only. Integrate by parts on $[0, b]$, with $f(t) = t^n$ and $g(t) = -e^{-t}$:
$$ \int_0^b t^n e^{-t} \, dt = \big[ -t^n e^{-t} \big]_0^b + n \int_0^b t^{n-1} e^{-t} \, dt = -b^n e^{-b} + n \int_0^b t^{n-1} e^{-t} \, dt . $$
As $b \to \infty$, $b^n e^{-b} \to 0$ by @prop:exp-dominates-polynomials, and the integrals tend to $\Gamma(n + 1)$ and to $\Gamma(n)$. For $n = 1$ the last integral is $\int_0^b e^{-t} \, dt$, and the limit is again $\Gamma(1)$. So $\Gamma(n + 1) = n \, \Gamma(n)$, and induction from $\Gamma(1) = 1 = 0!$ gives $\Gamma(n + 1) = n!$.
:::

::: lean prop:gamma-factorial
:::

The same integration by parts on $[c, b]$ gives $\Gamma(x + 1) = x \, \Gamma(x)$ for each real $x > 0$ (@exr:tech-gamma-recursion). @fig:tech-gamma shows the graph through the factorials.

::: figure fig:tech-gamma {fig=n1-gamma width=0.9}
The gamma function on $(0, 4.2]$. It passes through the points $(n, (n - 1)!)$: $(1, 1)$, $(2, 1)$, $(3, 2)$ and $(4, 6)$, and it grows fast after that, with $\Gamma(5) = 24$. Its least value on $(0, \infty)$ is about $0.8856$, near $x \approx 1.4616$. At $x = \tfrac12$ it takes the value $\sqrt \pi \approx 1.7725$, and $\Gamma(x) \to \infty$ as $x \to 0^+$.
:::

::: example ex:tech-gamma-half (The value at one half)
In $\Gamma(\tfrac12) = \int_0^\infty t^{-1/2} e^{-t} \, dt$, substitute $t = u^2$ on $[c, b]$ with $0 < c < b$ (@thm:substitution with $g(u) = u^2$, $g'(u) = 2u$):
$$ \int_{c}^{b} t^{-1/2} e^{-t} \, dt = \int_{\sqrt c}^{\sqrt b} \frac{1}{u} e^{-u^2} \cdot 2u \, du = 2 \int_{\sqrt c}^{\sqrt b} e^{-u^2} \, du . $$
As $c \to 0^+$ and $b \to \infty$, the right side tends to $2 \cdot \frac{\sqrt \pi}{2}$ by @thm:gaussian-integral. So $\Gamma(\tfrac12) = \sqrt \pi$, and with the recursion, $(\tfrac12)! = \Gamma(\tfrac32) = \tfrac12 \sqrt \pi \approx 0.8862$.
:::

## Wallis's product

For $n \ge 0$ let
$$ W_n = \int_0^{\pi/2} \sin^n x \, dx . $$
Then $W_0 = \pi/2$ and $W_1 = [-\cos x]_0^{\pi/2} = 1$. For $n \ge 2$, integrate $\sin^{n-1} x \cdot \sin x$ by parts, with $g = -\cos$:
$$ W_n = \big[ -\sin^{n-1} x \cos x \big]_0^{\pi/2} + (n - 1) \int_0^{\pi/2} \sin^{n-2} x \cos^2 x \, dx = (n - 1)(W_{n-2} - W_n) , $$
since $\cos^2 = 1 - \sin^2$ and the boundary term is 0. So $n W_n = (n - 1) W_{n-2}$, and
$$ W_{2n} = \frac\pi2 \cdot \frac{1 \cdot 3 \cdots (2n - 1)}{2 \cdot 4 \cdots (2n)} , \qquad W_{2n+1} = \frac{2 \cdot 4 \cdots (2n)}{3 \cdot 5 \cdots (2n + 1)} . $$ {#eq:tech-wallis-integrals}
The odd ones are the integrals $I_n = \int_0^1 (1 - x^2)^n \, dx$ of @ex:ftc-parts-recursion. The substitution $x = \cos \theta$ shows $I_n = W_{2n+1}$, and the formula of @exr:ftc-wallis-integrals agrees. The number $\pi$ appears in the even ones only. Comparing the two kinds gives a product for $\pi$.

::: theorem thm:wallis-product (Wallis's product)
$$ \lim_{n \to \infty} \prod_{k=1}^{n} \frac{2k}{2k - 1} \cdot \frac{2k}{2k + 1} = \frac\pi2 , \qquad\text{that is}\qquad \frac21 \cdot \frac23 \cdot \frac43 \cdot \frac45 \cdot \frac65 \cdot \frac67 \cdots = \frac\pi2 . $$ {#eq:tech-wallis-product}
:::

::: proof
On $[0, \pi/2]$ we have $0 \le \sin x \le 1$, so $\sin^{n+1} x \le \sin^n x$, and $W_{n+1} \le W_n$ by the order property of @thm:integral-properties. Hence $W_{2n+1} \le W_{2n} \le W_{2n-1}$. We divide by $W_{2n+1} > 0$ and use $W_{2n-1}/W_{2n+1} = (2n + 1)/(2n)$:
$$ 1 \le \frac{W_{2n}}{W_{2n+1}} \le \frac{2n + 1}{2n} . $$
So $W_{2n}/W_{2n+1} \to 1$ by the squeeze theorem. By @eq:tech-wallis-integrals, $W_{2n}/W_{2n+1} = \frac\pi2 / P_n$, where $P_n$ is the product in @eq:tech-wallis-product up to $k = n$. Thus $P_n \to \pi/2$.
:::

The product converges slowly. The proof gives $P_n \le \frac\pi2 \le P_n \frac{2n + 1}{2n}$, so the error after $n$ factors is at most $P_n/(2n) < \frac{\pi}{4n}$. With $n = 10$, $P_{10} \approx 1.5339$ against $\pi/2 \approx 1.5708$, an error of about $0.037$.

## Stirling's formula

How large is $n!$? The logarithm turns the product into a sum, $\ln n! = \sum_{k=1}^n \ln k$, and @sec:tech-integral-test compares such sums with integrals. Here the comparison uses the trapezoids under the concave graph of $\ln$. @fig:tech-stirling-ratio shows the result.

::: theorem thm:stirling (Stirling's formula)
$$ \lim_{n \to \infty} \frac{n!}{\sqrt{2\pi n} \, (n/e)^n} = 1 . $$ {#eq:tech-stirling}
Moreover, the ratio decreases in $n$, so $n! \ge \sqrt{2\pi n} \, (n/e)^n$ for each $n \ge 1$.
:::

::: proof
Step 1: the trapezoids. The function $\ln$ is concave on $(0, \infty)$, since $\ln'' x = -1/x^2 < 0$ (@prop:convex-second-derivative). For $k \ge 1$ let
$$ a_k = \int_k^{k+1} \ln x \, dx - \frac{\ln k + \ln(k + 1)}{2} , $$
the area between the graph of $\ln$ and its chord over $[k, k + 1]$. A concave graph lies above its chords, so $a_k \ge 0$. It also lies below its tangent at $m = k + \tfrac12$, so $\ln x \le \ln m + (x - m)/m$ on $[k, k + 1]$ (part 3 of @prop:convex-second-derivative, applied to $-\ln$). The linear term has the integral 0 over $[k, k + 1]$, so
$$ a_k \le \ln\big( k + \tfrac12 \big) - \frac{\ln k + \ln(k + 1)}{2} = \frac12 \ln \Big( 1 + \frac{1}{4k(k + 1)} \Big) \le \frac{1}{8k(k + 1)} , $$
where the last step uses $\ln(1 + u) \le u$, which is $e^u \ge 1 + u$ (@prop:elem-exp-positive). Since $\sum_{k \ge 1} \frac{1}{k(k + 1)} = 1$ by telescoping, $\sum_{k \ge 1} a_k$ converges, with a sum $A \le \tfrac18$.

Step 2: the sum. The antiderivative $x \ln x - x$ of @sec:tech-table gives $\int_1^n \ln x \, dx = n \ln n - n + 1$. The trapezoids over $[1, n]$ add up to $\sum_{k=1}^{n-1} \frac{\ln k + \ln(k + 1)}{2} = \ln n! - \frac12 \ln n$. So
$$ \sum_{k=1}^{n-1} a_k = n \ln n - n + 1 - \ln n! + \frac12 \ln n . $$
Let $s_n = \dfrac{n! \, e^n}{n^{n + 1/2}}$. The last equation says $\ln s_n = 1 - \sum_{k=1}^{n-1} a_k$. So $(s_n)$ decreases, and $s_n \to C = e^{1 - A}$, with $C \ge e^{7/8} > 0$.

Step 3: the constant. By the definition of $s_n$, $n! = s_n \, n^{n + 1/2} e^{-n}$ and $(2n)! = s_{2n} (2n)^{2n + 1/2} e^{-2n}$. We put these into a quotient that Wallis's product controls:
$$ \frac{2^{2n} (n!)^2}{(2n)! \sqrt n} = \frac{2^{2n} s_n^2 \, n^{2n+1} e^{-2n}}{s_{2n} \, 2^{2n + 1/2} \, n^{2n + 1/2} e^{-2n} \sqrt n} = \frac{s_n^2}{\sqrt 2 \, s_{2n}} \to \frac{C}{\sqrt 2} . $$
On the other side, the product of @eq:tech-wallis-product is $P_n = \frac{2^{4n} (n!)^4}{((2n)!)^2 (2n + 1)}$. Check this by writing $\prod (2k)^2 = (2^n n!)^2$ and $\prod (2k - 1)(2k + 1) = \frac{(2n)! \, (2n + 1)!}{(2^n n!)^2}$. So
$$ \Big( \frac{2^{2n} (n!)^2}{(2n)! \sqrt n} \Big)^2 = P_n \cdot \frac{2n + 1}{n} \to \frac\pi2 \cdot 2 = \pi . $$
Hence $C^2/2 = \pi$, and $C = \sqrt{2\pi}$. Finally $\frac{n!}{\sqrt{2\pi n} (n/e)^n} = \frac{s_n}{\sqrt{2\pi}}$, which decreases to 1.
:::

::: figure fig:tech-stirling-ratio {fig=n1-stirling-ratio width=0.9}
The ratio $n! / \big( \sqrt{2\pi n} \, (n/e)^n \big)$ for $n = 1, \dots, 20$ (dots). It starts at $e/\sqrt{2\pi} \approx 1.0844$ and decreases to 1. The dashed curve is the upper bound $e^{1/(12n)}$ of @exr:tech-stirling-bounds. At $n = 10$ the ratio is about $1.00837$, so the formula is off by less than 1 percent.
:::

The formula has a relative error, not an absolute one. At $n = 10$, $10! = 3628800$, and $\sqrt{20\pi} (10/e)^{10} \approx 3598696$. The difference is about 30000, but it is less than 1 percent of $10!$. The relative error is close to $\frac{1}{12n}$, and @exr:tech-stirling-bounds proves the bound $e^{1/(12n)}$. Stirling's formula answers questions about the size of the binomial coefficients and of probabilities. For example, $\binom{2n}{n} \approx \frac{4^n}{\sqrt{\pi n}}$ (@exr:tech-central-binomial), so the chance of exactly $n$ heads in $2n$ tosses of a fair coin is about $1/\sqrt{\pi n}$.

::: check chk:tech-gamma-stirling
1. Compute $\Gamma(4)$ and $\int_0^\infty t^3 e^{-2t} \, dt$.
2. Compute $W_4$ and $W_5$ from @eq:tech-wallis-integrals.
3. Use Stirling's formula to estimate $20!$, and compare with $20! \approx 2.4329 \times 10^{18}$.
:::
