---
title: Constants and the zeta function
---

## From a finite sum to infinity

The corrections in @eq:eums-even-form use the derivatives of $f$ at both ends. At a large $b$ they are often small. At $a$ they can be large, and then the formula from $a$ to $b$ is useless. The remedy is to use the formula only from $n$ to infinity, and to add the terms before $n$ one by one. All that does not depend on $n$ is one constant.

::: proposition prop:eums-constant (The constant of a sum) {lean="none: Mathlib has no Euler-Maclaurin formula with a remainder of order m"}
Let $a$ be an integer.

1. Let $m \ge 1$, and let $f \colon [a, \infty) \to \mathbb{C}$ have $2m$ continuous derivatives with $\int_a^\infty |f^{(2m)}(x)| \, dx < \infty$. Then there is a number $C$ such that for all integers $n \ge a$
$$ \sum_{k=a}^{n} f(k) = C + \int_a^n f(x) \, dx + \frac{f(n)}{2} + \sum_{j=1}^{m} \frac{B_{2j}}{(2j)!} f^{(2j-1)}(n) + \frac{1}{(2m)!} \int_n^\infty \tilde B_{2m}(x) f^{(2m)}(x) \, dx . $$ {#eq:eums-constant}
2. Let $m \ge 0$, and let $f \colon [a, \infty) \to \mathbb{R}$ have $2m + 4$ continuous derivatives. Let $f^{(2m+2)}$ and $f^{(2m+4)}$ both be $\ge 0$ on $[a, \infty)$, or both be $\le 0$, and let $f^{(2m+1)}(x) \to 0$ as $x \to \infty$. Then there is a number $C$ such that for each integer $n \ge a$ there is a $\theta \in [0, 1]$ with
$$ C = \sum_{k=a}^{n} f(k) - \int_a^n f(x) \, dx - \frac{f(n)}{2} - \sum_{j=1}^{m} \frac{B_{2j}}{(2j)!} f^{(2j-1)}(n) - \theta \, \frac{B_{2m+2}}{(2m + 2)!} f^{(2m+1)}(n) . $$ {#eq:eums-constant-error}
:::

::: proof
*Part 1.* For $n = a$ the equation is the definition of $C$ below. For $n > a$ take @eq:eums-even-form with $b = n$, and write the integral of $\tilde B_{2m} f^{(2m)}$ over $[a, n]$ as the integral over $[a, \infty)$ minus the integral over $[n, \infty)$. Both exist, since $\tilde B_{2m}$ is bounded. This is @eq:eums-constant with
$$ C = \frac{f(a)}{2} - \sum_{j=1}^{m} \frac{B_{2j}}{(2j)!} f^{(2j-1)}(a) - \frac{1}{(2m)!} \int_a^\infty \tilde B_{2m}(x) f^{(2m)}(x) \, dx . $$

*Part 2.* Let $C(n)$ be the right side of @eq:eums-constant-error without its last term. For integers $b > n$, the difference $C(b) - C(n)$ is the error $E_m$ of @eq:eums-error on $[n, b]$. By @thm:eums-sign-of-error it lies between 0 and
$$ \frac{B_{2m+2}}{(2m + 2)!} \Big( f^{(2m+1)}(b) - f^{(2m+1)}(n) \Big) . $$ {#eq:eums-cauchy}
This tends to 0 as $n$ and $b$ tend to infinity, so the numbers $C(b)$ form a Cauchy sequence. Let $C$ be its limit. For fixed $n$ and $b \to \infty$, the number $C - C(n)$ lies between 0 and $-\frac{B_{2m+2}}{(2m+2)!} f^{(2m+1)}(n)$.
:::

If both $m$ and $m + 1$ satisfy the hypothesis of part 1, they give the same constant. Indeed $f^{(2m-1)}$ and $f^{(2m+1)}$ then have limits at infinity, because their derivatives are integrable, and so the limit of $f^{(2m+1)}$ is 0. The two equations @eq:eums-constant differ by terms that tend to 0.

::: example ex:eums-gamma (Euler's constant from ten terms)
Let $f(x) = 1/x$ and $a = 1$. The derivative of odd order $2j - 1$ is $-(2j - 1)! \, x^{-2j}$, and all even derivatives are positive. The constant $C$ is the limit of $H_n - \ln n$ with $H_n = 1 + \frac12 + \dots + \frac1n$, so it is [[euler-constant|Euler's constant]] $\gamma$. For each $m \ge 0$ and $n \ge 1$, part 2 gives
$$ \gamma = H_n - \ln n - \frac{1}{2n} + \sum_{j=1}^{m} \frac{B_{2j}}{2j \, n^{2j}} + \theta \, \frac{B_{2m+2}}{(2m + 2) \, n^{2m+2}} , \qquad 0 \le \theta \le 1 . $$ {#eq:eums-gamma}
We take $n = 10$, where $H_{10} = \frac{7381}{2520} = 2.928968253968$ and $\ln 10 = 2.302585092994$.

| Correction | Approximation | Error |
| --- | --- | --- |
| $m = 0$ | $0.576383160974$ | $8.3 \cdot 10^{-4}$ |
| $+ 1/(12 \cdot 10^2)$ | $0.577216494308$ | $-8.3 \cdot 10^{-7}$ |
| $- 1/(120 \cdot 10^4)$ | $0.577215660974$ | $3.9 \cdot 10^{-9}$ |
| $+ 1/(252 \cdot 10^6)$ | $0.577215664942$ | $-4.1 \cdot 10^{-11}$ |
| $- 1/(240 \cdot 10^8)$ | $0.577215664901$ | $7.4 \cdot 10^{-13}$ |

After three corrections the next term is $-4.2 \cdot 10^{-11}$, so $\gamma$ lies between $0.577215664900$ and $0.577215664943$. This gives ten decimals. After four corrections the next term is $7.6 \cdot 10^{-13}$, and the error is below $10^{-12}$. The value is $\gamma = 0.577215664902$ to twelve decimals.
:::

If $\sum f(k)$ converges, we can use the same formula for the sum itself. Suppose that part 1 holds, that $\int_a^\infty f \, dx$ converges, and that $f$ and its odd derivatives up to the order $2m - 1$ tend to 0. For $n \to \infty$ in @eq:eums-constant we get $\sum_{k \ge a} f(k) = C + \int_a^\infty f \, dx$, and therefore
$$ \sum_{k=a}^{\infty} f(k) = \sum_{k=a}^{n} f(k) + \int_n^\infty f(x) \, dx - \frac{f(n)}{2} - \sum_{j=1}^{m} \frac{B_{2j}}{(2j)!} f^{(2j-1)}(n) - \frac{1}{(2m)!} \int_n^\infty \tilde B_{2m} f^{(2m)} \, dx . $$ {#eq:eums-tail}
For $f(x) = 1/x^2$ this is the calculation of @ex:eums-basel, now with a proof. By part 2 the error lies between 0 and the next correction.

## The zeta function

For $f(x) = x^{-s}$ the formula does more than compute a sum. The left side has a meaning only for $\operatorname{Re} s > 1$. The right side has a meaning in a larger half-plane, which grows with the number of corrections. We write $(s)_n = s (s + 1) \cdots (s + n - 1)$ for the product of $n$ factors that begins with $s$, and $(s)_0 = 1$.

::: theorem thm:eums-zeta (The Euler-Maclaurin formula for the zeta function) {lean="none: Mathlib has no Euler-Maclaurin formula with a remainder of order m"}
Let $N \ge 1$ and $m \ge 1$ be integers, and let $s \in \mathbb{C}$ with $\operatorname{Re} s > 1 - 2m$ and $s \ne 1$. Then
$$ \zeta(s) = \sum_{n=1}^{N-1} \frac{1}{n^s} + \frac{N^{-s}}{2} + \frac{N^{1-s}}{s - 1} + \sum_{j=1}^{m} \frac{B_{2j}}{(2j)!} (s)_{2j-1} N^{-s-2j+1} - \frac{(s)_{2m}}{(2m)!} \int_N^\infty \tilde B_{2m}(x) \, x^{-s-2m} \, dx , $$ {#eq:eums-zeta}
and the integral converges absolutely.
:::

::: proof
First we prove the formula for $\operatorname{Re} s > 1$ from @eq:eums-tail. Then we show that the right side is holomorphic for $\operatorname{Re} s > 1 - 2m$, $s \ne 1$, and we use the identity theorem.

*The case $\operatorname{Re} s > 1$.* Let $f(x) = x^{-s}$ on $[N, \infty)$. Then $f^{(j)}(x) = (-1)^j (s)_j x^{-s-j}$. All these functions tend to 0 at infinity, and $f$ and $f^{(2m)}$ are integrable. We take $a = n = N$ in @eq:eums-tail and add the terms $1, 2^{-s}, \dots, (N - 1)^{-s}$. This gives @eq:eums-zeta, since $\int_N^\infty x^{-s} dx = \frac{N^{1-s}}{s - 1}$ and $f^{(2j-1)}(N) = -(s)_{2j-1} N^{-s-2j+1}$.

*The integral is holomorphic.* Let $I_k(s)$ be the integral of $\tilde B_{2m}(x) x^{-s-2m}$ over $[k, k + 1]$, for $k \ge N$. The integrand is continuous in $(x, s)$ and holomorphic in $s$, so $I_k$ is an entire function (@prop:cif-integral-holomorphic). Let $\varepsilon > 0$. For $\operatorname{Re} s \ge 1 - 2m + \varepsilon$ we have
$$ |I_k(s)| \le \int_k^{k+1} |\tilde B_{2m}(x)| \, x^{-\operatorname{Re} s - 2m} \, dx \le |B_{2m}| \, k^{-1-\varepsilon} $$
by @eq:eums-bernoulli-size. The sum of these bounds converges. So the integral over $[N, \infty)$ converges absolutely, and $\sum_k I_k$ converges to it uniformly on this half-plane (@prop:nsp-m-test). By @thm:cif-weierstrass the sum is holomorphic for $\operatorname{Re} s > 1 - 2m$, because $\varepsilon$ is arbitrary.

*The end.* The set $U = \{ s : \operatorname{Re} s > 1 - 2m , \, s \ne 1 \}$ is a region. Both sides of @eq:eums-zeta are holomorphic on $U$: the left side by @thm:gz-functional-equation, and the right side because $\frac{N^{1-s}}{s-1}$ has its only pole at 1. They agree for $\operatorname{Re} s > 1$, so they agree on $U$ by @thm:cif-identity.
:::

The proof also gives a second construction of the continuation. If we know $\zeta$ only for $\operatorname{Re} s > 1$, the right side of @eq:eums-zeta defines a holomorphic function on $U$, and it does this for each $m$. So $\zeta$ extends to $\mathbb{C} \setminus \{1\}$ with a simple pole at 1, and no theta function is needed.

At a negative integer the remainder is 0, because the product $(s)_{2m}$ contains the factor 0. Then the formula gives an exact value. Let $n \ge 2$, $s = 1 - n$ and $N = 1$, and choose $m$ with $2m > n$. For $2j \le n$,
$$ (1 - n)_{2j-1} = - (n - 1)(n - 2) \cdots (n - 2j + 1) = - \frac{(n - 1)!}{(n - 2j)!} , $$
and for $2j > n$ this product is 0. So
$$ \zeta(1 - n) = \frac12 - \frac1n - \sum_{2 \le 2j \le n} \frac{B_{2j}}{(2j)!} \cdot \frac{(n - 1)!}{(n - 2j)!} = - \frac1n \sum_{k=0}^{n} \binom nk B_k , $$
and therefore
$$ \zeta(1 - n) = - \frac{B_n(1)}{n} = - \frac{B_n}{n} , \qquad n \ge 2 . $$ {#eq:eums-zeta-values}
We used that $B_k = 0$ for odd $k \ge 3$, then @eq:eums-bernoulli-expansion, and part 5 of @prop:eums-bernoulli-rules. For $n = 1$ the same calculation gives $\zeta(0) = \frac12 - 1 = -\frac12$, which is $-B_1(1)$. These are the values of @prop:gz-zeta-bernoulli. N5 found them from the functional equation. For example, $\zeta(-1) = -\frac1{12}$, $\zeta(-2) = 0$ and $\zeta(-3) = \frac1{120}$.

::: example ex:eums-zeta-three (Zeta at 3)
Take $s = 3$, $N = 10$ and $m = 2$. The sum of the first nine terms is $1.196531985674$. The other parts are
$$ \frac{1}{2 \cdot 10^3} + \frac{1}{2 \cdot 10^2} + \frac{B_2}{2!} \cdot \frac{3}{10^4} + \frac{B_4}{4!} \cdot \frac{3 \cdot 4 \cdot 5}{10^6} = 0.0005 + 0.005 + \frac{1}{40000} - \frac{1}{12 \cdot 10^6} . $$
The result is $1.202056902341$. The next term is $\frac{B_6}{6!} \cdot \frac{3 \cdot 4 \cdot 5 \cdot 6 \cdot 7}{10^8} = 8.3 \cdot 10^{-10}$. By @prop:eums-constant the error lies between 0 and this number. It is $8.2 \cdot 10^{-10}$, since $\zeta(3) = 1.202056903160$.
:::

The constant of a divergent sum can be a value of the zeta function outside $\operatorname{Re} s > 1$. Let $\operatorname{Re} s > -1$ and $s \ne 1$. We use @eq:eums-zeta with $m = 1$ and $N = n$, and we add $\frac12 n^{-s}$ on both sides:
$$ \sum_{k=1}^{n} \frac{1}{k^s} = \frac{n^{1-s}}{1 - s} + \zeta(s) + \frac{n^{-s}}{2} + O \big( n^{-\operatorname{Re} s - 1} \big) , \qquad n \to \infty , $$ {#eq:eums-zeta-constant}
where the constant of the $O$ depends on $s$. The last part tends to 0. For $s = -1$ it does not. There the term with $B_2$ is $\frac{1}{12}$ for all $n$, and it cancels $\zeta(-1) = -\frac1{12}$ in $1 + 2 + \dots + n = \frac{n^2}{2} + \frac n2$.

::: check chk:eums-constants
1. Give the bound that @eq:eums-gamma has for the error at $n = 1$ and $m = 1$. What value does the approximation have?
2. Use @eq:eums-zeta with $N = 1$ and $m = 1$ to find $\zeta(0)$ and $\zeta(-\frac12)$ up to a remainder. Which part of the remainder is 0 for $s = 0$?
3. Why must $s = 1$ be left out in @thm:eums-zeta, and what is the residue of $\zeta$ there?
:::
