---
title: The formula
---

## The theorem

On one interval $[k - 1, k]$ we integrate by parts with the function $x - k + \frac12$, which is $\tilde B_1(x)$ except at $x = k$. The boundary terms are the values of $f$ at the two ends, each with the weight $\frac12$. All further steps are integrations by parts with $\tilde B_2, \tilde B_3, \dots$

::: theorem thm:eums-euler-maclaurin (Euler-Maclaurin summation) {lean="none: Mathlib has no Euler-Maclaurin formula with a remainder of order m"}
Let $a < b$ be integers, let $m \ge 1$, and let $f \colon [a, b] \to \mathbb{C}$ have $m$ continuous derivatives. Then
$$ \sum_{k=a+1}^{b} f(k) = \int_a^b f(x) \, dx + \sum_{j=1}^{m} \frac{(-1)^j B_j}{j!} \Big( f^{(j-1)}(b) - f^{(j-1)}(a) \Big) + \frac{(-1)^{m+1}}{m!} \int_a^b \tilde B_m(x) f^{(m)}(x) \, dx . $$ {#eq:eums-euler-maclaurin}
:::

::: proof
We prove the case $m = 1$ on each interval between two integers. Then we go from $m$ to $m + 1$ by one integration by parts on $[a, b]$.

*The case $m = 1$.* Let $a < k \le b$. Integration by parts gives
$$ \int_{k-1}^{k} \Big( x - k + \frac12 \Big) f'(x) \, dx = \frac{f(k) + f(k - 1)}{2} - \int_{k-1}^{k} f(x) \, dx . $$
The factor in brackets is $\tilde B_1(x)$ for $k - 1 \le x < k$, and the single point $x = k$ does not change the integral. We solve for $f(k)$, by $\frac{f(k) + f(k-1)}{2} = f(k) - \frac{f(k) - f(k-1)}{2}$, and we add over $k = a + 1, \dots, b$:
$$ \sum_{k=a+1}^{b} f(k) = \int_a^b f(x) \, dx + \frac{f(b) - f(a)}{2} + \int_a^b \tilde B_1(x) f'(x) \, dx . $$
Since $(-1)^1 B_1 = \frac12$, this is the formula for $m = 1$.

*From $m$ to $m + 1$.* Let $f$ have $m + 1$ continuous derivatives, and let the formula hold for $m$. The function $\frac{1}{m+1} \tilde B_{m+1}$ is continuous, because $m + 1 \ge 2$. By @eq:eums-periodic-derivative its derivative is $\tilde B_m$ except at the integers. So we can integrate by parts over each $[k - 1, k]$, and the boundary terms at the integers inside $(a, b)$ cancel:
$$ \int_a^b \tilde B_m f^{(m)} \, dx = \frac{B_{m+1}}{m + 1} \Big( f^{(m)}(b) - f^{(m)}(a) \Big) - \frac{1}{m + 1} \int_a^b \tilde B_{m+1} f^{(m+1)} \, dx . $$
We used that $\tilde B_{m+1}$ has the value $B_{m+1}$ at each integer. After multiplication by $\frac{(-1)^{m+1}}{m!}$ the first part is the term $j = m + 1$, and the second part is the new remainder.
:::

The method that replaces a sum by the right side of @eq:eums-euler-maclaurin is **Euler-Maclaurin summation**. The factor $(-1)^j$ matters only for $j = 1$, since the other $B_j$ with odd $j$ are 0. If we add $f(a)$ on both sides and take an even order $2m$, the formula has the form that we use most often:
$$ \sum_{k=a}^{b} f(k) = \int_a^b f(x) \, dx + \frac{f(a) + f(b)}{2} + \sum_{j=1}^{m} T_j - \frac{1}{(2m)!} \int_a^b \tilde B_{2m}(x) f^{(2m)}(x) \, dx , $$ {#eq:eums-even-form}
with the *corrections*
$$ T_j = \frac{B_{2j}}{(2j)!} \Big( f^{(2j-1)}(b) - f^{(2j-1)}(a) \Big) . $$ {#eq:eums-correction}

::: example ex:eums-exponential (A case where the corrections converge)
Let $f(x) = e^{cx}$ with $0 < |c| < 2\pi$, and let $a = 0$. The derivative $f^{(j-1)}$ is $c^{j-1} e^{cx}$. So the integral and all the corrections in @eq:eums-euler-maclaurin have the sum
$$ (e^{cb} - 1) \Big( \frac1c + \sum_{j=1}^{\infty} \frac{(-1)^j B_j}{j!} c^{j-1} \Big) = \frac{e^{cb} - 1}{c} \cdot \frac{-c}{e^{-c} - 1} = \frac{e^c (e^{cb} - 1)}{e^c - 1} , $$
by @eq:laur-bernoulli at $t = -c$. This is $e^c + e^{2c} + \dots + e^{bc}$, the sum of the geometric series. The remainder tends to 0 as $m \to \infty$. For real $c > 2\pi$ the corrections do not tend to 0, and the sum of the series does not exist.

This example shows why the numbers must be those of the series of $\frac{t}{e^t - 1}$. A formula of this form that is right for the functions $e^{cx}$ has no other choice.
:::

Often the nodes are not integers. Let $[a, b]$ be any interval, $n \ge 1$ and $h = \frac{b - a}{n}$. The trapezoidal sum of $f$ is
$$ Q_n(f) = h \Big( \frac{f(a)}{2} + f(a + h) + \dots + f(b - h) + \frac{f(b)}{2} \Big) . $$
We apply @eq:eums-even-form to $g(u) = f(a + hu)$ on $[0, n]$ and multiply by $h$. Since $g^{(j)} = h^j f^{(j)}$, we get, with $T_j$ from @eq:eums-correction for the ends $a$ and $b$,
$$ Q_n(f) = \int_a^b f \, dx + \sum_{j=1}^{m} h^{2j} \, T_j - \frac{h^{2m}}{(2m)!} \int_a^b \tilde B_{2m} \Big( \frac{x - a}{h} \Big) f^{(2m)}(x) \, dx . $$ {#eq:eums-step}
So the error of the [[trapezoidal-rule]] has an expansion in even powers of the step $h$. This is why the extrapolation of N1 gains two orders in each round.

## The size and the sign of the error

We need the error after the correction $T_m$, for $f$ with $2m + 2$ derivatives. For $m = 0$ there is no correction at all, and only the integral and the half of the end values are used. Let
$$ E_m = \sum_{k=a}^{b} f(k) - \int_a^b f(x) \, dx - \frac{f(a) + f(b)}{2} - \sum_{j=1}^{m} T_j , \qquad m \ge 0 . $$ {#eq:eums-error}
The *first omitted term* is $T_{m+1}$.

::: corollary cor:eums-remainder (The remainder) {lean="none: Mathlib has no Euler-Maclaurin formula with a remainder of order m"}
Let $a < b$ be integers, let $m \ge 0$, and let $f \colon [a, b] \to \mathbb{C}$ have $2m + 2$ continuous derivatives. Then
$$ E_m = \frac{1}{(2m + 2)!} \int_a^b \big( B_{2m+2} - \tilde B_{2m+2}(x) \big) f^{(2m+2)}(x) \, dx , $$ {#eq:eums-remainder}
and
$$ |E_m| \le \frac{2 |B_{2m+2}|}{(2m + 2)!} \int_a^b |f^{(2m+2)}(x)| \, dx \le \frac{8}{(2\pi)^{2m+2}} \int_a^b |f^{(2m+2)}(x)| \, dx . $$ {#eq:eums-remainder-bound}
:::

::: proof
Use @eq:eums-even-form with $m + 1$ in place of $m$. It says that $E_m$ is $T_{m+1}$ minus the integral of $\tilde B_{2m+2} f^{(2m+2)} / (2m + 2)!$. The difference of $f^{(2m+1)}$ at $b$ and $a$ is the integral of $f^{(2m+2)}$, so $T_{m+1} = \frac{B_{2m+2}}{(2m + 2)!} \int_a^b f^{(2m+2)} \, dx$. This proves @eq:eums-remainder. The bound follows from @eq:eums-bernoulli-size, where $\zeta(2m + 2) < 2$.
:::

For $m = 1$ and the step $h$ the remainder is $\frac{h^4}{24} \int_a^b (B_4 - \tilde B_4) f^{(4)} \, dx$. By @exr:eums-b4, $B_4 - B_4(x) = -x^2 (1 - x)^2$, and this is at most $\frac1{16}$ in absolute value on $[0, 1]$. So the error is at most $\frac{(b - a) h^4}{384} \max |f^{(4)}|$. This is a little better than the bound with $\frac{1}{288}$ in @prop:num-trapezoid-expansion. But N1 did not need that $f^{(4)}$ is continuous.

The function $B_{2m+2} - \tilde B_{2m+2}$ does not change its sign, by @lem:eums-sign. If $f^{(2m+2)}$ does not change its sign either, there is no cancellation in @eq:eums-remainder, and we get a statement on the sign of the error.

::: theorem thm:eums-sign-of-error (The sign of the error) {lean="none: Mathlib has no Euler-Maclaurin formula with a remainder of order m"}
Let $a < b$ be integers, let $m \ge 0$, and let $f \colon [a, b] \to \mathbb{R}$.

1. Let $f$ have $2m + 2$ continuous derivatives, with $f^{(2m+2)} \ge 0$ on $[a, b]$ or $f^{(2m+2)} \le 0$ on $[a, b]$. Then $E_m T_{m+1} \ge 0$ and $|E_m| \le 2 |T_{m+1}|$. So the error is 0 or it has the sign of the first omitted term.
2. Let $f$ have $2m + 4$ continuous derivatives. Let $f^{(2m+2)}$ and $f^{(2m+4)}$ both be $\ge 0$ on $[a, b]$, or both be $\le 0$ on $[a, b]$. Then $E_m = \theta \, T_{m+1}$ with a number $0 \le \theta \le 1$. So the error lies between 0 and the first omitted term, where both ends are allowed.
:::

::: proof
*Part 1.* Let $f^{(2m+2)} \ge 0$. The other case follows with $-f$. @lem:eums-sign for $m + 1$ says that $(-1)^m (B_{2m+2} - \tilde B_{2m+2}) \ge 0$ and that $(-1)^m B_{2m+2} > 0$. So both $(-1)^m E_m$ and
$$ (-1)^m T_{m+1} = \frac{(-1)^m B_{2m+2}}{(2m + 2)!} \int_a^b f^{(2m+2)}(x) \, dx $$
are $\ge 0$. By @eq:eums-bernoulli-size, $|B_{2m+2} - \tilde B_{2m+2}| \le 2 |B_{2m+2}|$. This gives $|E_m| \le 2 |T_{m+1}|$.

*Part 2.* We use part 1 for $m$ and for $m + 1$. By the first step, $(-1)^m T_{m+1}$ and $(-1)^{m+1} T_{m+2}$ have the same sign, or one of them is 0. So $T_{m+1} T_{m+2} \le 0$. The definition @eq:eums-error gives $E_m = T_{m+1} + E_{m+1}$. The number $E_{m+1}$ is 0 or has the sign of $T_{m+2}$, and it is 0 if $T_{m+2} = 0$. Therefore $E_{m+1} T_{m+1} \le 0$, and
$$ 0 \le E_m T_{m+1} = T_{m+1}^2 + E_{m+1} T_{m+1} \le T_{m+1}^2 . $$
If $T_{m+1} \ne 0$, we divide by $T_{m+1}^2$ and get $\theta = E_m / T_{m+1} \in [0, 1]$. If $T_{m+1} = 0$, then $E_m = 0$ by part 1, and each $\theta$ is possible.
:::

The second part applies to many functions. For $f(x) = x^{-s}$ with $s > 0$ and for $f(x) = e^{-x}$, all derivatives of even order are positive on $(0, \infty)$. For $f(x) = \ln x$ they are all negative. For such functions the partial sums of the corrections are lower and upper bounds in turn. This explains the signs in the table of @ex:eums-basel.

::: pitfall pit:eums-sign (The omitted term is not always a bound)
Without the condition on the sign the first omitted term says nothing. Take $f(x) = \cos 2\pi x$ and $a = 0$. All odd derivatives are 0 at the integers, so every correction is 0. The integral is 0 as well. But the sum $f(0) + \dots + f(b)$ is $b + 1$, the half of the end values is 1, and the error is $b$ for every $m$. The even derivatives of this function change their sign.
:::

::: check chk:eums-formula
1. Write @eq:eums-euler-maclaurin for $f(x) = x$ and $m = 2$. Check it for $a = 0$ and $b = 3$.
2. Let $f(x) = 1/x$, $a = 1$ and $b = 2$. Compute $E_0$ and $T_1$, and find $\theta$.
3. How many corrections are needed for $f(x) = x^4$ before the error is 0 for all $a < b$?
:::
