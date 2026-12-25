---
title: Bernoulli polynomials
---

## Definition and rules

The Bernoulli numbers are the coefficients in the power series of $\frac{t}{e^t - 1}$. A factor $e^{xt}$ makes polynomials of them.

::: definition def:eums-bernoulli-polynomial (Bernoulli polynomials) {lean="none: the tie to Polynomial.bernoulli comes with the Lean module"}
Let $x \in \mathbb{C}$. The numbers $B_n(x)$, $n = 0, 1, 2, \dots$, are the coefficients in
$$ \frac{t \, e^{xt}}{e^t - 1} = \sum_{n=0}^{\infty} \frac{B_n(x)}{n!} \, t^n , \qquad |t| < 2\pi , $$ {#eq:eums-generating}
where the left side has the value 1 at $t = 0$. The function $B_n$ is the **Bernoulli polynomial** of degree $n$.
:::

The left side is holomorphic in the disc $|t| < 2\pi$, so the power series exists. For $x = 0$ it is @eq:laur-bernoulli, and therefore $B_n(0) = B_n$. We multiply that series by $e^{xt} = \sum_n x^n t^n / n!$ and compare the coefficients:
$$ B_n(x) = \sum_{k=0}^{n} \binom nk B_k \, x^{n-k} . $$ {#eq:eums-bernoulli-expansion}
So $B_n$ is a polynomial of degree $n$ with the first coefficient $B_0 = 1$. The first ones are
$$ B_0(x) = 1 , \qquad B_1(x) = x - \tfrac12 , \qquad B_2(x) = x^2 - x + \tfrac16 , \qquad B_3(x) = x^3 - \tfrac32 x^2 + \tfrac12 x . $$ {#eq:eums-first-polynomials}

::: proposition prop:eums-bernoulli-rules (Rules for the Bernoulli polynomials) {lean="none: Mathlib has parts 1 to 3; the tie comes with the Lean module"}
For all $x \in \mathbb{C}$:

1. $B_n'(x) = n B_{n-1}(x)$ for $n \ge 1$.
2. $B_n(x + 1) - B_n(x) = n x^{n-1}$ for $n \ge 1$, where $x^0 = 1$.
3. $B_n(1 - x) = (-1)^n B_n(x)$ for $n \ge 0$.
4. $\int_0^1 B_n(u) \, du = 0$ for $n \ge 1$.
5. $B_n(1) = B_n$ for $n \ne 1$, and $B_1(1) = \frac12 = -B_1$.
:::

::: proof
*Part 1.* By @eq:eums-bernoulli-expansion and $(n - k) \binom nk = n \binom{n-1}{k}$, the derivative of $B_n$ is $\sum_{k=0}^{n-1} n \binom{n-1}{k} B_k x^{n-1-k} = n B_{n-1}(x)$.

*Part 2.* The difference of @eq:eums-generating at $x + 1$ and at $x$ is
$$ \frac{t \, e^{xt} (e^t - 1)}{e^t - 1} = t \, e^{xt} = \sum_{n=1}^{\infty} \frac{n x^{n-1}}{n!} \, t^n . $$
Compare the coefficients of $t^n$.

*Part 3.* Multiply the numerator and the denominator by $e^{-t}$:
$$ \frac{t \, e^{(1 - x) t}}{e^t - 1} = \frac{t \, e^{-xt}}{1 - e^{-t}} = \frac{(-t) \, e^{x (-t)}}{e^{-t} - 1} . $$
The right side is @eq:eums-generating with $-t$ in place of $t$, so its coefficients are $(-1)^n B_n(x) / n!$.

*Part 4.* By parts 1 and 2 at $x = 0$, $\int_0^1 B_n(u) \, du = \frac{B_{n+1}(1) - B_{n+1}(0)}{n + 1} = 0^n = 0$ for $n \ge 1$.

*Part 5.* Put $x = 0$ in part 2. The difference $B_n(1) - B_n(0)$ is 0 for $n \ge 2$ and 1 for $n = 1$. For $n = 0$ both values are 1.
:::

N8 defines a family of polynomials by the value $B_0(x) = 1$ and the two rules in parts 1 and 4 (@eq:ltwo-bernoulli-polynomials). These rules fix the family, so it is the same one.

Part 2 was the reason for which Jacob Bernoulli found these numbers. For integers $m \ge 1$ and $N \ge 1$ we take $n = m + 1$ and add the equations for $x = 0, 1, \dots, N - 1$:
$$ \sum_{k=0}^{N-1} k^m = \frac{B_{m+1}(N) - B_{m+1}}{m + 1} . $$ {#eq:eums-power-sums}
For example, $\sum_{k=0}^{N-1} k^2 = \frac13 B_3(N) = \frac13 N^3 - \frac12 N^2 + \frac16 N$.

@fig:eums-bernoulli shows the first four polynomials on $[0, 1]$. By part 3, the graph of $B_n$ is symmetric about the line $x = \frac12$ if $n$ is even, and about the point $(\frac12, 0)$ if $n$ is odd.

::: figure fig:eums-bernoulli {fig=n23-eums-bernoulli width=0.72}
The Bernoulli polynomials $B_1$ (solid), $B_2$ (dashed), $B_3$ (dotted) and $B_4$ (dash and dot) on $[0, 1]$. At 0 and at 1 the curves have the values $\mp\frac12$, $\frac16$, $0$ and $-\frac1{30}$.
:::

## The sign

In the picture $B_2$ has its largest value at the two ends, and $B_4$ has its smallest value there. This goes on with changing sides, and it is the reason for the good error bounds in the next section.

::: lemma lem:eums-sign (The sign of a Bernoulli polynomial) {lean="none: Mathlib has no statement on the sign of Bernoulli polynomials"}
For each integer $m \ge 1$:

1. $(-1)^m B_{2m-1}(x) > 0$ for $0 < x < \frac12$.
2. $(-1)^m (B_{2m}(x) - B_{2m}) > 0$ for $0 < x < 1$, and the difference is 0 for $x = 0$ and $x = 1$.
3. $(-1)^{m+1} B_{2m} > 0$.
:::

::: proof
The plan is an induction on $m$ for part 1, in which part 2 follows from part 1 for the same $m$. Part 3 follows from part 2.

*The start.* For $m = 1$, part 1 says $\frac12 - x > 0$.

*Part 1 for $m$ gives part 2 for $m$.* Let $g(x) = (-1)^m (B_{2m}(x) - B_{2m})$. Then $g(0) = 0$, and $g'(x) = 2m (-1)^m B_{2m-1}(x) > 0$ on $(0, \frac12)$. So $g > 0$ on $(0, \frac12]$. By the symmetry $g(1 - x) = g(x)$ we have $g > 0$ on $(0, 1)$ and $g(1) = 0$.

*Part 1 for $m$ gives part 1 for $m + 1$.* Let $h(x) = (-1)^{m+1} B_{2m+1}(x)$. Its second derivative is
$$ h''(x) = (2m + 1)(2m) \, (-1)^{m+1} B_{2m-1}(x) < 0 , \qquad 0 < x < \tfrac12 . $$
So $h$ is strictly concave on $[0, \frac12]$. We have $h(0) = (-1)^{m+1} B_{2m+1} = 0$ by @prop:laur-bernoulli, and $h(\frac12) = 0$ by the symmetry $B_{2m+1}(\frac12) = -B_{2m+1}(\frac12)$. A strictly concave function that is 0 at both ends of an interval is positive inside.

*Part 3.* The integral of $(-1)^m (B_{2m}(x) - B_{2m})$ over $[0, 1]$ is positive by part 2. By part 4 of @prop:eums-bernoulli-rules it is $-(-1)^m B_{2m}$.
:::

## The periodic extension

Let $\lfloor x \rfloor$ be the integer part of a real number $x$. The *periodic Bernoulli function* is
$$ \tilde B_n(x) = B_n(x - \lfloor x \rfloor) , \qquad x \in \mathbb{R} . $$ {#eq:eums-periodic}
It has the period 1. For $n \ge 2$ it is continuous, because $B_n(1) = B_n(0)$. For $n = 1$ it jumps at each integer $k$: the value there is $\tilde B_1(k) = -\frac12$, the limit from the right is $-\frac12$, and the limit from the left is $\frac12$. By part 1 of @prop:eums-bernoulli-rules,
$$ \tilde B_{n+1}'(x) = (n + 1) \tilde B_n(x) , \qquad x \in \mathbb{R} \setminus \mathbb{Z} , \; n \ge 1 . $$ {#eq:eums-periodic-derivative}
Each step of integration makes the function smoother, as @fig:eums-periodic shows.

::: figure fig:eums-periodic {fig=n23-eums-periodic width=1}
The periodic functions $\tilde B_1$, $\tilde B_2$ and $\tilde B_3$ on $[-1, 3]$. The first one jumps at the integers, and the dots mark its values there. The second one has corners at the integers. The third one has a continuous derivative.
:::

::: proposition prop:eums-fourier (Fourier series of the periodic Bernoulli functions) {lean="none: Mathlib has the case n at least 2; the tie comes with the Lean module"}
Let $n \ge 1$. Then
$$ \tilde B_n(x) = - \frac{n!}{(2\pi i)^n} \sum_{k \ne 0} \frac{e^{2\pi i k x}}{k^n} $$ {#eq:eums-fourier}
in the following sense.

1. For $n \ge 2$ the series converges absolutely and uniformly on $\mathbb{R}$, and the equation holds for all $x \in \mathbb{R}$.
2. For $n = 1$ the equation holds for all $x \in \mathbb{R} \setminus \mathbb{Z}$, if the sum is the limit of the sums over $0 < |k| \le K$ as $K \to \infty$. These partial sums converge uniformly on $[\delta, 1 - \delta]$ for each $\delta \in (0, \frac12)$. For $x \in \mathbb{Z}$ each partial sum is 0.
:::

::: proof
*Part 1* is @prop:ltwo-bernoulli for $0 \le x \le 1$, and both sides have the period 1.

*Part 2.* The terms with $k$ and $-k$ together give the partial sum
$$ S_K(x) = - \frac1\pi \sum_{k=1}^{K} \frac{\sin 2\pi k x}{k} . $$
It is 0 for $x \in \mathbb{Z}$, and also for $x = \frac12$. Let $0 < x < 1$. The derivative is a sum of cosines, and the sum formula of the Dirichlet kernel gives
$$ S_K'(x) = - 2 \sum_{k=1}^{K} \cos 2\pi k x = 1 - \frac{\sin (2K + 1) \pi x}{\sin \pi x} . $$
We integrate from $\frac12$ to $x$:
$$ S_K(x) = x - \frac12 - \int_{1/2}^{x} \frac{\sin (2K + 1) \pi u}{\sin \pi u} \, du . $$
For $x \in [\delta, 1 - \delta]$ we have $\sin \pi u \ge \sin \pi \delta$ on the path of integration. Integration by parts takes $\sin (2K + 1) \pi u$ to $-\cos((2K + 1) \pi u) / ((2K + 1) \pi)$. So the integral is at most
$$ \frac{1}{(2K + 1) \pi} \Big( \frac{2}{\sin \pi \delta} + \frac{\pi}{2 \sin^2 \pi \delta} \Big) $$
in absolute value, and this tends to 0. The limit $x - \frac12$ is $\tilde B_1(x)$.
:::

At an integer the partial sums for $n = 1$ have the limit 0, the mean of the two one-sided limits of $\tilde B_1$, and not the value $-\frac12$. In an integral this makes no difference.

For even $n = 2m$ the factor $-\frac{(2m)!}{(2\pi i)^{2m}}$ is $(-1)^{m+1} \frac{(2m)!}{(2\pi)^{2m}}$. At $x = 0$ all terms $k^{-2m}$ are positive, so
$$ B_{2m} = (-1)^{m+1} \, \frac{2 \, (2m)!}{(2\pi)^{2m}} \, \zeta(2m) , \qquad |\tilde B_{2m}(x)| \le |B_{2m}| \quad (x \in \mathbb{R}) . $$ {#eq:eums-bernoulli-size}
The first equation is @eq:gz-zeta-even. The second statement holds because $|e^{2\pi i k x}| = 1$. Since $1 < \zeta(2m) \le \zeta(2) < 2$ and $\zeta(2m) \to 1$, the numbers $|B_{2m}|$ first decrease and then grow faster than any geometric sequence: $B_{12} = -0.253$, $B_{20} = -529$ and $B_{30} = 6.0 \cdot 10^8$.

::: check chk:eums-bernoulli-polynomials
1. Compute $B_3(\frac14)$, and compare its sign with @lem:eums-sign.
2. What is $\tilde B_1(2.75)$, and what is $\tilde B_2(-0.5)$?
3. Put $x = \frac14$ and $n = 1$ in @eq:eums-fourier. Which known series do you get?
:::
