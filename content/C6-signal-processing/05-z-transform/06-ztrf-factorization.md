---
title: Factoring a power spectrum
---

We want a finite filter with the squared gain $R(\omega) = 5 + 4\cos\omega$. Try two taps, $H(z) = h_0 + h_1/z$ with real numbers. Then $\lvert H(e^{i\omega}) \rvert^2 = h_0^2 + h_1^2 + 2h_0h_1\cos\omega$, so we need $h_0^2 + h_1^2 = 5$ and $h_0h_1 = 2$. The solutions are $(2, 1)$ and $(1, 2)$, and both with the opposite sign. For longer filters these equations are quadratic in many unknowns. Do they always have a solution? And which of the solutions is best?

## The theorem of Fejér and Riesz

::: theorem thm:ztrf-fejer-riesz (Fejér-Riesz theorem)
Let $R(\omega) = \sum_{k=-M}^{M} r_k e^{-ik\omega}$ be a [[trigonometric-polynomial|trigonometric polynomial]] with $R(\omega) \ge 0$ for all real $\omega$ and $r_M \ne 0$.

(a) There is a polynomial $H(z) = \sum_{k=0}^{M} h_k z^{-k}$ in $\frac1z$, with $h_0 \ne 0$ and $h_M \ne 0$, such that $R(\omega) = \lvert H(e^{i\omega}) \rvert^2$ for all $\omega$.

(b) One can choose $H$ with all its zeros in the closed unit disc $\lvert z \rvert \le 1$. This $H$ is unique up to a constant factor of modulus $1$.

(c) If all $r_k$ are real, the $H$ of (b) can be chosen with real taps, and then it is unique up to the sign.
:::

If the coefficient $r_M$ vanishes, let $M$ be the largest index with $r_M \ne 0$. For $R = 0$ the factor is $H = 0$.

::: proof
The plan is to look at $R$ as a polynomial in $z = e^{i\omega}$, to show that its zeros come in pairs, and to give one zero of each pair to $H$.

*The pairs.* Since $R$ is real, $r_{-k} = \bar r_k$. The polynomial $G(z) = \sum_{k=-M}^{M} r_k z^{M-k}$ has the degree $2M$ and $G(0) = r_M \ne 0$. On the unit circle
$$ G(e^{i\omega}) = e^{iM\omega} R(\omega) . $$ {#eq:ztrf-lifted}
The relation $r_{-k} = \bar r_k$ gives $z^{2M}\, \overline{G(1/\bar z)} = G(z)$. So with each zero $\zeta$, the point $1/\bar\zeta$ is a zero of the same order. For $\lvert \zeta \rvert \ne 1$ these are two points, one inside and one outside the circle.

*Zeros on the circle have even order.* Let $\zeta = e^{i\omega_1}$ be a zero of order $m$. By @eq:ztrf-lifted, $R(\omega) = (\omega - \omega_1)^m g(\omega)$ with a continuous $g$ and $g(\omega_1) \ne 0$, since $\frac{e^{i\omega} - e^{i\omega_1}}{\omega - \omega_1}$ has the limit $i\zeta \ne 0$. If $m$ is odd, then $g(\omega) = R(\omega) (\omega - \omega_1)^{-m}$ is $\ge 0$ to the right of $\omega_1$ and $\le 0$ to the left. So $g(\omega_1) = 0$, a contradiction.

*The factor.* Take all zeros of $G$ in the open disc with their orders, and each zero on the circle with half its order. These are $M$ numbers $\zeta_1, \dots, \zeta_M$, and none of them is $0$. All zeros of $G$ are the $\zeta_i$ and the $1/\bar\zeta_i$, and the leading coefficient is $r_{-M} = \bar r_M$. For $\lvert z \rvert = 1$ we have $\lvert z - 1/\bar\zeta \rvert = \lvert \bar\zeta z - 1 \rvert / \lvert \zeta \rvert = \lvert z - \zeta \rvert / \lvert \zeta \rvert$. Hence
$$ R(\omega) = \lvert G(e^{i\omega}) \rvert = c^2 \prod_{i=1}^{M} \lvert e^{i\omega} - \zeta_i \rvert^2 , \qquad c^2 = \frac{\lvert r_M \rvert}{\prod_i \lvert \zeta_i \rvert} , $$
and $H(z) = c \prod_i (1 - \zeta_i/z)$ is the factor of (a) and (b).

*Uniqueness.* Let $H$ be any factor as in (a). The identity $z^{-M} G(z) = H(z)\, \overline{H(1/\bar z)}$ holds on the unit circle. Both sides are holomorphic for $z \ne 0$, so it holds everywhere. Hence the zeros of $H$ and their mirror images are the zeros of $G$. If all zeros of $H$ lie in the closed disc, they are the $\zeta_i$. The constant is fixed up to a factor of modulus $1$ by $R$.

(c) For real $r_k$ the set of the $\zeta_i$ with their orders does not change under conjugation. So the product has real coefficients.
:::

The last step also counts the solutions. From each pair off the circle we can take either point. If the $2M$ zeros are different and off the circle, there are $2^M$ factors, up to constants of modulus $1$.

::: figure fig:ztrf-factor {fig=c6-ztrf-factor width=1}
The factor of $R(\omega) = \lvert H(e^{i\omega}) \rvert^2$ for $H(z) = (1 - 0.5/z)(1 - 0.8/z + 0.64/z^2)$. (a) The six zeros of $G$. Lines join each zero to its mirror image, and the factor takes the zeros inside (filled). (b) $R(\omega)$. (c) The energy in the first taps of the four real filters with this gain. Solid: all zeros inside. The three other curves lie below it.
:::

::: example ex:ztrf-factor (The factor of $5 + 4\cos\omega$)
Here $r_0 = 5$ and $r_1 = r_{-1} = 2$, so $G(z) = 2z^2 + 5z + 2 = 2(z + \frac12)(z + 2)$. The zeros $-\frac12$ and $-2$ are a pair. The choice $\zeta_1 = -\frac12$ gives $c^2 = 2/\frac12 = 4$ and $H(z) = 2(1 + \frac{1}{2z}) = 2 + \frac1z$. The choice $-2$ gives $1 + \frac2z$.
:::

::: algorithm alg:ztrf-spectral-factor (The factor of a positive power spectrum)
1. input: real numbers $r_0, \dots, r_M$ with $r_M \ne 0$ and $r_0 + 2\sum_{k \ge 1} r_k \cos k\omega > 0$ for all $\omega$.
2. Compute the $2M$ roots of $G(z) = \sum_{k=-M}^{M} r_{\lvert k \rvert} z^{M-k}$.
3. Multiply out $\prod_i (1 - \zeta_i/z)$ over the $M$ roots with $\lvert \zeta_i \rvert < 1$.
4. Multiply the taps by one constant, so that $\sum_k h_k^2 = r_0$.
5. output: the taps $h_0, \dots, h_M$.
:::

```go file=examples/C6/ztransform/spectral.go region=spectral-factor
```

Step 4 uses that the mean of $R$ over a period is $r_0$, and the mean of $\lvert H(e^{i\omega}) \rvert^2$ is $\sum_k \lvert h_k \rvert^2$. The program asks for $R > 0$. A double root on the circle is badly conditioned: rounding splits it into two roots at a distance of about $10^{-8}$, and then the choice of a half is no longer safe.

## The filter with the earliest energy

::: definition def:ztrf-minimum-phase (Minimum phase)
A finite filter $H(z) = \sum_{k=0}^{M} h_k z^{-k}$ with $h_0 \ne 0$ has **minimum phase** if all its zeros lie in the closed unit disc $\lvert z \rvert \le 1$.
:::

By the theorem each gain of a finite filter belongs to exactly one filter of minimum phase, up to a constant of modulus $1$. If no zero lies on the circle, the poles of $\frac1H$ are inside, so $H$ has a causal and stable inverse. The echo of Section 5.1 is the example: $1 + az^{-D}$ has minimum phase for $\lvert a \rvert \le 1$. Some books ask for zeros in the open disc, to have the inverse in every case.

::: proposition prop:ztrf-energy-delay (The earliest energy)
Let $H$ have minimum phase and the taps $h_0, \dots, h_M$. Let $g_0, \dots, g_M$ be the taps of a filter with the same gain, $\lvert \hat g(\omega) \rvert = \lvert \hat h(\omega) \rvert$ for all $\omega$. Then
$$ \sum_{k=0}^{n} \lvert g_k \rvert^2 \le \sum_{k=0}^{n} \lvert h_k \rvert^2 \qquad (0 \le n \le M) , $$ {#eq:ztrf-energy}
with equality for $n = M$. In particular $\lvert g_0 \rvert \le \lvert h_0 \rvert$.
:::

::: proof
For $n = M$ both sides are the mean of the squared gain. The rest follows from one step, @exr:ztrf-energy: when one zero $\zeta$ inside the disc is replaced by its mirror image, that is, $H = (1 - \zeta/z) F$ by $\tilde H = (z^{-1} - \bar\zeta) F$, then
$$ \sum_{k=0}^{n} \lvert h_k \rvert^2 - \sum_{k=0}^{n} \lvert \tilde h_k \rvert^2 = (1 - \lvert \zeta \rvert^2)\, \lvert f_n \rvert^2 \ge 0 , $$ {#eq:ztrf-energy-step}
where $f_n$ are the taps of $F$. The step does not use where the other zeros are.

Now let $G$ be a filter with the same gain. Write $G(z) = z^{-l} G_1(z)$, where $G_1$ has a first tap that is not $0$. The factor $z^{-l}$ only delays the taps and lowers the partial sums, so we may take $G = G_1$. By the uniqueness part of @thm:ztrf-fejer-riesz the zeros of $G$ are those of $H$, with some zeros inside the disc replaced by their mirror images, and the constant $c$ has the same modulus after the replacement. So $G$ comes from $H$ by finitely many steps @eq:ztrf-energy-step.
:::

For $5 + 4\cos\omega$ the partial sums are $4, 5$ for $(2, 1)$ and $1, 5$ for $(1, 2)$. For the filter of @fig:ztrf-factor with the taps $(1, -1.3, 1.04, -0.32)$ the first two taps hold $69$ percent of the energy. When all three zeros are mirrored, the taps come in the opposite order, and the first two hold $31$ percent. The comparison is only fair between filters with at most $M + 1$ taps and the same gain. The delay grows with each mirrored zero, because of the all-pass factor of @prop:ztrf-all-pass[(c)], and this explains the name.

Chapter 7 starts from the theorem. It needs a filter with a prescribed squared gain and several zeros at $-1$, and @thm:ztrf-fejer-riesz provides it, with real taps.

::: check chk:ztrf-factorization
1. Factor $R(\omega) = 2 + 2\cos\omega$. Where is the zero, and how many factors are there up to the sign?
2. Is there a finite filter with the squared gain $1 + 4\cos\omega$? And with $1 + \cos\omega + \cos 2\omega$?
3. The taps $(1, -2.5, 1)$ do not have minimum phase. Find the taps with the same gain that do.
:::
