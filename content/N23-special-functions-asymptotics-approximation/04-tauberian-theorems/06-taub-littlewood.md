---
title: Littlewood's theorem again
---

## The kernel of the Abel means

In @sec:taub-opening we wrote the Abel means of a series as a convolution. Now we can treat them with Pitt's theorem. We only have to look at one Fourier transform.

::: proposition prop:taub-abel-kernel (The kernel of Abel's method) {lean="none: Mathlib has the gamma integral, and no Tauberian theorem that uses this kernel"}
Let $k(v) = e^{-v} \exp(-e^{-v})$ for $v \in \mathbb{R}$. Then $k > 0$, $\int_{\mathbb{R}} k \, dv = 1$, and
$$ \hat k(\xi) = \Gamma(1 + 2\pi i \xi) \ne 0 \qquad (\xi \in \mathbb{R}) . $$
:::

::: proof
We substitute $y = e^{-v}$. Then $dy = -y \, dv$ and $e^{-2\pi i v \xi} = y^{2\pi i \xi}$, so
$$ \int_{\mathbb{R}} k(v) \, e^{-2\pi i v \xi} \, dv = \int_0^\infty e^{-y} \, y^{2\pi i \xi} \, dy = \Gamma(1 + 2\pi i \xi) . $$
The integral converges absolutely, because $|y^{2\pi i \xi}| = 1$. For $\xi = 0$ it is 1. The gamma function has no zeros (@cor:gz-gamma-no-zeros).
:::

By @eq:gmfn-one-line the absolute value is
$$ |\hat k(\xi)| = \sqrt{\frac{2\pi^2 \xi}{\sinh 2 \pi^2 \xi}} \qquad (\xi \ne 0) . $$ {#eq:taub-abel-kernel-size}
It is never 0, but it decreases rapidly: the values at $\xi = \frac14, \frac12, 1$ are $0.266$, $0.0320$ and $0.000325$. @fig:taub-abel-kernel shows both functions.

::: figure fig:taub-abel-kernel {fig=n23-taub-abel-kernel width=0.95}
Left: the kernel $k(v) = e^{-v} \exp(-e^{-v})$ with its maximum $\frac1e$ at $v = 0$. Right: the absolute value of its transform, $|\Gamma(1 + 2\pi i \xi)|$, for $|\xi| \le 1$.
:::

## A second proof

::: proof (A second proof of @cor:taub-littlewood)
By the real and the imaginary part it is enough to treat real $a_n$ with $n |a_n| \le C$, where $C > 0$. Let $f(x) = \sum a_n x^n \to s$ as $x \to 1-$, let $s(t) = \sum_{0 \le n \le t} a_n$ for $t > 0$, and let $h(u) = s(e^u)$ for $u \in \mathbb{R}$. For $u < 0$ this is the constant $a_0$. We check the hypotheses of @thm:taub-pitt.

- *The mean has a limit.* By @eq:taub-abel-convolution, $(k * h)(\ln t) = f(e^{-1/t})$. This tends to $s = s \, \hat k(0)$ as $t \to \infty$.
- *The function $h$ is bounded.* The function $f$ is continuous on $[0, 1)$ and has a limit at 1, so $|f| \le M$ for some $M$. By @eq:taub-bounded-sums, $|s_N| \le M + 2C$ for all $N \ge 1$, and $|s_0| = |f(0)| \le M$.
- *The function $h$ is slowly decreasing.* We proved this after @eq:taub-slowly-sums, from $n a_n \ge -C$.
- *The transform $\hat k$ has no zero.* This is @prop:taub-abel-kernel.

So $h(u) \to s$ as $u \to \infty$, and this is $s_n \to s$.
:::

The proof used the bound $n |a_n| \le C$ from both sides at one place only, for the boundedness of $h$. If we know only $n a_n \ge -C$, then @eq:taub-bounded-sums does not apply, and another argument must show that $h$ is bounded. @exr:taub-lambert has such an argument for another method. The proof of @thm:taub-hardy-littlewood did not need this step.

## Other methods of summation

What do we gain, when we already know the theorem? Karamata's proof depends on the powers $x^n$. The new proof works for each kernel $k \in L^1(\mathbb{R})$ whose transform has no zero. As before, one needs that $s(t)$ is bounded and that $h$ is slowly decreasing. Here are three methods that give the value $s$ to a series if a mean of $s(t)$ tends to $s$.

| Method | mean at $t$ | kernel $k(v)$ | $\hat k(\xi)$ |
| --- | --- | --- | --- |
| arithmetic means | $\frac1t \int_0^t s(y) \, dy$ | $e^{-v}$ for $v \ge 0$, and 0 for $v < 0$ | $\frac{1}{1 + 2\pi i \xi}$ |
| Abel | $\frac1t \int_0^\infty s(y) e^{-y/t} \, dy$ | $e^{-v} \exp(-e^{-v})$ | $\Gamma(1 + 2\pi i \xi)$ |
| Lambert | @exr:taub-lambert | see there | $2\pi i \xi \, \Gamma(1 + 2\pi i \xi) \, \zeta(1 + 2\pi i \xi)$ for $\xi \ne 0$, and 1 for $\xi = 0$ |

The last row is a surprise: the zeta function appears, on the line where it has no zeros. The theorem for [[lambert-summability|Lambert's method]] is therefore as strong as the prime number theorem (@exr:taub-mobius-sum). General methods with a kernel are the subject of @sec:smby-kernel.

::: check chk:taub-littlewood
1. Verify the first row of the table: write $\frac1t \int_0^t s(y) \, dy$ as $(k * h)(\ln t)$ and compute $\hat k$.
2. A function $h$ is bounded and slowly decreasing, and $\int_{\mathbb{R}} e^{-v} \exp(-e^{-v}) h(x - v) \, dv \to 2$ as $x \to \infty$. What follows?
3. By @prop:taub-abel-kernel the transform at $\xi = 1$ is about $0.0003$ in absolute value. What does this mean for the Abel means of the function $h(u) = \cos 2 \pi u$?
:::
