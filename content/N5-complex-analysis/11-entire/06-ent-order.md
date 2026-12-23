---
title: The order of an entire function
---

By @prop:cif-polynomial-growth, an entire function with $|f(z)| \le C |z|^d$ for large $|z|$ is a polynomial. Every other entire function grows faster than each power of $|z|$. The scale for this growth is $e^{|z|^{\lambda}}$, and the right exponent $\lambda$ is the order. Throughout, $M(r) = \max_{|z| = r} |f(z)|$.

## The order

::: definition def:ent-order (Order of an entire function)
An entire function $f$ has **finite order** when there is a $\lambda \ge 0$ with
$$ M(r) \le e^{r^{\lambda}} \qquad \text{for all large } r . $$
The lower bound $\rho$ of all such $\lambda$ is the **order of an entire function** $f$. If no $\lambda$ exists, $f$ has the order $\rho = \infty$.
:::

::: lean def:ent-order
:::

For $f$ not constant, $M(r) \to \infty$ by [[liouville-theorem]], and the order is
$$ \rho = \limsup_{r \to \infty} \frac{\log \log M(r)}{\log r} . $$ {#eq:ent-order-limsup}
Indeed, $M(r) \le e^{r^{\lambda}}$ says that $\log \log M(r) \le \lambda \log r$. So the order is the slope of $\log \log M(r)$ against $\log r$ for large $r$, as @fig:ent-order shows.

::: proposition prop:ent-order-examples (Orders of some entire functions) {lean="none: needs a separate growth estimate for each of the functions; the proof is long"}
1. A polynomial has the order $0$.
2. For each integer $k \ge 1$, the function $e^{z^k}$ has the order $k$. The functions $\sin z$ and $\cos z$ have the order $1$.
3. The function $\cos \sqrt{z} = \sum_{n \ge 0} \frac{(-1)^n z^n}{(2n)!}$ is entire and has the order $\frac{1}{2}$.
4. The function $e^{e^z}$ has the order $\infty$.
:::

::: proof
1. If $|p(z)| \le C r^d$ on $|z| = r$, then $\log \log M(r) \le \log(\log C + d \log r)$, which divided by $\log r$ tends to $0$.

2. On $|z| = r$, $|e^{z^k}| = e^{\operatorname{Re} z^k} \le e^{r^k}$, with equality at $z = r$. So $M(r) = e^{r^k}$ and $\rho = k$. For the sine, $|\sin z| \le \frac{1}{2}(|e^{iz}| + |e^{-iz}|) \le e^{r}$ on $|z| = r$. At $z = ir$, $|\sin z| = \sinh r \ge e^{r}/4$ for $r \ge 1$. This is larger than $e^{r^{\lambda}}$ for $\lambda < 1$ and large $r$, so $\rho = 1$. The cosine is the same.

3. The series has the radius $\infty$, so the function is entire. On $|z| = r$ it is at most $\sum r^n/(2n)! = \cosh \sqrt{r} \le e^{\sqrt{r}}$. At $z = -r$ every term is positive, and the value is $\cosh \sqrt{r} \ge e^{\sqrt{r}}/2$. So $\rho = \frac{1}{2}$, as in part 2.

4. At $z = r$ the value is $e^{e^{r}}$, which is larger than $e^{r^{\lambda}}$ for each $\lambda$ and large $r$.
:::

::: figure fig:ent-order {fig=n5-ent-order width=0.52}
The values $\log \log M(r)$ against $\log r$ for $e^z$, $\sin z$ and $\cos \sqrt{z}$, for $e \le r \le e^5$. The first two have the slope $1$ and the third has the slope $\frac{1}{2}$. At $r = 100$ the three values are $4.605$, $4.598$ and $2.231$.
:::

There are entire functions of each order $\rho \in [0, \infty]$. A transcendental function can have the order $0$: the product $\prod_{n \ge 1} (1 - z/2^n)$ is one (@exr:ent-zeros-order). Order is not changed by sums and products of functions of smaller order (@exr:ent-order-sum-product).

## Zeros and growth

Jensen's formula bounds the zeros of a function of finite order.

::: definition def:ent-exponent-convergence (Exponent of convergence)
Let $a_1, a_2, \dots$ be nonzero complex numbers with $|a_n| \to \infty$. The **exponent of convergence** $\lambda$ of the sequence is the lower bound of the numbers $s > 0$ with $\sum_n |a_n|^{-s} < \infty$. It is $\infty$ when there are no such $s$, and $0$ when the sequence is finite.
:::

::: lean def:ent-exponent-convergence
:::

The exponent of convergence of the zeros of $\sin z$, the points $k\pi$ with $k \ne 0$, is $1$. The zeros $((k + \frac{1}{2})\pi)^2$ of $\cos \sqrt{z}$ have the exponent $\frac{1}{2}$, since $\sum k^{-2s}$ converges exactly when $s > \frac{1}{2}$. The numbers $\log n$ have the exponent $\infty$.

::: proposition prop:ent-zero-count (Zeros of functions of finite order) {lean="none: needs a count of the zeros by the formula of Jensen and a sum by parts; the proof is long"}
Let $f$ be entire of finite order $\rho$ with $f(0) \ne 0$, and let $a_1, a_2, \dots$ be its zeros, repeated by their orders. Let $\varepsilon > 0$. Then:

1. $n(r) \le r^{\rho + \varepsilon}$ for all large $r$;
2. $\sum_n |a_n|^{-s} < \infty$ for each $s > \rho$.

So the exponent of convergence of the zeros is at most $\rho$.
:::

::: proof
1. Take $\lambda = \rho + \frac{\varepsilon}{2}$, so $M(2r) \le e^{(2r)^{\lambda}}$ for large $r$. The function $n$ increases, so $\int_r^{2r} \frac{n(t)}{t} \, dt \ge n(r) \log 2$. By @eq:ent-jensen-counting with radius $2r$,
$$ n(r) \log 2 \le \int_0^{2r} \frac{n(t)}{t} \, dt \le \log M(2r) - \log |f(0)| \le (2r)^{\lambda} - \log |f(0)| . $$
For large $r$ the right side is less than $r^{\rho + \varepsilon} \log 2$.

2. Take $\varepsilon$ with $\rho + \varepsilon < s$. The zeros with $2^j \le |a_n| < 2^{j+1}$ are at most $n(2^{j+1}) \le 2^{(j + 1)(\rho + \varepsilon)}$ for large $j$, and each has $|a_n|^{-s} \le 2^{-js}$. So their part of the sum is at most $2^{\rho + \varepsilon} \, 2^{-j(s - \rho - \varepsilon)}$, the terms of a convergent geometric series. The finitely many zeros in $D(0, 1)$ add a finite amount.
:::

@fig:ent-counting shows the counting function of $\sin z$. It grows like $\frac{2r}{\pi}$, the first power of $r$, as the order $1$ allows.

::: figure fig:ent-counting {fig=n5-ent-counting width=0.52}
The counting function $n(r)$ of the zeros $k\pi$ of $\sin z$, a step function with jumps of $2$ at $\pi, 2\pi, 3\pi, \dots$, and the line $\frac{2r}{\pi}$, for $0 \le r \le 20$. At $r = 20$, $n(20) = 13$ and $\frac{40}{\pi} = 12.73$.
:::

The bound $\lambda \le \rho$ can be strict: $e^{z}$ has the order $1$ and no zeros, so $\lambda = 0$. The next section shows that $\lambda < \rho$ is possible only when $\rho$ is an integer.

::: check chk:ent-order
1. Find the orders of $z^3 e^{2z}$, $e^{z^2} + z$ and $\sin(z^2)$.
2. Find the exponent of convergence of the sequences $n^2$, $n^{1/3}$ and $2^n$.
3. An entire function $f$ with $f(0) = 1$ has $M(r) \le e^{r^2}$ for all $r$. Show that $f$ has at most $4r^2/\log 2$ zeros in $D(0, r)$.
:::
