---
title: Bisection and the speed of convergence
---

Chapter 6 found the root $p = 1.3247\ldots$ of $f(x) = x^3 - x - 1$ by bisection on $[1, 2]$: 20 steps of @alg:bisection give an interval of length $2^{-20} < 10^{-6}$. In @fig:num-digits the errors of the midpoints do not fall in a regular way: the midpoint after 10 steps is closer to $p$ than the midpoint after 11 steps. The bound falls in a regular way.

::: proposition prop:bisection-rate (The rate of bisection)
Let $f$ be continuous on $[a, b]$ with $f(a) < 0 < f(b)$, and let $m_n$ be the midpoint of the interval $[a_n, b_n]$ that @alg:bisection has after $n$ halvings, with $[a_0, b_0] = [a, b]$. Then there is a root $p$ of $f$ in $[a, b]$ with
$$ \lvert m_n - p \rvert \le \frac{b - a}{2^{n+1}} \qquad \text{for all } n \ge 0 . $$ {#eq:num-bisection-rate}
:::

::: proof
The intervals are nested, $[a_{n+1}, b_{n+1}] \subseteq [a_n, b_n]$, and $b_n - a_n = (b - a)/2^n$. The proof of @thm:intermediate-value shows that they have one common point $p$ and that $f(p) = 0$. Since $p$ and $m_n$ both lie in $[a_n, b_n]$ and $m_n$ is its midpoint, $\lvert m_n - p \rvert \le (b_n - a_n)/2 = (b - a)/2^{n+1}$.
:::

::: lean prop:bisection-rate
:::

The bound $B_n = (b - a)/2^{n+1}$ satisfies $B_{n+1} = B_n/2$. A bound that shrinks by a fixed factor in each step is the slowest speed that is useful in practice. The next definition names such speeds, with $e_n = x_n - p$ the error of the $n$-th term.

::: definition def:order-of-convergence (Order of convergence)
Let $x_n \to p$ and $e_n = x_n - p$. The sequence has the **order of convergence** $q \ge 1$ if there are a constant $C > 0$ and an index $N$ with
$$ \lvert e_{n+1} \rvert \le C \lvert e_n \rvert^q \qquad \text{for all } n \ge N , $$ {#eq:num-order}
where for $q = 1$ we ask $C < 1$. Order 1 is **linear convergence** with the rate $C$, and order 2 is **quadratic convergence**.
:::

::: lean def:order-of-convergence
:::

::: example ex:num-orders (Orders of convergence)
1. $x_n = 2^{-n}$ tends to $0$ with $e_{n+1} = e_n/2$: linear, with the rate $\tfrac12$. The bounds $B_n$ of bisection behave in the same way.
2. $x_n = 2^{-2^n}$ tends to 0 with $e_{n+1} = 2^{-2^{n+1}} = e_n^2$: quadratic, with $C = 1$. The number of correct binary digits doubles in each step.
3. A non-example: $x_n = 1/n$ tends to 0, but $e_{n+1}/e_n = n/(n+1) \to 1$, so no $C < 1$ works for all large $n$. The convergence is slower than linear.
:::

Let $d_n = -\log_{10} \lvert e_n \rvert$ be the number of correct decimal digits. Taking $-\log_{10}$ of @eq:num-order gives
$$ d_{n+1} \ge q \, d_n - \log_{10} C . $$ {#eq:num-digits}
For $q = 1$ each step adds at least $-\log_{10} C > 0$ digits: $\log_{10} 2 \approx 0.30$ digits for the rate $\tfrac12$ of bisection, so about $3.3$ steps for each decimal digit. For $q = 2$ each step about doubles the digits.

The bound of bisection holds from the first step, for every continuous $f$ with a change of sign; the faster methods of the next sections lack this property. Near the root the computed value of $f(m)$ is small, and its rounding error can be larger than the value, so the computed sign can be wrong. The next proposition shows what remains true.

::: proposition prop:num-bisection-rounding (Bisection with a computed function)
Let $f$ be continuous on $[a, b]$, and let $F$ be a function on $[a, b]$ with $\lvert F(x) - f(x) \rvert \le \eta$ for all $x$; think of $F$ as the program that computes $f$. Run @alg:bisection with the signs of $F$ in place of the signs of $f$, from $F(a) < 0 < F(b)$, and let $[a_n, b_n]$ be its interval after $n$ steps.

1. There is a point $c \in [a_n, b_n]$ with $\lvert f(c) \rvert \le \eta$.
2. If also $f(a) < 0 < f(b)$, and $f$ is differentiable on $(a, b)$ with $\lvert f'(x) \rvert \ge \mu > 0$ for all $x$, then $f$ has exactly one root $p$ in $[a, b]$, and the midpoint $m_n$ of $[a_n, b_n]$ satisfies
$$ \lvert m_n - p \rvert \le \frac{b - a}{2^{n+1}} + \frac{\eta}{\mu} . $$ {#eq:num-bisection-computed}
:::

::: proof
1. The loop keeps $F(a_n) < 0 \le F(b_n)$. So $f(a_n) < F(a_n) + \eta < \eta$ and $f(b_n) \ge F(b_n) - \eta \ge -\eta$. If $\lvert f(a_n) \rvert \le \eta$, take $c = a_n$; if $\lvert f(b_n) \rvert \le \eta$, take $c = b_n$. In the remaining case $f(a_n) < -\eta$ and $f(b_n) > \eta$, and @thm:intermediate-value gives a $c \in [a_n, b_n]$ with $f(c) = 0$.
2. @thm:intermediate-value gives a root $p$. For $x < y$ in $[a, b]$, the mean value theorem (@thm:mean-value) gives a $\xi$ between them with $\lvert f(y) - f(x) \rvert = \lvert f'(\xi) \rvert (y - x) \ge \mu (y - x)$. So $f$ is injective, and $p$ is its only root. With the $c$ of part 1,
$$ \mu \lvert c - p \rvert \le \lvert f(c) - f(p) \rvert = \lvert f(c) \rvert \le \eta , $$
so $\lvert c - p \rvert \le \eta/\mu$. Since $c$ and $m_n$ lie in $[a_n, b_n]$, $\lvert m_n - c \rvert \le (b - a)/2^{n+1}$, and the triangle inequality gives the bound.
:::

::: lean prop:num-bisection-rounding
:::

So bisection with rounding finds the root up to the error $\eta/\mu$, and not better. For $f(x) = x^3 - x - 1$ on $[1, 2]$ we have $f'(x) = 3x^2 - 1 \ge 2$, so $\mu = 2$. A count of the roundings in the four operations of `x*x*x - x - 1` gives the bound $\eta = 30u < 4 \cdot 10^{-15}$, with the unit roundoff $u = 2^{-53}$ of @prop:num-rounding; a test at many points of $[1, 2]$ found errors up to about $11.5u$. So the midpoints come within $2 \cdot 10^{-15}$ of $p$, and further steps do not improve this bound. Any method that only sees computed values of $f$ has the same limit.

If $f'$ is small near the root, then $\eta/\mu$ is large: the graph is flat, and many points have values smaller than the rounding error. A double root, with $f(p) = f'(p) = 0$, is the worst case (@exr:num-double-root).

::: pitfall pit:num-tolerance (A tolerance below the float spacing)
A loop that stops when $b - a \le 10^{-20}$ never stops for a root near $1.3$. The floats there are $2^{-52} \approx 2.2 \cdot 10^{-16}$ apart, so after about 52 steps $a$ and $b$ are neighbours, and the computed midpoint equals $a$ or $b$. A safe loop counts its steps, as @eq:int-bisection-steps does, or stops when the midpoint equals an end point.
:::

::: check chk:num-bisection
1. How many bisection steps make the bound @eq:num-bisection-rate smaller than $10^{-9}$ on $[1, 2]$?
2. A sequence satisfies $\lvert e_{n+1} \rvert \le 10 \lvert e_n \rvert^2$ and $\lvert e_0 \rvert = 10^{-2}$. Bound $\lvert e_3 \rvert$.
3. Is $x_n = 3^{-n^2}$ linearly convergent to 0? Is it quadratically convergent?
:::
