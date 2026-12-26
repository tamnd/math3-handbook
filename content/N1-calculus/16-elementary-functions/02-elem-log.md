---
title: The logarithm
---

The equation $e^x = 2$ has a solution: $\exp$ is continuous, $\exp 0 = 1 < 2 < e = \exp 1$, and @thm:intermediate-value gives an $x \in (0, 1)$. Since $\exp$ is strictly increasing, there is only one. Its value is $x = 0.693147\dots$, and we call it $\ln 2$. This section makes the solution of $e^x = y$ a function of $y$.

::: definition def:log (The natural logarithm)
The **natural logarithm** $\ln : (0, \infty) \to \mathbb{R}$ is the inverse of $\exp$: for $y > 0$, $\ln y$ is the unique real $x$ with $\exp x = y$. So
$$ \exp(\ln y) = y \quad\text{for } y > 0, \qquad \ln(\exp x) = x \quad\text{for all real } x . $$ {#eq:elem-log-inverse}
:::

::: lean def:log
:::

The definition is sound. $\exp$ is strictly increasing (@prop:elem-exp-positive), so it is injective, and its image is $(0, \infty)$ (@prop:elem-exp-image). So each $y > 0$ is $\exp x$ for exactly one $x$. By @thm:continuous-inverse, $\ln$ is continuous and strictly increasing on $(0, \infty)$. Its graph is the mirror image of the graph of $\exp$ in the line $y = x$, as @fig:elem-exp-log shows. Since $\exp 0 = 1$ and $\exp 1 = e$, we get $\ln 1 = 0$ and $\ln e = 1$.

Many books write $\log$ for $\ln$. In this book $\ln$ is the natural logarithm, and a logarithm to another base carries the base, as $\log_{10}$.

## The rules

The rules of the logarithm are the rules of $\exp$, read backwards.

::: proposition prop:log-rules (Rules of the logarithm)
For $x, y > 0$ and every integer $n$:

1. $\ln(xy) = \ln x + \ln y$;
2. $\ln(1/x) = -\ln x$ and $\ln(x/y) = \ln x - \ln y$;
3. $\ln(x^n) = n \ln x$;
4. $\ln x \le x - 1$, with equality only at $x = 1$.
:::

::: proof
1. Let $a = \ln x$ and $b = \ln y$. By @thm:exp-add, $\exp(a + b) = \exp a \exp b = xy$. So $a + b$ is the number whose exponential is $xy$, that is $\ln(xy)$.
2. By part 1, $\ln x + \ln(1/x) = \ln 1 = 0$. Then $\ln(x/y) = \ln x + \ln(1/y) = \ln x - \ln y$.
3. By part 4 of @prop:elem-exp-positive, $\exp(n \ln x) = (\exp \ln x)^n = x^n$.
4. Put $t = \ln x$ in $\exp t \ge 1 + t$: $x \ge 1 + \ln x$. Equality $\exp t = 1 + t$ holds only for $t = 0$: for $t > 0$ the term $t^2/2$ makes $\exp t$ larger, and for $t < 0$ the proof of @prop:elem-exp-positive gives a positive remainder.
:::

::: lean prop:log-rules
:::

Part 1 is the reason logarithms were invented: a table of logarithms turns a product into a sum. For example $\ln 6 = \ln 2 + \ln 3 = 0.693147 + 1.098612 = 1.791759$.

## The derivative

::: theorem thm:elem-log-derivative (The derivative of ln)
$\ln$ is differentiable on $(0, \infty)$, and
$$ \ln' x = \frac{1}{x} . $$ {#eq:elem-log-derivative}
:::

::: proof
$\exp$ is differentiable and strictly increasing, with $\exp' = \exp > 0$ everywhere. By @thm:inverse-derivative, the inverse $\ln$ is differentiable at each $y = \exp x$, with
$$ \ln' y = \frac{1}{\exp'(x)} = \frac{1}{\exp x} = \frac{1}{y} . $$
:::

::: lean thm:elem-log-derivative
:::

With the chain rule (@thm:chain-rule) we get, for a differentiable $f$ with $f > 0$,
$$ (\ln f)' = \frac{f'}{f} . $$ {#eq:elem-log-diff}
For example $(\ln(1 + x^2))' = 2x/(1 + x^2)$. The quotient $f'/f$ is the *relative* rate of change of $f$. For $f = \exp$ it is 1 everywhere: the exponential function grows by the same fraction of itself in each unit of $x$.

## The logarithm as an area

Chapter 11 met the function $L(x) = \int_1^x dt/t$ for $x > 0$, and saw that it has the rules of a logarithm. Now we show that it is our $\ln$.

::: proposition prop:elem-log-integral (The logarithm as an integral)
For every $x > 0$,
$$ \ln x = \int_1^x \frac{dt}{t} . $$ {#eq:elem-log-integral}
:::

::: proof
The function $1/t$ is continuous on $(0, \infty)$. By @thm:ftc-first, $L(x) = \int_1^x dt/t$ is differentiable with $L'(x) = 1/x$. By @thm:elem-log-derivative, $\ln' x = 1/x$ as well. So $(L - \ln)' = 0$ on the interval $(0, \infty)$, and by @prop:zero-derivative-constant, $L - \ln$ is a constant. At $x = 1$ both are 0, so the constant is 0.
:::

::: lean prop:elem-log-integral
:::

So $\ln 2$ is the area under the hyperbola $y = 1/t$ between $t = 1$ and $t = 2$, as in @fig:elem-log-area. The rule $\ln 3 = \ln 2 + \ln \tfrac32$ says that the area from 1 to 3 is the area from 1 to 2 plus the area from 2 to 3. That the area from 2 to 3 equals the area from 1 to $\tfrac32$ is a fact about the hyperbola: the substitution $t = 2s$ (@thm:substitution) turns one into the other.

::: figure fig:elem-log-area {fig=n1-log-area width=0.8}
The area under $y = 1/t$ from $t = 1$ to $t = 2$ is $\ln 2 = 0.693147$ (dark), and from $t = 2$ to $t = 3$ it is $\ln \tfrac32 = 0.405465$ (light). Together they make $\ln 3 = 1.098612$.
:::

::: remark rem:elem-two-routes (Two routes to the same functions)
Many books go the other way. They define $\ln x$ by @eq:elem-log-integral, prove its rules from the integral, and define $\exp$ as the inverse of $\ln$. Both routes give the same two functions, by @prop:elem-log-integral; @exr:elem-log-integral-route asks you to walk the second route. The series route needs no integral, and the same method gives $\sin$ and $\cos$ in Section 5. The integral route needs no series, but it does not lead to the sine so directly.
:::

The logarithm grows without bound, but slowly. Since $\ln(2^n) = n \ln 2$, it reaches 100 only at $x = e^{100} \approx 2.7 \times 10^{43}$. @fig:elem-log-area also shows why it is unbounded: the area under $1/t$ from $2^{k}$ to $2^{k+1}$ is $\ln 2$ for every $k$, by the substitution $t = 2^k s$, and these pieces add up without limit.

::: check chk:elem-log
1. Simplify $\ln(e^3 \sqrt e)$ and $\exp(2 \ln 3)$.
2. Find the derivative of $\ln(\ln x)$ for $x > 1$.
3. Solve $e^{2x} - 3 e^x + 2 = 0$. (Put $u = e^x$.)
:::
