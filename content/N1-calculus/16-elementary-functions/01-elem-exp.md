---
title: The exponential function
---

At school $e^x$ is "the number $e$ multiplied by itself $x$ times". This makes sense for $x = 3$, and with roots for $x = \tfrac23$, but not for $x = \sqrt 2$. We start from the other end. We define a function by a series that converges for every real $x$, and we prove its rules from the series. Only then do we show that it agrees with $e^x$ where $e^x$ already has a meaning.

::: definition def:exp (The exponential function)
The **exponential function** $\exp : \mathbb{R} \to \mathbb{R}$ is
$$ \exp x = \sum_{n=0}^\infty \frac{x^n}{n!} = 1 + x + \frac{x^2}{2} + \frac{x^3}{6} + \frac{x^4}{24} + \cdots . $$ {#eq:elem-exp-series}
:::

::: lean def:exp
:::

The series converges absolutely for every $x$. For $x = 0$ it is $1 + 0 + 0 + \cdots = 1$. For $x \ne 0$, the terms $a_n = |x|^n/n!$ have the ratio $a_{n+1}/a_n = |x|/(n + 1) \to 0$, so $\sum a_n$ converges by @thm:ratio-test. So $\exp$ is defined on all of $\mathbb{R}$, and $\exp 0 = 1$.

The partial sums $P_n(x) = \sum_{k=0}^n x^k/k!$ are polynomials. @fig:elem-exp-partial-sums shows how they close in on $\exp$. Near 0 a few terms are enough. Far from 0 we need many, because the terms $|x|^k/k!$ first grow and only start to fall when $k > |x|$.

::: figure fig:elem-exp-partial-sums {fig=n1-exp-partial-sums width=1}
The partial sums $P_1, P_2, P_3$ and $P_6$ of the exponential series (black) and $\exp$ (colour) on $[-4, 3]$. Near 0 they all agree with $\exp$. $P_6$ is close to $\exp$ on most of the window, but at $x = -4$ it is $2.16$, while $\exp(-4) = 0.018$.
:::

## The addition rule

The main property of $\exp$ turns a sum into a product. Chapter 4 did the work in @ex:ser-cauchy-exp, with the Cauchy product.

::: theorem thm:exp-add (Addition rule)
For all real $x$ and $y$,
$$ \exp(x + y) = \exp x \cdot \exp y . $$ {#eq:elem-exp-add}
:::

::: proof
Both series converge absolutely, so by @thm:cauchy-product their product is the sum of the Cauchy product $\sum c_n$, with
$$ c_n = \sum_{k=0}^n \frac{x^k}{k!} \cdot \frac{y^{n-k}}{(n-k)!} = \frac{1}{n!} \sum_{k=0}^n \binom{n}{k} x^k y^{n-k} = \frac{(x + y)^n}{n!} , $$
by the binomial theorem. The sum of these $c_n$ is $\exp(x + y)$.
:::

::: lean thm:exp-add
:::

Many facts follow from @eq:elem-exp-add and nothing else.

::: proposition prop:elem-exp-positive (Sign and order)
1. $\exp x \cdot \exp(-x) = 1$, so $\exp x \ne 0$ and $\exp(-x) = 1/\exp x$.
2. $\exp x > 0$ for all $x$, and $\exp x \ge 1 + x$ for all $x$.
3. $\exp$ is strictly increasing on $\mathbb{R}$.
4. $\exp(n x) = (\exp x)^n$ for all integers $n$.
:::

::: proof
1. By @thm:exp-add, $\exp x \cdot \exp(-x) = \exp 0 = 1$.
2. For $x \ge 0$ all terms of the series are at least 0, so $\exp x \ge 1 + x \ge 1 > 0$. For $x < 0$, $\exp x = 1/\exp(-x) > 0$. For the inequality with $x < 0$: if $x \le -1$, then $1 + x \le 0 < \exp x$. If $-1 < x < 0$, the terms after $1 + x$ are $x^2/2 + x^3/6 + \cdots$, an alternating series whose terms decrease in absolute value. By @thm:alternating-series-test its sum lies between the partial sums $x^2/2$ and $x^2/2 + x^3/6 = \tfrac{x^2}{6}(3 + x) > 0$, so it is positive.
3. Let $h > 0$. Then $\exp h \ge 1 + h > 1$, so $\exp(x + h) = \exp x \cdot \exp h > \exp x$, since $\exp x > 0$.
4. For $n \ge 0$ this is induction on $n$ with @thm:exp-add. For $n < 0$ use part 1.
:::

::: lean prop:elem-exp-positive
:::

## The value at 1 is e

Chapter 3 defined Euler's number as $e = \lim (1 + 1/n)^n$ (@def:euler-number). The series gives the same number, and much faster.

::: proposition prop:elem-exp-one (exp 1 = e)
$$ \exp 1 = \sum_{k=0}^\infty \frac{1}{k!} = e . $$
:::

::: proof
Let $e_n = (1 + 1/n)^n$. The binomial theorem gives
$$ e_n = \sum_{k=0}^n \binom{n}{k} \frac{1}{n^k} = \sum_{k=0}^n \frac{1}{k!} \cdot \frac{n}{n} \cdot \frac{n - 1}{n} \cdots \frac{n - k + 1}{n} = \sum_{k=0}^n \frac{1}{k!} \Bigl(1 - \frac1n\Bigr) \cdots \Bigl(1 - \frac{k - 1}{n}\Bigr) . $$ {#eq:elem-en-binomial}
Each factor $1 - j/n$ lies in $[0, 1]$, so $e_n \le \sum_{k=0}^n 1/k! \le \exp 1$. In the limit, $e \le \exp 1$.

For the other direction fix $m$. For $n \ge m$, drop the terms with $k > m$ from @eq:elem-en-binomial; they are at least 0. So
$$ e_n \ge \sum_{k=0}^m \frac{1}{k!} \Bigl(1 - \frac1n\Bigr) \cdots \Bigl(1 - \frac{k - 1}{n}\Bigr) . $$
The right side is a finite sum, and each factor tends to 1 as $n \to \infty$. By @thm:limit-algebra, and since limits keep non-strict inequalities, $e \ge \sum_{k=0}^m 1/k!$. This holds for every $m$, so $e \ge \exp 1$.
:::

::: lean prop:elem-exp-one
:::

The partial sums of $\sum 1/k!$ approach $e$ fast. The sum up to $k = 5$ is $2.716667$, with error $1.6 \times 10^{-3}$; up to $k = 10$ it is $2.7182818011$, with error $2.7 \times 10^{-8}$; up to $k = 14$ the error is $8.2 \times 10^{-13}$. Compare $e_{1000} = 2.71692$, which has only two correct decimals.

Now $\exp$ agrees with the powers of $e$ that school defines. By part 4 of @prop:elem-exp-positive, $\exp n = e^n$ for each integer $n$. For a rational $p/q$ with $q \ge 1$, part 4 gives $(\exp(p/q))^q = \exp p = e^p$. So $\exp(p/q)$ is a positive number whose $q$-th power is $e^p$. By @thm:reals-nth-root there is only one such number, $e^{p/q}$. So
$$ \exp r = e^r \quad\text{for every rational } r . $$ {#eq:elem-exp-rational}
For irrational $x$ there is no older meaning of $e^x$, and we take $\exp x$ as its definition. From now on $e^x$ and $\exp x$ are two names for one function. Section 3 extends this to all bases.

## The derivative

::: theorem thm:exp-derivative (The derivative of exp)
$\exp$ is differentiable on $\mathbb{R}$, and $\exp' = \exp$.
:::

::: proof
First at 0. For $0 < |h| \le 1$,
$$ |\exp h - 1 - h| = \Bigl| \sum_{k=2}^\infty \frac{h^k}{k!} \Bigr| \le h^2 \sum_{k=2}^\infty \frac{|h|^{k-2}}{k!} \le h^2 \sum_{k=2}^\infty \frac{1}{k!} = h^2 (e - 2) < h^2 , $$ {#eq:elem-exp-near-zero}
by @prop:elem-exp-one and $e < 3$ from @eq:cpl-e-bounds. Divide by $|h|$: $|(\exp h - 1)/h - 1| < |h|$, so $(\exp h - 1)/h \to 1$ as $h \to 0$. At any $x$, @thm:exp-add gives
$$ \frac{\exp(x + h) - \exp x}{h} = \exp x \cdot \frac{\exp h - 1}{h} \to \exp x . $$
:::

::: lean thm:exp-derivative
:::

The same result follows from @thm:power-series-differentiable of Chapter 15, which differentiates a power series term by term: the derivative of $\sum x^n/n!$ is $\sum n x^{n-1}/n! = \sum x^{n-1}/(n-1)!$, the same series. The direct proof above shows the idea in one case. Since a differentiable function is continuous, $\exp$ is continuous.

::: proposition prop:elem-exp-image (The image of exp)
$\exp x \to \infty$ as $x \to \infty$, and $\exp x \to 0$ as $x \to -\infty$. The image of $\exp$ is $(0, \infty)$.
:::

::: proof
$\exp x \ge 1 + x$ gives the first limit, and $\exp x = 1/\exp(-x)$ gives the second. The image is an interval by @cor:int-image-interval, it lies in $(0, \infty)$, and it contains numbers as large and as close to 0 as we like. So it is $(0, \infty)$.
:::

::: lean prop:elem-exp-image
:::

::: check chk:elem-exp
1. Compute $P_4(1)$ and $P_4(-1)$, and compare them with $e = 2.71828$ and $1/e = 0.36788$.
2. Use @thm:exp-add to prove $\exp(x - y) = \exp x / \exp y$.
3. Find the derivative of $\exp(3x^2)$, and say which rule you use.
:::
