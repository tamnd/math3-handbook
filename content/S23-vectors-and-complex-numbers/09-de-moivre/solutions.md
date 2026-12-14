---
title: Solutions
---

## Check yourself

::: answer chk:moivre-powers
1. $\cos\frac{6\pi}{12} + i\sin\frac{6\pi}{12} = \cos\frac{\pi}{2} + i\sin\frac{\pi}{2} = i$.
2. $1 - i = \sqrt{2}\left(\cos\left(-\frac{\pi}{4}\right) + i\sin\left(-\frac{\pi}{4}\right)\right)$, so $(1 - i)^8 = 16(\cos(-2\pi) + i\sin(-2\pi)) = 16$.
3. $2^{-5}(\cos(-\pi) + i\sin(-\pi)) = -\frac{1}{32}$.
4. No. $-1 + i = \sqrt{2}\left(\cos\frac{3\pi}{4} + i\sin\frac{3\pi}{4}\right)$, so the power has modulus $32$ and the argument $\frac{30\pi}{4} = \frac{15\pi}{2}$, which points in the direction of $-\frac{\pi}{2}$. So $(-1 + i)^{10} = -32i$.
:::

::: answer chk:moivre-multiple
1. $\cos 3\theta = 4 \cdot \frac{1}{27} - 3 \cdot \frac{1}{3} = -\frac{23}{27}$.
2. $3 \cdot \frac{1}{2} - 4 \cdot \frac{1}{8} = 1$, and $\sin\frac{\pi}{2} = 1$.
3. $(z - z^{-1})^3 = (z^3 - z^{-3}) - 3(z - z^{-1})$. By @prop:moivre-z-plus-inverse the left side is $(2i\sin\theta)^3 = -8i\sin^3\theta$, and the right side is $2i\sin 3\theta - 6i\sin\theta$. Divide by $-8i$.
:::

::: answer chk:moivre-sums
1. The sum is $\frac{i^8 - 1}{i - 1} = 0$. Also, $1 + i + i^2 + i^3 = 0$, and the next four terms repeat these.
2. With $n = 5$, $1 + \cos 72^\circ + \cos 144^\circ + \cos 216^\circ + \cos 288^\circ = 0$. Since $\cos 216^\circ = \cos 144^\circ$ and $\cos 288^\circ = \cos 72^\circ$, this is $1 + 2(\cos 72^\circ + \cos 144^\circ) = 0$.
3. For $\theta = 2\pi$ we have $z = 1$ and $\sin(\theta/2) = 0$, so the formula divides by $0$. Every term $\cos 2\pi k$ is $1$ and every $\sin 2\pi k$ is $0$, so the sums are $n$ and $0$.
:::

::: answer chk:moivre-exp
1. $-3i = 3e^{-i\pi/2}$ and $1 - \sqrt{3}\,i = 2e^{-i\pi/3}$.
2. $e^{8i\pi/12} = e^{2\pi i/3} = -\frac{1}{2} + \frac{\sqrt{3}}{2}\,i$.
3. $i = e^{i\pi/2}$, so by rule 4 of @prop:moivre-exp-rules, $3\theta = \frac{\pi}{2} + 2\pi k$. So $\theta = \frac{\pi}{6} + \frac{2\pi k}{3}$ for integers $k$.
:::

## Exercises

::: solution exr:moivre-powers-basic
(a) $\cos\frac{\pi}{2} + i\sin\frac{\pi}{2} = i$. (b) $1 + \sqrt{3}\,i = 2\left(\cos\frac{\pi}{3} + i\sin\frac{\pi}{3}\right)$, so the power is $64(\cos 2\pi + i\sin 2\pi) = 64$. (c) $-2 + 2i = 2\sqrt{2}\left(\cos\frac{3\pi}{4} + i\sin\frac{3\pi}{4}\right)$, so the power is $64(\cos 3\pi + i\sin 3\pi) = -64$.
:::

::: solution exr:moivre-negative-powers
(a) $1 + i = \sqrt{2}\left(\cos\frac{\pi}{4} + i\sin\frac{\pi}{4}\right)$, so $(1 + i)^{-6} = \frac{1}{8}\left(\cos\left(-\frac{3\pi}{2}\right) + i\sin\left(-\frac{3\pi}{2}\right)\right) = \frac{1}{8}\,i$. Check: $(1 + i)^6 = (2i)^3 = -8i$, and $\frac{1}{-8i} = \frac{i}{8}$. (b) $\cos\left(-\frac{\pi}{3}\right) + i\sin\left(-\frac{\pi}{3}\right) = \frac{1}{2} - \frac{\sqrt{3}}{2}\,i$.
:::

::: solution exr:moivre-exp-convert
(a) $5e^{0i}$. (b) $4e^{i\pi}$. (c) $3e^{i\pi/2}$. (d) $2e^{-i\pi/6}$. (e) $2\left(\frac{1}{2} - \frac{\sqrt{3}}{2}\,i\right) = 1 - \sqrt{3}\,i$. (f) $\sqrt{2}\left(-\frac{\sqrt{2}}{2} + \frac{\sqrt{2}}{2}\,i\right) = -1 + i$.
:::

::: solution exr:moivre-exp-compute
(a) $6e^{i\pi/3} = 3 + 3\sqrt{3}\,i$. (b) $4e^{i\pi/3} = 2 + 2\sqrt{3}\,i$. (c) $8e^{i\pi/2} = 8i$.
:::

::: solution exr:moivre-sin3-check
For $\theta = \pi/3$: $\cos\pi = -1$ and $4 \cdot \frac{1}{8} - 3 \cdot \frac{1}{2} = -1$; $\sin\pi = 0$ and $3 \cdot \frac{\sqrt{3}}{2} - 4 \cdot \frac{3\sqrt{3}}{8} = 0$. For $\theta = \pi/2$: $\cos\frac{3\pi}{2} = 0 = 4 \cdot 0 - 3 \cdot 0$, and $\sin\frac{3\pi}{2} = -1 = 3 - 4$.
:::

::: solution exr:moivre-real-power
(a) $(1 + \sqrt{3}\,i)^n = 2^n\left(\cos\frac{n\pi}{3} + i\sin\frac{n\pi}{3}\right)$. It is real when $\sin\frac{n\pi}{3} = 0$, that is, when $n$ is a multiple of $3$. It is positive when also $\cos\frac{n\pi}{3} = 1$, that is, when $n$ is a multiple of $6$. (b) $(1 + i)^n = 2^{n/2}\left(\cos\frac{n\pi}{4} + i\sin\frac{n\pi}{4}\right)$. We need $\cos\frac{n\pi}{4} = 0$, so $\frac{n\pi}{4} = \frac{\pi}{2} + m\pi$ and $n = 2 + 4m$. So $n = 2, 6, 10, \dots$
:::

::: solution exr:moivre-cos5
The real part of $(c + is)^5$ is $c^5 - 10c^3 s^2 + 5cs^4$. With $s^2 = 1 - c^2$ this is $c^5 - 10c^3(1 - c^2) + 5c(1 - c^2)^2 = 16c^5 - 20c^3 + 5c$.
:::

::: solution exr:moivre-tan3
From the proof of @prop:moivre-triple, $\cos 3\theta = c^3 - 3cs^2$ and $\sin 3\theta = 3c^2 s - s^3$. Divide the numerator and the denominator of $\sin 3\theta/\cos 3\theta$ by $c^3$:
$$ \tan 3\theta = \frac{3t - t^3}{1 - 3t^2}. $$
For $t = \frac{1}{2}$: $\tan 3\theta = \frac{3/2 - 1/8}{1 - 3/4} = \frac{11}{2}$.
:::

::: solution exr:moivre-sin-power
Let $z = \cos\theta + i\sin\theta$. (a) $(z - z^{-1})^4 = (z^4 + z^{-4}) - 4(z^2 + z^{-2}) + 6$. The left side is $(2i\sin\theta)^4 = 16\sin^4\theta$, and the right side is $2\cos 4\theta - 8\cos 2\theta + 6$. Divide by $16$. (b) $(z + z^{-1})^5 = (z^5 + z^{-5}) + 5(z^3 + z^{-3}) + 10(z + z^{-1})$, so $32\cos^5\theta = 2\cos 5\theta + 10\cos 3\theta + 20\cos\theta$. Divide by $32$.
:::

::: solution exr:moivre-sum-check
(a) Directly: $0 + \frac{\sqrt{2}}{2} + 1 + \frac{\sqrt{2}}{2} = 1 + \sqrt{2}$. With $n = 4$ and $\theta = \pi/4$ the theorem gives $\frac{\sin(\pi/2)}{\sin(\pi/8)}\sin\frac{3\pi}{8} = \frac{\cos(\pi/8)}{\sin(\pi/8)}$. This is $\cot\frac{\pi}{8} = 1 + \sqrt{2}$, since $\tan\frac{\pi}{8} = \sqrt{2} - 1$. (b) Here $\frac{\pi}{6} = \frac{2\pi}{12}$, so the sum is $0$ by @cor:moivre-full-turn with $n = 12$.
:::

::: solution exr:moivre-cos-pi5
By @cor:moivre-full-turn, $1 + \cos\frac{2\pi}{5} + \cos\frac{4\pi}{5} + \cos\frac{6\pi}{5} + \cos\frac{8\pi}{5} = 0$. The last two terms are equal to the middle two, so $1 + 2\cos\frac{2\pi}{5} + 2\cos\frac{4\pi}{5} = 0$. Since $\cos\frac{4\pi}{5} = -\cos\frac{\pi}{5}$, we get $\cos\frac{\pi}{5} - \cos\frac{2\pi}{5} = \frac{1}{2}$.
:::

::: solution exr:moivre-exp-equal
(a) $2\theta = \frac{\pi}{3} + 2\pi k$, so $\theta = \frac{\pi}{6} + \pi k$. In $(-\pi, \pi]$: $\theta = \frac{\pi}{6}$ and $\theta = -\frac{5\pi}{6}$. (b) $-1 = e^{i\pi}$, so $4\theta = \pi + 2\pi k$ and $\theta = \frac{\pi}{4} + \frac{\pi k}{2}$. In $[0, 2\pi)$: $\frac{\pi}{4}$, $\frac{3\pi}{4}$, $\frac{5\pi}{4}$ and $\frac{7\pi}{4}$.
:::

::: hint exr:moivre-odd-cos-sum
Use @cor:moivre-full-turn with $n = 7$, and $\cos(\pi - x) = -\cos x$.
:::

::: solution exr:moivre-odd-cos-sum
By @cor:moivre-full-turn with $n = 7$, $\sum_{k = 0}^{6} \cos\frac{2\pi k}{7} = 0$. Since $\cos\frac{2\pi(7 - k)}{7} = \cos\frac{2\pi k}{7}$, this gives $1 + 2\left(\cos\frac{2\pi}{7} + \cos\frac{4\pi}{7} + \cos\frac{6\pi}{7}\right) = 0$. By $\cos(\pi - x) = -\cos x$, the three cosines are $-\cos\frac{5\pi}{7}$, $-\cos\frac{3\pi}{7}$ and $-\cos\frac{\pi}{7}$. So $\cos\frac{\pi}{7} + \cos\frac{3\pi}{7} + \cos\frac{5\pi}{7} = \frac{1}{2}$.
:::

::: hint exr:moivre-cos36
Write $\cos\frac{2\pi}{5} = 2c^2 - 1$.
:::

::: solution exr:moivre-cos36
By @exr:moivre-cos-pi5, $c - (2c^2 - 1) = \frac{1}{2}$, so $4c^2 - 2c - 1 = 0$. The roots are $c = \frac{1 \pm \sqrt{5}}{4}$. Since $\frac{\pi}{5}$ is between $0$ and $\frac{\pi}{2}$, $c > 0$, so $c = \frac{1 + \sqrt{5}}{4}$.
:::

::: hint exr:moivre-binomial-sum
Let $z = e^{i\theta}$ and expand $(1 + z)^n$. Write $1 + z = e^{i\theta/2}\left(e^{-i\theta/2} + e^{i\theta/2}\right)$.
:::

::: solution exr:moivre-binomial-sum
Let $z = e^{i\theta}$. By the binomial theorem and @thm:moivre-formula, the real part of $(1 + z)^n = \sum_{k = 0}^{n} \binom{n}{k} z^k$ is the left side. By @eq:moivre-cos-sin-exp, $1 + z = e^{i\theta/2}\left(e^{-i\theta/2} + e^{i\theta/2}\right) = 2\cos\frac{\theta}{2}\, e^{i\theta/2}$. So $(1 + z)^n = \left(2\cos\frac{\theta}{2}\right)^n e^{in\theta/2}$, and its real part is the right side.
:::

::: hint exr:moivre-chebyshev
For (a), multiply $z + z^{-1}$ by $z^n + z^{-n}$. For (b), use induction, with the two cases $n$ and $n - 1$ in the step.
:::

::: solution exr:moivre-chebyshev
(a) Let $z = \cos\theta + i\sin\theta$. Then $(z + z^{-1})(z^n + z^{-n}) = (z^{n + 1} + z^{-(n + 1)}) + (z^{n - 1} + z^{-(n - 1)})$. By @prop:moivre-z-plus-inverse this says $2\cos\theta \cdot 2\cos n\theta = 2\cos(n + 1)\theta + 2\cos(n - 1)\theta$.

(b) The claim holds for $n = 0$ and $n = 1$. Let it hold for $n - 1$ and $n$, and let $x = \cos\theta$. By (a), $\cos(n + 1)\theta = 2x\cos n\theta - \cos(n - 1)\theta = 2xT_n(x) - T_{n - 1}(x) = T_{n + 1}(x)$.

(c) $T_2 = 2x^2 - 1$, $T_3 = 4x^3 - 3x$ and $T_4 = 2x(4x^3 - 3x) - (2x^2 - 1) = 8x^4 - 8x^2 + 1$, as in @ex:moivre-cos4. The term $2xT_n$ doubles the leading coefficient, and $T_{n - 1}$ has a lower degree. So the leading coefficient of $T_n$ is $2^{n - 1}$. These are the Chebyshev polynomials.
:::

::: hint exr:moivre-cos-squares
Use $\cos^2 x = \frac{1}{2}(1 + \cos 2x)$, and then @thm:moivre-cos-sum with $\theta = 4\pi/n$.
:::

::: solution exr:moivre-cos-squares
By $\cos^2 x = \frac{1}{2}(1 + \cos 2x)$ the sum is $\frac{n}{2} + \frac{1}{2}\sum_{k = 0}^{n - 1} \cos\frac{4\pi k}{n}$. Let $\theta = \frac{4\pi}{n}$. For $n \ge 3$, $0 < \theta < 2\pi$, so $\theta$ is not a multiple of $2\pi$. Also $\sin\frac{n\theta}{2} = \sin 2\pi = 0$. So by @thm:moivre-cos-sum the last sum is $0$, and the total is $\frac{n}{2}$. For $n = 2$ the sum is $\cos^2 0 + \cos^2\pi = 2$, not $1$. There $\theta = 2\pi$, and the theorem does not apply.
:::

::: hint exr:moivre-viete
(a) Take the imaginary part of $(c + is)^5$ and use $c^2 = 1 - s^2$. (b) In the imaginary part of $(c + is)^n$ each term has an odd power of $s$, so the power of $c$ is even. Find the coefficient of $s^n$ with $\sum_{k \text{ odd}} \binom{n}{k} = 2^{n - 1}$. (c) Write $\sin 45\theta$ as a polynomial in $\sin 9\theta$, $\sin 9\theta$ as a polynomial in $\sin 3\theta$, and $\sin 3\theta$ as a polynomial in $\sin\theta$.
:::
