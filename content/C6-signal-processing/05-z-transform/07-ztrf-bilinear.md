---
title: From circuits to recursions
---

The circuit of Section 1.8 lets low tones pass. With $\Omega = 2\pi RC\,\xi$ its squared gain is $\frac{1}{1 + \Omega^2}$. This falls slowly: at twice the frequency of half power it is still $\frac15$. In 1930 S. Butterworth asked for a filter that is flat for $\Omega < 1$ and small for $\Omega > 1$, and he used the squared gain $\frac{1}{1 + \Omega^{2N}}$. This section takes his filter from the world of circuits to a recursion.

## Butterworth's filter

In continuous time a filter built from finitely many coils, capacitors and resistors has a frequency response $G(i\Omega)$, where $G$ is a rational function of a complex variable $s$. For the circuit with one resistor and one capacitor, $G(s) = \frac{1}{1 + s}$ in the unit of time $RC$ (@prop:ltis-rc). It is stable and causal when all poles of $G$ lie in the half-plane $\operatorname{Re} s < 0$, since a pole $s_k$ gives a response $e^{s_k t}$ for $t \ge 0$.

::: definition def:ztrf-butterworth (Butterworth filter)
The **Butterworth filter** of order $N \ge 1$ with the cutoff $\Omega_c > 0$ is the rational function $G(s) = \frac{1}{Q(s)}$, where $Q$ is a real polynomial of degree $N$ with $Q(0) = 1$ and all roots in $\operatorname{Re} s < 0$, and
$$ \lvert G(i\Omega) \rvert^2 = \frac{1}{1 + (\Omega/\Omega_c)^{2N}} \qquad (\Omega \in \mathbb{R}) . $$ {#eq:ztrf-butterworth}
:::

::: proposition prop:ztrf-butterworth (Poles of the Butterworth filter)
(a) There is exactly one such $G$. With $\theta_k = \frac{(2k-1)\pi}{2N}$ its poles are
$$ s_k = \Omega_c\, (-\sin\theta_k + i\cos\theta_k) , \qquad k = 1, \dots, N , $$ {#eq:ztrf-butterworth-poles}
which are $N$ points at equal steps of $\frac{\pi}{N}$ on the left half of the circle $\lvert s \rvert = \Omega_c$.

(b) $\lvert G(i\Omega) \rvert$ falls from $1$ at $\Omega = 0$ to $\frac{1}{\sqrt2}$ at $\Omega_c$ and to $0$. The first $2N - 1$ derivatives of $\lvert G(i\Omega) \rvert^2$ vanish at $\Omega = 0$.
:::

@exr:ztrf-butterworth asks for the proof. The idea is that of Section 5.6: the polynomial $1 + (s/(i\Omega_c))^{2N}$ has $2N$ roots on a circle, symmetric about the imaginary axis, and $Q$ takes the left half. The poles $s_k$ and $s_{N+1-k}$ are conjugate. Together they give the real factor $s^2 + 2\Omega_c \sin\theta_k\, s + \Omega_c^2$, and for odd $N$ the middle pole gives $s + \Omega_c$.

## A map from the disc to the half-plane

A recursion must have its poles in the unit disc, and the filter $G$ has them in a half-plane. A [[mobius-transformation|Möbius transformation]] takes one to the other. The **bilinear transform** replaces $s$ by $\frac{z-1}{z+1}$.

::: proposition prop:ztrf-bilinear (The bilinear transform)
Let $\beta(z) = \dfrac{z - 1}{z + 1}$ for $z \ne -1$.

(a) $\beta$ is a bijection from $\mathbb{C} \setminus \{-1\}$ to $\mathbb{C} \setminus \{1\}$ with the inverse $s \mapsto \frac{1+s}{1-s}$. It takes $\lvert z \rvert < 1$ to $\operatorname{Re} s < 0$, the circle without $-1$ to the imaginary axis, and $\lvert z \rvert > 1$ to $\operatorname{Re} s > 0$ without the point $1$. As $z \to -1$, $\lvert \beta(z) \rvert \to \infty$.

(b) $\beta(e^{i\omega}) = i\tan\frac\omega2$ for $\lvert \omega \rvert < \pi$.

(c) Let $G = P/Q$ be a rational function with $\deg P \le \deg Q = N$ and all poles in $\operatorname{Re} s < 0$. Then $H(z) = G(\beta(z))$ is the transfer function of a stable recursion with at most $N + 1$ taps and at most $N$ old outputs, and
$$ \hat h(\omega) = G\big( i\tan\tfrac\omega2 \big) \quad (\lvert \omega \rvert < \pi) . $$ {#eq:ztrf-warp}
:::

The proof is @exr:ztrf-bilinear. The main computation is $\operatorname{Re}\beta(z) = \frac{\lvert z \rvert^2 - 1}{\lvert z + 1 \rvert^2}$. So stability is kept, and the order does not grow. No frequency is folded: the whole axis $-\infty < \Omega < \infty$ goes to $-\pi < \omega < \pi$, each point once. The price is that the axis is bent, by
$$ \Omega = \tan\frac\omega2 . $$ {#eq:ztrf-tangent}
The point $\Omega = \infty$ goes to $\omega = \pi$. So a filter with $G(\infty) = 0$ becomes a recursion with a zero at $z = -1$. To put the edge of a filter at the right place, bend it first: for the edge $\omega_c$ design $G$ with $\Omega_c = \tan\frac{\omega_c}{2}$.

::: figure fig:ztrf-bilinear {fig=c6-ztrf-bilinear width=1}
The bilinear transform. (a) The half-plane $\operatorname{Re} s < 0$ with the lines $\operatorname{Re} s = -0.25, -0.5, -1$ (dashed) and $\operatorname{Im} s = \pm 0.5, \pm 1$ (solid), and the two poles of the Butterworth filter of order 2 with $\Omega_c = 1$ (crosses). (b) The images in the unit disc. (c) The frequency $\Omega = \tan\frac\omega2$ (solid) and its tangent $\frac\omega2$ at $0$ (dashed).
:::

For one factor with the numerator $q$ we get, after multiplying by $(1 + z^{-1})^2$,
$$ \frac{q}{s^2 + ps + q} = \frac{q}{d} \cdot \frac{(1 + z^{-1})^2}{1 - \frac{2(1-q)}{d} z^{-1} + \frac{1 - p + q}{d} z^{-2}} , \qquad d = 1 + p + q . $$ {#eq:ztrf-bilinear-section}

::: algorithm alg:ztrf-bilinear (A Butterworth low-pass recursion)
1. input: the order $N$ and the edge $\omega_c$ with $0 < \omega_c < \pi$.
2. Let $\Omega_c = \tan\frac{\omega_c}{2}$.
3. for $k = 1, \dots, \lfloor N/2 \rfloor$: apply @eq:ztrf-bilinear-section with $p = 2\Omega_c \sin\frac{(2k-1)\pi}{2N}$ and $q = \Omega_c^2$.
4. If $N$ is odd, add the factor $\frac{\Omega_c}{1 + \Omega_c} \cdot (1 + z^{-1}) \big/ \big( 1 - \frac{1 - \Omega_c}{1 + \Omega_c} z^{-1} \big)$.
5. output: the factors, each a recursion of order at most 2.
:::

```go file=examples/C6/ztransform/bilinear.go region=butterworth
```

::: example ex:ztrf-butterworth (Order 2 by hand, order 4 by program)
Let $N = 2$ and $\omega_c = \frac\pi2$. Then $\Omega_c = \tan\frac\pi4 = 1$, $p = 2\sin\frac\pi4 = \sqrt2$, $q = 1$ and $d = 2 + \sqrt2$. The taps are $\frac{1}{2+\sqrt2} = 0.292893$, $0.585786$ and $0.292893$. The denominator is $1 + 0 \cdot z^{-1} + 0.171573\, z^{-2}$, with $0.171573 = \frac{2 - \sqrt2}{2 + \sqrt2} = 3 - 2\sqrt2$. So the program computes $y[n] = 0.292893\, (x[n] + 2x[n-1] + x[n-2]) - 0.171573\, y[n-2]$.

Now let the edge be 1000 Hz at 8000 samples per second, so $\omega_c = \frac\pi4$ and $\Omega_c = \tan\frac\pi8 = \sqrt2 - 1$. How strong is a tone of 2000 Hz after a filter of order 4? There $\Omega = \tan\frac\pi4 = 1$, and $\Omega/\Omega_c = \sqrt2 + 1$. The squared gain is $\frac{1}{1 + (\sqrt2+1)^8} = \frac{1}{1155}$, which is $-30.6$ dB relative to the gain at $0$. Without the bending, with $\Omega_c = \frac{\omega_c}{2}$, the edge would come out at 953 Hz.
:::

::: check chk:ztrf-bilinear
1. Transform the circuit $G(s) = \frac{\Omega_c}{s + \Omega_c}$ with $\Omega_c = 1$. Which recursion do you get? Which gain does it have at $\omega = \pi$?
2. Where does $\beta$ take the points $z = 1$, $0$, $i$?
3. A Butterworth filter of order $N$ with $\Omega_c = 1$ must have a squared gain of at most $10^{-4}$ at $\Omega = 2$. How large must $N$ be?
:::
