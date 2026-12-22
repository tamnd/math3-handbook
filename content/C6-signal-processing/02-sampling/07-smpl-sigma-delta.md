---
title: One bit is enough
---

A quantizer with one bit knows only two values, $1$ and $-1$. If you round each sample of a quiet tone to one of them, almost nothing is left of it. Yet many converters for music work with one bit per sample, or with few. They take many more samples than the Nyquist rate asks for, and they remember their mistakes.

## Carry the error forward

You owe a friend $0.4$ coins every day, and you have only whole coins to give or to take. Each day you write down the debt. If it is at least $0$, you pay a coin, and otherwise you take a coin back. No day is exact, but the debt never gets large, so the mean over many days is $0.4$. A [[sigma-delta-modulation|sigma-delta converter]] does the same with the samples of a signal.

::: definition def:smpl-sigma-delta (Sigma-delta converter)
Let $x$ be a real signal with $|x[n]| \le 1$. **Sigma-delta modulation** produces from it bits $q[n] \in \{1, -1\}$ with a running error $u[n]$, the state, by the rule
$$ q[n] = \begin{cases} 1 & \text{if } u[n-1] + x[n] \ge 0 , \\ -1 & \text{if } u[n-1] + x[n] < 0 , \end{cases} \qquad u[n] = u[n-1] + x[n] - q[n] . $$ {#eq:smpl-sigma-delta}
:::

Compare it with rounding. The quantizer @eq:smpl-sigma-delta does not look at $x[n]$ but at $x[n]$ plus everything that the earlier bits left over. The two Greek letters stand for the sum in the state and for the difference $x[n] - q[n]$.

::: example ex:smpl-sigma-delta-constant (The constant 0.4)
Let $x[n] = 0.4$ for all $n$, with the state $u[0] = 0$. The first ten steps are

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $u[n-1] + x[n]$ | 0.4 | -0.2 | 1.2 | 0.6 | 0 | -0.6 | 0.8 | 0.2 | -0.4 | 1 |
| $q[n]$ | 1 | -1 | 1 | 1 | 1 | -1 | 1 | 1 | -1 | 1 |
| $u[n]$ | -0.6 | 0.8 | 0.2 | -0.4 | -1 | 0.4 | -0.2 | -0.8 | 0.6 | 0 |

There are seven bits $1$ and three bits $-1$. Their mean is $\frac{7 - 3}{10} = 0.4$, exactly the input. The state is $0$ again, so from now on the ten bits repeat.
:::

The state never left $[-1, 1]$. This is no accident.

::: lemma lem:smpl-sigma-delta-state (The state stays small)
Let $|x[n]| \le 1$ for all integers $n$, and let $|u[0]| \le 1$.

1. The rule @eq:smpl-sigma-delta for $n = 1, 2, 3, \dots$ gives $|u[n]| \le 1$ for all $n \ge 0$.
2. There are bits $q[n]$ and states $u[n]$ for all $n \le 0$ too, with $|u[n]| \le 1$ and $u[n] = u[n-1] + x[n] - q[n]$.
:::

The idea is one line. If $0 \le u[n-1] + x[n] \le 2$, then we subtract $1$ and land in $[-1, 1]$. If $-2 \le u[n-1] + x[n] < 0$, then we add $1$ and land in $[-1, 1)$. For part 2 we run the rule backward in time, with the bit chosen by the sign of $u[n] - x[n]$. @exr:smpl-sigma-delta-state asks for the proof.

## Filtering the bits

The bits do not look like the signal. But add the rule over $n = a + 1, \dots, b$. The states cancel in pairs, and
$$ \sum_{n=a+1}^{b} (x[n] - q[n]) = u[b] - u[a] , $$ {#eq:smpl-telescope}
which has the size at most $2$, however long the block is. So over a block of $L$ samples the mean of the bits differs from the mean of the signal by at most $\frac2L$. A smooth mean, which is a lowpass filter, does the same without the sharp ends of a block. The next theorem uses a kernel as in @prop:smpl-fast-kernel.

::: theorem thm:smpl-sigma-delta (Error of the filtered bits)
Let $g_1$ be a continuously differentiable function on $\mathbb{R}$ such that $g_1$ and $g_1'$ are integrable, $\hat g_1(\xi) = 1$ for $|\xi| \le \frac12$ and $\hat g_1(\xi) = 0$ for $|\xi| \ge \frac32$. Let $f$ be real, continuous and band-limited to $[-\frac W2, \frac W2]$, and let $F = \lambda W$ with $\lambda \ge 2$. Let the samples $x[n] = f(\frac nF)$ satisfy $|x[n]| \le 1$, with bits $q[n]$ and states $u[n]$ for all $n \in \mathbb{Z}$ as in @lem:smpl-sigma-delta-state. Then for every real $t$
$$ \Big| f(t) - \frac1\lambda \sum_{n \in \mathbb{Z}} q[n]\, g_1\Big( Wt - \frac n\lambda \Big) \Big| \le \frac C\lambda \quad \text{with } C = \int_{-\infty}^{\infty} |g_1'(s)| \, ds . $$ {#eq:smpl-sigma-delta-error}
:::

::: proof
Let $g(t) = W g_1(Wt)$. Then $\hat g(\xi) = \hat g_1(\frac \xi W)$ is $1$ for $|\xi| \le \frac W2$ and $0$ for $|\xi| \ge \frac{3W}{2}$. Since $\lambda \ge 2$, $F - \frac W2 \ge \frac{3W}{2}$, so $g$ is a kernel for @prop:smpl-fast-kernel. Write $G_n = g_1(Wt - \frac n\lambda)$. Then @eq:smpl-kernel-series says that $f(t) = \frac1\lambda \sum_n x[n]\, G_n$.

The function $g_1$ is integrable with an integrable derivative. So it tends to $0$ at both ends, and $\sum_n |G_n| \le \lambda \int |g_1| + \int |g_1'| < \infty$. To see the last inequality, compare each $G_n$ with the mean of $g_1$ over the interval between $Wt - \frac{n+1}{\lambda}$ and $Wt - \frac n\lambda$. All the series below converge absolutely. By @eq:smpl-sigma-delta,
$$ f(t) - \frac1\lambda \sum_n q[n]\, G_n = \frac1\lambda \sum_n (u[n] - u[n-1])\, G_n = \frac1\lambda \sum_n u[n]\, (G_n - G_{n+1}) . $$
In the last step we moved the index in the sum of $u[n-1]\, G_n$ by one. Now $|u[n]| \le 1$, and $|G_n - G_{n+1}|$ is at most the integral of $|g_1'|$ over the interval between $Wt - \frac{n+1}{\lambda}$ and $Wt - \frac n\lambda$. These intervals cover the line one time, so the sum of the integrals is $C$.
:::

The constant depends on the kernel and on nothing else. It is the same for all signals and for all $\lambda \ge 2$. The proof is summation by parts, and it shows what the state does. The error $x[n] - q[n]$ is not small, but it is the difference of a bounded sequence, and a slow filter makes such differences small.

We use the kernel $g_1(s) = 2 \operatorname{sinc}(2s) \operatorname{sinc}(s)$, which is part 2 of @prop:smpl-fast-kernel for $W = 1$ and $F = 2$. Its transform falls along straight lines from $1$ at $\frac12$ to $0$ at $\frac32$. Both $g_1$ and $g_1'$ fall like $\frac{1}{s^2}$, so they are integrable. A numerical integral gives $C = 5.298$.

::: algorithm alg:smpl-sigma-delta (Conversion to bits and back)
1. input: samples $x[n]$ with $|x[n]| \le 1$, taken at $\lambda \ge 2$ times the Nyquist rate, and a state $u$ with $|u| \le 1$.
2. For each $n$ in order, compute $v = u + x[n]$. Set $q[n] = 1$ if $v \ge 0$ and $q[n] = -1$ if $v < 0$. Replace $u$ by $v - q[n]$.
3. To get the signal at the time $t$, add the numbers $q[n]\, g_1(Wt - \frac n\lambda)$ and divide by $\lambda$.
4. output: the bits, and values with an error of at most $\frac C\lambda$ plus the part of the sum that is left out.
:::

```go file=examples/C6/sampling/sigmadelta.go region=sigmadelta
q = make([]float64, len(f))
u = make([]float64, len(f))
state := u0
for n, x := range f {
    v := state + x
    q[n] = 1
    if v < 0 {
        q[n] = -1
    }
    state = v - q[n]
    u[n] = state
}
return q, u
```

@fig:smpl-sigma-delta shows the method on the function $f(t) = 0.8 \operatorname{sinc}(t) - 0.5 \operatorname{sinc}(t - 2)$, which is band-limited to $[-\frac12, \frac12]$ and has $|f| < 0.82$. Our program samples it on $[-30, 30]$ at the rate $\lambda$, starts with the state $0$ at $t = -30$, and measures the largest error on $[-4, 4]$:

| $\lambda$ | 8 | 16 | 32 | 64 | 128 |
| --- | --- | --- | --- | --- | --- |
| largest error | 0.2126 | 0.0832 | 0.0264 | 0.0081 | 0.0051 |
| bound $C/\lambda$ | 0.6623 | 0.3311 | 0.1656 | 0.0828 | 0.0414 |

The errors are well below the bound. The proof lets every state be as bad as possible, and real states change their sign often, so much of the error cancels.

::: figure fig:smpl-sigma-delta {fig=c6-smpl-sigma-delta width=0.95}
(a) The function $f(t) = 0.8 \operatorname{sinc}(t) - 0.5 \operatorname{sinc}(t - 2)$ and the bits of its samples at $\lambda = 16$, drawn as dots at $1$ and $-1$. Where $f$ is large, most bits are $1$. (b) The same function (dashed) and the filtered bits (solid). The largest error is $0.083$.
:::

## What the memory gains

Compare with the noise of @thm:smpl-dither at the higher rate. White noise spreads its energy evenly over all frequencies up to $\frac F2$. The filter keeps the part $\frac1\lambda$ of them, so the noise that is left has an amplitude proportional to $\frac{1}{\sqrt\lambda}$. The sigma-delta converter reaches $\frac1\lambda$ with a proof, and this even for one bit. The gain comes from the shape of its error. The spectrum of $u[n] - u[n-1]$ is that of $u$ times $1 - e^{-i\omega}$, and this factor is small at the low frequencies, where the signal is. The error is pushed up to the high frequencies, and there the filter removes it. This is called noise shaping. A second state gives a factor $(1 - e^{-i\omega})^2$ and an error of order $\lambda^{-2}$ (@exr:smpl-second-order).

::: pitfall pit:smpl-idle-tones
The error of a sigma-delta converter is not random. For the constant $0.4$ the bits repeat after $10$ steps (@ex:smpl-sigma-delta-constant), so they contain a tone at $\frac{F}{10}$. A constant close to $0$ gives a long period and a tone at a low frequency, which the filter does not remove. It is weak, but one can sometimes hear it in silence. Dither helps here too.
:::

::: check chk:smpl-sigma-delta
1. Compute the first eight bits for the constant $\frac12$ with $u[0] = 0$. What is their mean?
2. How large must $\lambda$ be for a guaranteed error of at most $0.01$ with the kernel of this section?
3. Why does the lemma fail if $x[n] = 1.1$ for all $n$?
:::
