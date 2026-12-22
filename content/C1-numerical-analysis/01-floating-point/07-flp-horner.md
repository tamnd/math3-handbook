---
title: Evaluating a polynomial
---

Expand $(x - 2)^9$ by the binomial theorem:
$$ p(x) = x^9 - 18 x^8 + 144 x^7 - 672 x^6 + 2016 x^5 - 4032 x^4 + 5376 x^3 - 4608 x^2 + 2304 x - 512 . $$
The coefficients are stored exactly. At $x = 2.01$ double precision gives $-3.752 \cdot 10^{-12}$, while the true value is $10^{-18}$. This section evaluates a polynomial in the best known way, explains why the result is still wrong, and lets the program tell us so.

## Horner's method

The coefficients of a polynomial $p(x) = a_0 + a_1 x + \dots + a_n x^n$ can be nested as
$$ p(x) = a_0 + x \Bigl( a_1 + x \bigl( a_2 + \dots + x (a_{n - 1} + x a_n) \cdots \bigr) \Bigr) . $$ {#eq:flp-nested}

::: definition def:flp-horner (Horner's method)
**Horner's method** evaluates $p(x) = \sum_{i = 0}^{n} a_i x^{i}$ by the recurrence
$$ q_n = a_n , \qquad q_i = x \, q_{i + 1} + a_i \quad (i = n - 1, \dots, 0) , $$ {#eq:flp-horner}
and returns $q_0 = p(x)$.
:::

::: lean def:flp-horner
:::

It needs $n$ multiplications and $n$ additions, against $2n$ multiplications for the sum of the terms with a running power $x^{i}$. A. Ostrowski proved in 1954 for $n \le 4$, and V. Pan in 1966 for every $n$, that no method with additions and multiplications needs fewer than $n$ multiplications for every polynomial [@knuth1997, Section 4.6.4].

::: example ex:flp-horner-hand (Horner's method by hand)
Take $p(x) = 2x^3 - 6x^2 + 2x - 1$ at $x = 3$. Then $q_3 = 2$, $q_2 = 3 \cdot 2 - 6 = 0$, $q_1 = 3 \cdot 0 + 2 = 2$ and $q_0 = 3 \cdot 2 - 1 = 5$, so $p(3) = 5$. The numbers $2, 0, 2$ give the quotient: $p(x) = (x - 3)(2x^2 + 2) + 5$. This is synthetic division, which Chapter 2 uses to deflate a root.
:::

A non-example: the form $(x - 2)^9$ is not Horner's method. Near $x = 2$ the subtraction $x - 2$ is exact by @lem:flp-sterbenz, so this form has a relative error of at most $\gamma_8$. The expanded form describes the same function worse, like the coefficients of Wilkinson's polynomial.

## The backward error of Horner's method

::: theorem thm:flp-horner-backward (Horner's method is backward stable)
Let $a_0, \dots, a_n$ and $x$ be numbers of $F$ with $2nu < 1$, and let $\hat{q}_0$ be the value of $p(x)$ computed by @eq:flp-horner under the standard model. Then
$$ \hat{q}_0 = \sum_{i = 0}^{n} a_i (1 + \theta_i) x^{i} , \qquad \lvert \theta_i \rvert \le \gamma_{2n} , $$ {#eq:flp-horner-backward}
and so
$$ \lvert \hat{q}_0 - p(x) \rvert \le \gamma_{2n} \sum_{i = 0}^{n} \lvert a_i \rvert \lvert x \rvert^{i} . $$ {#eq:flp-horner-forward}
:::

::: proof
Each step makes two roundings: $\hat{q}_i = \bigl( x \hat{q}_{i + 1} (1 + \epsilon_i) + a_i \bigr)(1 + \delta_i)$ with $\lvert \epsilon_i \rvert, \lvert \delta_i \rvert \le u$, and $\hat{q}_n = a_n$. Unroll the recurrence from $i = n - 1$ down to $0$:
$$ \hat{q}_0 = \sum_{i = 0}^{n - 1} a_i x^{i} (1 + \delta_i) \prod_{j = 0}^{i - 1} (1 + \epsilon_j)(1 + \delta_j) + a_n x^{n} \prod_{j = 0}^{n - 1} (1 + \epsilon_j)(1 + \delta_j) . $$
The coefficient $a_i$ with $i < n$ carries $2i + 1 \le 2n - 1$ factors, and $a_n$ carries $2n$ factors. By @lem:nla-gamma each product is $1 + \theta_i$ with $\lvert \theta_i \rvert \le \gamma_{2n}$. The forward bound follows by the triangle inequality.
:::

::: lean thm:flp-horner-backward
:::

So the computed value is exact for coefficients changed by at most $\gamma_{2n}$, or $\gamma_n$ with a fused multiply-add. The condition number of $p(x)$ under relative changes of the coefficients is
$$ \operatorname{cond}(p, x) = \frac{\sum_{i = 0}^{n} \lvert a_i x^{i} \rvert}{\lvert p(x) \rvert} , $$ {#eq:flp-cond-poly}
and @eq:flp-horner-forward is the rule of @thm:flp-forward-backward: the relative error is at most $\gamma_{2n} \operatorname{cond}(p, x)$. For $(x - 2)^9$ the signs alternate, so the sum is $(x + 2)^9$ and $\operatorname{cond}(p, 2.01) = 401^9 \approx 2.7 \cdot 10^{23}$. Even $u$ times this is $3 \cdot 10^{7}$, so no digit can be trusted.

## A running error bound

The bound @eq:flp-horner-forward holds before the program runs, and it is often pessimistic by a factor near $n$. A running error bound is computed with the value, from the numbers that occur [@higham2002, Section 5.1]. By the second form of the model, $t_i = \operatorname{fl}(x \hat{q}_{i + 1})$ satisfies $t_i (1 + \epsilon_i) = x \hat{q}_{i + 1}$ and $\hat{q}_i (1 + \delta_i) = t_i + a_i$. So
$$ \hat{q}_i = x \hat{q}_{i + 1} + a_i + f_i , \qquad f_i = -\epsilon_i t_i - \delta_i \hat{q}_i , \qquad \lvert f_i \rvert \le u \bigl( \lvert t_i \rvert + \lvert \hat{q}_i \rvert \bigr) . $$
The errors $e_i = \hat{q}_i - q_i$ satisfy $e_n = 0$ and $e_i = x e_{i + 1} + f_i$, so $e_0 = \sum_{i = 0}^{n - 1} x^{i} f_i$. With $\lvert t_i \rvert \le \lvert x \rvert \lvert \hat{q}_{i + 1} \rvert$ to first order this gives
$$ \lvert \hat{q}_0 - p(x) \rvert \le u \Bigl( 2 \sum_{i = 0}^{n} \lvert \hat{q}_i \rvert \lvert x \rvert^{i} - \lvert \hat{q}_0 \rvert - \lvert \hat{q}_n \rvert \lvert x \rvert^{n} \Bigr) . $$ {#eq:flp-running}
The sum is computed by a Horner recurrence of its own, $\mu_n = \lvert \hat{q}_n \rvert / 2$ and $\mu_i = \lvert x \rvert \mu_{i + 1} + \lvert \hat{q}_i \rvert$. Then $2 \mu_0 - \lvert \hat{q}_0 \rvert$ is the bracket of @eq:flp-running.

::: algorithm alg:flp-horner-running (Horner's method with a running error bound)
1. $q \leftarrow a_n$, $\mu \leftarrow \lvert q \rvert / 2$
2. for $i = n - 1, \dots, 0$
3. | $q \leftarrow x q + a_i$
4. | $\mu \leftarrow \lvert x \rvert \mu + \lvert q \rvert$
5. return $q$ and the bound $u (2 \mu - \lvert q \rvert)$
:::

The bound neglects terms of order $u^2$, like the rounding errors of $\mu$, and doubles the work. In Go:

```go file=examples/C1/floating/horner.go region=horner
n := len(a) - 1
p = a[n]
mu := math.Abs(p) / 2
for i := n - 1; i >= 0; i-- {
    p = float64(p*x) + a[i] // float64(): no fused multiply-add
    mu = mu*math.Abs(x) + math.Abs(p)
}
bound = U * (2*mu - math.Abs(p))
return p, bound
```

The conversion `float64(p*x)` stops Go from fusing the product and the sum, so the digits are the same on every processor. For $(x - 2)^9$ at $x = 2.01$ the Go example prints the value, the running bound and the true value:

```text
-3.752e-12 2.971e-11 1.000e-18
```

The value is wrong, but the program knows it: the bound is larger than the value. The a priori bound is $\gamma_{18} \, 4.01^9 \approx 5.4 \cdot 10^{-10}$, eighteen times larger. @fig:flp-horner shows many points near $2$.

::: figure fig:flp-horner {fig=c1-flp-horner width=0.9}
The values of $(x - 2)^9$ in expanded form computed by Horner's method in double precision at 8,000 points of $[1.92, 2.08]$ (dots), in units of $10^{-10}$. The true curve is in accent, between thin lines at plus and minus the running error bound of @alg:flp-horner-running, and every computed value lies between them.
:::

Near a multiple root the values are noise of size about $u \sum \lvert a_i x^{i} \rvert$. Chapter 2 meets this noise as the limit of accuracy of Newton's method, and uses the running bound to stop it.

::: pitfall pit:flp-power-form
Do not store a polynomial by its monomial coefficients when you know a better form. Keep the factored form, or use the bases of Chapters 3 and 4, which are well conditioned on an interval.
:::

::: check chk:flp-horner
1. Evaluate $p(x) = x^3 - 2x + 5$ at $x = -2$ by Horner's method and give the quotient of $p$ by $x + 2$.
2. How many roundings does @eq:flp-horner make for a polynomial of degree $n$?
3. Find $\operatorname{cond}(p, x)$ of @eq:flp-cond-poly for $p(x) = 1 + x + x^2$ at $x = 1$, and explain the value.
:::
