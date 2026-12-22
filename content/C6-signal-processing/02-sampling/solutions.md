---
title: Solutions
---

## Check yourself

::: answer chk:smpl-opening
1. They are the numbers $|1 - 8j|$ and $1 + 8j$ in kHz: $1, 7, 9, 15, 17, 23, 25$.
2. The rest of $12000$ modulo $8000$ is $4000 = \frac F2$. The samples are $\sin(3\pi n) = 0$. The recorder stores silence.
3. $49 - 2 \cdot 24 = 1$, and this is in $(-12, 12]$. The wheel seems to turn forward, once per second.
:::

::: answer chk:smpl-spectrum
1. The copies moved by $\pm 5000$ reach from $5000 - 3000 = 2000$ outward. So the sum can be wrong for $2000 \le |\xi| \le 2500$.
2. The copies have the width $W$ and the distance $2W$, so the gaps have the width $W$.
3. $\sum_n (-1)^n e^{-\pi n^2} = \sum_k e^{-\pi(k + 1/2)^2}$. The value is $0.9136$. On the right two terms are enough, $2e^{-\pi/4} = 0.9119$, and the next two add $0.0017$.
:::

::: answer chk:smpl-space
1. The functions $\operatorname{sinc}(t)$ and $\operatorname{sinc}(t - 3)$ are orthogonal, so the first integral is $0$. For $F = 2$ and $n = 0$ the norm of $\sqrt2 \operatorname{sinc}(2t)$ is $1$, so the second integral is $\frac12$.
2. Yes, $\operatorname{sinc}(t)$. It is the only one, because the samples are the coefficients in a complete orthonormal system.
3. Both are $0$. The two errors are equal here, although no filter was used.
:::

::: answer chk:smpl-oversampling
1. For $\lambda = 4$ the factor is $\sqrt{4/3} = 1.155$. For $\lambda = \frac{10}{9}$ it is $\sqrt{10} = 3.16$.
2. Yes. The sizes $|\operatorname{sinc}(\frac n2)| = \frac{2}{\pi|n|}$ over odd $n$ have an infinite sum. Errors of size $\varepsilon$ with the signs of $\operatorname{sinc}(\frac n2)$ add up without a bound. A smoother $\hat g$ in the proof of @thm:smpl-missing repairs this.
3. For an infinite $E$ the function $V$ is no longer a polynomial up to a factor. It can be $0$ on the whole set $\frac\pi\lambda < |\omega| \le \pi$ without $v = 0$. For example, let $E$ be all integers and $v$ the samples of $f$.
:::

::: answer chk:smpl-hold
1. At the multiples $kF$ with $k \ne 0$. A constant stays the same constant, and all copies of its frequency $0$ fall on zeros of the factor.
2. The loss is twice that of the hold in decibels, $2 \cdot 0.224 = 0.45$ dB.
3. It is divided by $4$.
:::

::: answer chk:smpl-quantization
1. The step is $\frac{2}{4096} = 0.000488$ volt, and the largest error is half of it, $0.000244$ volt.
2. It loses $20 \log_{10} 2 = 6.02$ dB, because the error stays the same.
3. Without dither the output is $0$, and the error is always $-0.3\, \Delta$. With subtracted dither the error is uniform on $(-\frac\Delta2, \frac\Delta2]$.
:::

::: answer chk:smpl-sigma-delta
1. The bits are $1, 1, -1, 1, 1, 1, -1, 1$ with the states $-\frac12, -1, \frac12, 0$ and then the same again. The mean is $\frac{6 - 2}{8} = \frac12$.
2. $\frac{5.298}{\lambda} \le 0.01$ needs $\lambda \ge 529.8$. The real error is smaller at much lower rates.
3. Each step adds $x[n] - q[n] \ge 1.1 - 1 = 0.1$ to the state. So the state grows without a bound. A bit cannot pay more than $1$ per step.
:::

::: answer chk:smpl-irregular
1. $B = 10$ and $\frac aB = 3$ is an integer, so the rate is $20$ kHz. Since $33 - 40 = -7$, the tone folds to $7$ kHz.
2. $W = 10$ and $\delta W = \frac12$. Since $2^{-10} = 0.00098$, ten steps are enough.
3. The function $h - h(t_j)$ would be $0$ at the left end of an interval of length up to $\delta$. After the reflection the interval has the length $2\delta$, so the factor would be $2\delta W$. The method would need gaps below $\frac{1}{2W}$.
:::

::: answer chk:smpl-rate
1. $\cos(\frac{3\pi \cdot 2n}{4}) = \cos(\frac{3\pi n}{2}) = \cos(\frac{\pi n}{2})$. The tone folds, because $\frac{3\pi}{4} > \frac\pi2$.
2. $\frac{32000}{48000} = \frac23$, so $L = 2$ and $M = 3$. The band ends at the smaller of $24000$ and $16000$ Hz, which is $16000$ Hz.
3. The result is $1$ for even $n$ and $0$ for odd $n$. This is $\frac12 + \frac12 \cos(\pi n)$, a constant and the fastest tone.
:::

## Solutions

::: solution exr:smpl-five-thousand
Here $r = 5000 > 4000$, so $\nu_0 = 3000$ and $s = -1$. You hear $3000$ Hz, and the samples are those of $-\sin(2\pi \cdot 3000\, t)$. For $n = 0, 1, 2$ both lists are $0$, $\sin(\frac{5\pi}{4}) = -\sin(\frac{3\pi}{4}) = -0.7071$ and $\sin(\frac{5\pi}{2}) = -\sin(\frac{3\pi}{2}) = 1$.
:::

::: solution exr:smpl-eighty-decibels
We need $6.02\, B + 1.76 \ge 80$, so $B \ge 12.995$. This gives $B = 13$, with the ratio $6.0206 \cdot 13 + 1.7609 = 80.03$ dB.
:::

::: solution exr:smpl-every-second
1. $w[n] = \frac12(1 + (-1)^n)$, and $(-1)^n = e^{-i\pi n}$. So the transform is $\frac12 \sum_n x[n]\, e^{-in\omega} + \frac12 \sum_n x[n]\, e^{-in(\omega + \pi)}$.
2. The second term is $0$ for $|\omega| < \frac\pi2$, because then $\omega + \pi$ is at a distance of more than $\frac\pi2$ from every multiple of $2\pi$. The ideal filter with the gain $2$ for $|\omega| < \frac\pi2$ and $0$ elsewhere gives $\hat x(\omega)$ back.
:::

::: solution exr:smpl-radio-band
$B = 20$ and $\frac aB = 4.4$, so $m = 4$. The rate is $\frac{2 \cdot 108}{5} = 43.2$ MHz, for the wider band from $\frac45 \cdot 108 = 86.4$ to $108$ MHz. Since $100 - 2 \cdot 43.2 = 13.6 < 21.6$, the station folds to $13.6$ MHz.
:::

::: solution exr:smpl-folding
*Part 1.* $2\pi(\nu - jF)\frac nF = 2\pi\nu\frac nF - 2\pi jn$. The cosine has the period $2\pi$ and is even.

*Part 2.* Let $q = \lfloor \nu/F \rfloor$, so $\nu = qF + r$. If $r \le \frac F2$, take $j = q$, and $|\nu - jF| = r$. If $r > \frac F2$, take $j = q + 1$, and $|\nu - jF| = F - r < \frac F2$. So $\nu_0$ has the form that we want.

Let $|\nu - jF|$ and $|\nu - kF|$ both be in $[0, \frac F2]$ with $j \ne k$. By the triangle inequality $F \le |j - k| F \le |\nu - jF| + |\nu - kF| \le F$. So equality holds everywhere, and both numbers are $\frac F2$. Hence the value is unique, also when two integers $j$ give it. The value $0$ belongs to one $j$ only.

*Part 3.* If $r \le \frac F2$, then $\nu = qF + \nu_0$, and $\sin(2\pi\nu\frac nF) = \sin(2\pi qn + 2\pi\nu_0\frac nF) = \sin(2\pi\nu_0\frac nF)$. If $r > \frac F2$, then $\nu = (q + 1)F - \nu_0$, and the same step gives $\sin(-2\pi\nu_0\frac nF)$. For $\nu_0 = 0$ all values are $0$, and for $\nu_0 = \frac F2$ they are $\sin(\pi n) = 0$.

*Part 4.* Take $n = 1$. The angle $\frac{2\pi\nu_0}{F}$ is in $[0, \pi]$, where the cosine is strictly decreasing. So different $\nu_0$ give different samples.
:::

::: solution exr:smpl-folded-phase
1. By the proof of @prop:smpl-folding, $2\pi\nu\frac nF = 2\pi s\nu_0\frac nF$ plus a multiple of $2\pi$. So $\cos(2\pi\nu\frac nF + \varphi) = \cos(2\pi s\nu_0\frac nF + \varphi) = \cos(2\pi\nu_0\frac nF + s\varphi)$, because the cosine is even and $s = \pm1$. With $\varphi = -\frac\pi2$ the left side is a sine, and the right side is $\cos(2\pi\nu_0\frac nF - s\frac\pi2) = s\sin(2\pi\nu_0\frac nF)$.
2. The samples of the second sine are those of $-\sin(2\pi \cdot 3000\, t)$. All samples of the sum are $0$, although the sound is loud.
3. The samples are $\cos(\pi n + \varphi) = (-1)^n \cos\varphi$. They give $\cos\varphi$ and nothing more. In particular $\varphi$ and $-\varphi$ look the same, and $\varphi = \frac\pi2$ gives silence.
:::

::: solution exr:smpl-hold
1. The transform is $\int_{n/F}^{(n+1)/F} e^{-2\pi it\xi} \, dt$. The interval has the middle point $\frac{n + 1/2}{F}$, so the value is $e^{-2\pi i(n + 1/2)\xi/F}$ times $\int_{-1/(2F)}^{1/(2F)} e^{-2\pi it\xi} \, dt = \frac1F \operatorname{sinc}(\frac \xi F)$. Multiply by $x[n]$ and add. The sum of the $L^1$ norms is $\frac1F \sum_n |x[n]| < \infty$, so we may add the transforms term by term. The sum of $x[n]\, e^{-2\pi in\xi/F}$ is $\hat x(\frac{2\pi\xi}{F})$.
2. The function $\Lambda(s)$ is $1 - |s|$ for $|s| \le 1$ and $0$ elsewhere. The sum has the value $x[n]$ at $\frac nF$, and it is linear between, so it is $Lx$. The transform of $\Lambda$ is $\operatorname{sinc}(\xi)^2$, and that of $\Lambda(Ft - n)$ is $\frac1F e^{-2\pi in\xi/F} \operatorname{sinc}(\frac \xi F)^2$. Add as before.
3. Since $a < t < b$, the factor $(t - a)(t - b)$ is not $0$, and $c$ exists. The function $\varphi$ is $0$ at $a$, $t$ and $b$. By Rolle's theorem $\varphi'$ has a zero in $(a, t)$ and one in $(t, b)$, so $\varphi''$ has a zero $\tau$ between them. On $[a, b]$, $\varphi'' = f'' - 2c$, so $c = \frac12 f''(\tau)$. Hence
$$ |f(t) - Lx(t)| = \frac12 |f''(\tau)|\, (t - a)(b - t) \le \frac M2 \cdot \frac{1}{4F^2} = \frac{M}{8F^2} , $$
because the product $(t - a)(b - t)$ is largest in the middle of the interval.
:::

::: solution exr:smpl-lost-sample-three
1. By @eq:smpl-one-lost, $f(0) = \frac12 \sum_{n \ne 0} \operatorname{sinc}(\frac n3) f(n)$. The factor is $0$ for the multiples of $3$.
2. The function has the right band, because $\operatorname{sinc}(\frac t6)^2$ has a triangle on $[-\frac16, \frac16]$ as its transform. The values are

| $n$ | 1 | 2 | 4 | 5 |
| --- | --- | --- | --- | --- |
| $\operatorname{sinc}(\frac n3)$ | 0.8270 | 0.4135 | -0.2067 | -0.1654 |
| $f(n)$ | 0.9119 | 0.6839 | 0.1710 | 0.0365 |

The terms $n$ and $-n$ are equal, so the factor $\frac12$ cancels. The terms $|n| \le 2$ give $0.7541 + 0.2828 = 1.0369$, and those with $|n| \le 5$ give $0.9955$. The exact value is $1$.
:::

::: solution exr:smpl-downsampling
The sums converge absolutely, so we may change their order:
$$ \frac1M \sum_{j=0}^{M-1} \hat x\Big( \frac{\omega + 2\pi j}{M} \Big) = \sum_k x[k]\, e^{-ik\omega/M} \cdot \frac1M \sum_{j=0}^{M-1} e^{-2\pi ijk/M} . $$
If $M$ divides $k$, all terms of the inner sum are $1$, and the mean is $1$. If not, it is a geometric sum with the quotient $z = e^{-2\pi ik/M} \ne 1$ and $z^M = 1$, so it is $\frac{z^M - 1}{z - 1} = 0$. Only $k = Mn$ is left, and the result is $\sum_n x[Mn]\, e^{-in\omega}$.

For the example $\hat x(\omega) = \frac{1}{1 - ae^{-i\omega}}$. Put $z = e^{-i\omega/2}$. The formula gives $\frac12 \big( \frac{1}{1 - az} + \frac{1}{1 + az} \big) = \frac{1}{1 - a^2z^2} = \frac{1}{1 - a^2e^{-i\omega}}$. This is the transform of $x[2n] = (a^2)^n$, as it must be.
:::

::: solution exr:smpl-exchange-rates
The left side at $n$ is $(\uparrow_L x)[Mn]$. It is $x[\frac{Mn}{L}]$ if $L$ divides $Mn$, and $0$ otherwise. The right side is $(\downarrow_M x)[\frac nL] = x[\frac{Mn}{L}]$ if $L$ divides $n$, and $0$ otherwise. If $L$ and $M$ have no common divisor greater than $1$, then $L$ divides $Mn$ exactly when it divides $n$, and the two sides agree.

Let $d > 1$ divide both, and take $n = \frac Ld$. Then $L$ divides $Mn = \frac Md L$ but not $n$. The left side is $x[\frac Md]$, and the right side is $0$. So they differ for some $x$. For $L = M = 2$ the left side is $x$, and the right side is $x$ with $0$ at all odd times.
:::

::: solution exr:smpl-sigma-delta-state
1. Let $v = u[n-1] + x[n]$. Then $|v| \le 2$. If $0 \le v \le 2$, then $q[n] = 1$ and $u[n] = v - 1 \in [-1, 1]$. If $-2 \le v < 0$, then $q[n] = -1$ and $u[n] = v + 1 \in [-1, 1)$. By induction from $u[0]$ this proves the first part of the lemma.
2. Let $y = u[n] - x[n]$, so $|y| \le 2$. We need $u[n-1] = y + q[n]$. Put $q[n] = -1$ if $y \ge 0$ and $q[n] = 1$ if $y < 0$. In both cases $|u[n-1]| \le 1$, as in the first part, and $u[n] = u[n-1] + x[n] - q[n]$. Start with $u[0]$ and go down through $n = 0, -1, -2, \dots$. This gives all states and bits for $n \le 0$.
3. By the construction $u[n-1] + x[n] = u[n] + q[n]$. If $q[n] = 1$, this is at least $0$, as the rule asks. If $q[n] = -1$, it is $u[n] - 1$, which is negative unless $u[n] = 1$. So the only exception is $u[n] = 1$. Then $v = 0$, and the rule takes the bit $1$, but the backward step takes $-1$. The lemma and @thm:smpl-sigma-delta use only the equation for the states, so the exception does no harm.
:::

::: solution exr:smpl-nyquist-loss
1. Choose any numbers $c_n$ for $n \in E$. The function $\sum_{n \in E} c_n \operatorname{sinc}(Ft - n)$ is band-limited to $[-\frac F2, \frac F2]$. Its samples are $c_n$ for $n \in E$ and $0$ for all other $n$. Add it to $f$. The known samples do not change, and the lost ones change by any amount that we want.
2. Since $f$ is integrable, $\hat f$ is continuous. It is $0$ for almost every $|\xi| > \frac F2$, so $\hat f(\frac F2) = 0$ by continuity. Since the samples have a finite sum of sizes, $\hat x$ is continuous too. By @thm:smpl-spectrum, part 2, $\hat x(\omega) = F\hat f(\frac{F\omega}{2\pi})$ for almost every $\omega \in [-\pi, \pi]$, and so for every such $\omega$. At $\omega = \pi$ this gives $\sum_n x[n](-1)^n = 0$. If one sample is lost, solve this equation for it.
3. The function is
$$ \frac{\sin \pi t}{\pi} \Big( \frac1t - \frac{1}{t - 1} \Big) = -\frac{\sin \pi t}{\pi t(t - 1)} . $$
It is continuous and falls like $\frac{1}{t^2}$, so it is integrable. Its samples at the rate $1$ are $1$ at $n = 0$ and $n = 1$ and $0$ elsewhere, and their sum with the signs $(-1)^n$ is $0$, as it must be. So this function and the function $0$ agree at all $n$ except $0$ and $1$.
:::

::: solution exr:smpl-constant-input
1. All outputs are equal, so the mean is $Q(x) = m\Delta$ for $\theta < \frac12$ and $(m + 1)\Delta$ for $\theta \ge \frac12$. It equals $x$ only for $\theta = 0$. More measurements do not help.
2. Put $U = \frac D\Delta + \frac12$, which is uniform on $[0, 1)$. Then $Q(x + D) = \Delta\lfloor m + \theta + U \rfloor = \Delta(m + \lfloor \theta + U \rfloor)$. The last floor is $1$ if $U \ge 1 - \theta$, which has the probability $\theta$, and it is $0$ otherwise. So the mean is $\Delta(m + \theta) = x$, and the variance is $\theta(1 - \theta)\Delta^2$.
3. The variance of the mean of $N$ outputs is $\frac{\theta(1 - \theta)\Delta^2}{N} \le \frac{\Delta^2}{4N}$, with equality for $\theta = \frac12$. The standard deviation is at most $\frac{\Delta}{2\sqrt N}$, so $N = 2500$. With subtracted dither the variance is $\frac{\Delta^2}{12N}$ for every $x$, and $\frac{10000}{12} = 833.3$ gives $N = 834$.
:::

::: solution exr:smpl-bad-folding
1. The function $\psi(\xi - k)$ is $0$ outside $[k - \frac12, k + \frac12]$. So for $k \ge 1$ the transform of $f_M$ is $0$ in $[-\frac12, \frac12]$ up to a null set, and $P_1 f_M = 0$. The $M$ pieces do not overlap, so $\lVert f_M \rVert^2 = M\lVert \psi \rVert^2$.
2. Let $g$ be the function with $\hat g = \psi$. Then $f_M(t) = g(t) \sum_{k=1}^{M} e^{2\pi ikt}$, and $f_M(n) = M g(n)$ for integers $n$. Since $g \in \mathcal{B}_1$, its sampling series is $g$. So $Sf_M = Mg$, with the norm $M\lVert \psi \rVert$.
3. The spectra of $f_M$ and $Mg$ do not overlap, so
$$ \lVert f_M - Sf_M \rVert^2 = M\lVert \psi \rVert^2 + M^2\lVert \psi \rVert^2 = (1 + M)\, \lVert f_M \rVert^2 . $$
The $M$ pieces fold to the same place, and there their amplitudes add, not their energies. For a real function use $k = \pm1, \dots, \pm M$ and a real even $\psi$. The factor is then $\sqrt{1 + 2M}$.
:::

::: hint exr:smpl-second-order
1. $u[n] = v[n] - v[n-1]$. Take the difference of this at $n$ and $n - 1$.
2. Do the summation by parts twice, with $h = \frac1\lambda$ and $G_n = g_1(Wt - nh)$. The second difference $G_n - 2G_{n+1} + G_{n+2}$ is the integral of $g_1''$ against a triangle of height $h$ on an interval of length $2h$. For all $n$ together the triangles add up to the constant $h$. So the sum of the sizes is at most $h\int |g_1''|$. The factor $\frac1\lambda$ in front of the series gives the second $h$.
3. Watch the pair $(u[n], v[n])$ as a point in the plane. As long as the bit stays the same and the input is constant, the point moves along a parabola. Look for a region that no step can leave, first with a program for a constant input.
:::

::: hint exr:smpl-landau
Let $A$ be the operator that keeps the frequencies in $T$, then the times in an interval $I$ of length $R$, then the frequencies in $T$ again. Its trace is $|T|R$. Show that the sum of the squares of its eigenvalues is $|T|R$ minus a term that is small against $R$. So about $|T|R$ eigenvalues are close to $1$, and almost all the others are close to $0$. If there are fewer sample times near $I$ than eigenvalues close to $1$, a combination of the eigenfunctions is $0$ at all these times. Its energy is almost all in $I$, and its samples are very small. This contradicts stability.
:::

::: solution exr:smpl-sigma-delta-run
The program is in `examples/C6/sampling/sigmadelta.go`, and the table in @sec:smpl-sigma-delta has the results: $0.2126$, $0.0832$, $0.0264$, $0.0081$ and $0.0051$. Another grid of times $t$ changes the last digit. With the sign of each sample and no memory, the errors are $1.2207$, $1.2133$, $1.2113$, $1.2108$ and $1.2105$. They do not get small when the rate grows. The bits then describe the function that is $1$ where $f \ge 0$ and $-1$ elsewhere, which has forgotten how large $f$ is.
:::

::: solution exr:smpl-lean
```lean
import Mathlib

theorem smpl_sinc_le_one (x : ℝ) : |Real.sinc x| ≤ 1 :=
  Real.abs_sinc_le_one x

theorem smpl_sinc_zero : Real.sinc 0 = 1 :=
  Real.sinc_zero

theorem smpl_sinc_int (n : ℤ) (hn : n ≠ 0) : Real.sinc (Real.pi * n) = 0 := by
  have h : Real.pi * n ≠ 0 :=
    mul_ne_zero Real.pi_ne_zero (Int.cast_ne_zero.mpr hn)
  rw [Real.sinc_of_ne_zero h, mul_comm, Real.sin_int_mul_pi, zero_div]
```

Mathlib proves the first bound from $|\sin x| \le |x|$. The third statement uses the definition of `Real.sinc` away from $0$.
:::
