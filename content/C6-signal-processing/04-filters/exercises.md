---
title: Exercises
---

::: exercise exr:fltr-read {level=1}
Look at (b) in @fig:fltr-specification.

1. Read the ends $\omega_p$ and $\omega_s$ of the bands and the errors $\delta_p$ and $\delta_s$. Find the attenuation in decibels.
2. Count the extreme points of the error in the two bands, with the ends of the bands. Is this the best filter with 11 taps for some weight?
:::

::: exercise exr:fltr-one-two-one {level=1}
Find the amplitude of the taps $(1, 2, 1)$. Which type is this filter? Compute the gain at $0$, $\frac\pi2$ and $\pi$. Does the type force the zero at $\pi$?
:::

::: exercise exr:fltr-sixty-decibels {level=1}
A filter has the attenuation 60 dB. By which factor does it reduce the size of a tone in the stopband, and by which factor its energy? Which attenuation makes a tone 50 times weaker?
:::

::: exercise exr:fltr-high-pass {level=2}
Let $h$ be a linear-phase filter with $M + 1$ taps, and let $g[n] = (-1)^n h[n]$.

1. Show that $\hat g(\omega) = \hat h(\omega - \pi)$.
2. Let $h$ meet the specification @eq:fltr-specification of a low-pass filter. What are the bands of $g$?
3. Which type does $g$ have if $h$ has type I, and which one if $h$ has type II? Compare with the forced zeros in @prop:fltr-four-types.
:::

::: exercise exr:fltr-type-two {level=2}
Prove part (b) of @prop:fltr-four-types.
:::

::: exercise exr:fltr-window {level=2}
Prove @prop:fltr-window. Where do you use that $w$ is finite?
:::

::: exercise exr:fltr-kaiser-eighty {level=2}
Use Kaiser's rule for an attenuation of 80 dB and a transition band of the width $0.05\pi$. How many taps does the rule give, and how many do you need for type I? How late is the output of the type I filter at 8000 samples in a second?
:::

::: exercise exr:fltr-two-taps {level=2}
The signal $x$ has the covariance $0.9^{\lvert k \rvert}$, and the record is $y = x + w$ with white noise of the variance $1$. Find the Wiener filter with the taps $h[0]$ and $h[1]$ and its error. Compare the error with the one of the best filter with one tap.
:::

::: exercise exr:fltr-predict {level=2}
Let $x$ and $y$ be as in @exr:fltr-two-taps.

1. Predict $x[n+2]$ from $x[n], x[n-1], \dots, x[n-L+1]$, without noise. Find the best taps and the error.
2. Now only $y$ is known. Show that the best prediction of $x[n+1]$ from $y[n], \dots, y[n-L+1]$ is $0.9$ times the best estimate of $x[n]$ from the same numbers.
3. Let $e$ be the error of the best estimate of $x[n]$. Show that the error of the prediction is $0.19 + 0.81\, e$. Compute it for $L = 2$.
:::

::: exercise exr:fltr-two-intervals {level=2}
Find the best filter with three taps for the bands $[0, \frac\pi4]$ and $[\frac{3\pi}{4}, \pi]$ with $W = 1$. Give its error, and prove with @thm:fltr-alternation that it is the best one. Compare the error with the one of the cut ideal filter.
:::

::: exercise exr:fltr-least-squares {level=3}
Prove @prop:fltr-least-squares.

1. Show that $J(a) = a^{\mathsf T} Q a - 2 b^{\mathsf T} a + \int_0^\pi W D^2\, d\omega$.
2. Show that $a^{\mathsf T} Q a > 0$ for $a \ne 0$. Why is it not enough that $W \ne 0$ at one point?
3. Complete the square and finish the proof.
:::

::: exercise exr:fltr-lower-bound {level=3}
Prove @prop:fltr-lower-bound. Suppose that a polynomial $q$ of degree at most $r - 1$ has a smaller largest error than $\min_i \lvert e(x_i) \rvert$. Count the zeros of $q - p$.
:::

::: exercise exr:fltr-wiener-infinite {level=3}
Prove @prop:fltr-wiener-infinite.

1. Let $u = (\delta - h) * x$ and $v = h * w$ with $h \in \ell^1$. Show that $\mathbb{E}\, \lvert u[n] - v[n] \rvert^2 = c_u[0] + c_v[0]$, and write this number as an integral over the frequencies.
2. Prove @eq:fltr-complete-square.
3. Show with @thm:gelf-wiener that $\frac{S_x}{S_x + S_w}$ is the transform of a sequence in $\ell^1$. Finish the proof, with the uniqueness.
:::

::: exercise exr:fltr-step-bound {level=3}
A learning filter with two taps has an input with the covariance $0.9^{\lvert k \rvert}$. Suppose that the hypotheses of @prop:fltr-lms-mean hold.

1. Find $R$, its eigenvalues and eigenvectors, and the bound for the step $\mu$.
2. Which step makes the mean error small fastest, if you do not know its direction? How many steps does it need for the factor $\frac{1}{1000}$?
3. How many steps would white noise with the variance $1$ need, with the best step?
:::

::: exercise exr:fltr-parks-mcclellan {level=4 source=parksmcclellan1972}
Write a report on the method of Parks and McClellan. Explain how the source turns the design of a filter into a problem of approximation, and how it finds the next reference. Compare this with steps 4 and 5 of @alg:fltr-exchange. Then write a program for filters of type II: divide the wanted response by $\cos \frac\omega2$, change the weight, and use the same exchange. Test it with 74 taps and the bands of @ex:fltr-kaiser.
:::

::: exercise exr:fltr-lms-square {level=4 source=widrowhoff1960}
We study the error of a learning filter after many steps, for the input and the noise of @eq:fltr-lms-square.

1. Show that $\mathbb{E}\, e[n]^2 = \sigma^2 + \mathbb{E}\, \lVert u_n \rVert^2$, and find its limit for $0 < \mu < \frac{2}{L+2}$. Which fraction of $\sigma^2$ is added when $\mu$ is small?
2. Now let the input vectors be independent with a general positive definite $R$. For small $\mu$ the matrix $C = \lim \mathbb{E}\, [u_n u_n^{\mathsf T}]$ is close to a solution of $RC + CR = \mu \sigma^2 R$. Explain why, solve this equation, and find the added error $\operatorname{tr} RC$.
3. Test the result with a program, first with independent vectors and then with the successive windows of one signal.
4. Read in the source how the weights of the machine are adapted, and compare its rule with @eq:fltr-lms.
:::

::: exercise exr:fltr-exchange-run {level=2 compute=true}
Write a program for @alg:fltr-exchange. Design filters with 33, 63 and 67 taps for the passband up to $0.45\pi$ and the stopband from $0.55\pi$ with $W = 1$. Print the attenuation, the number of alternating extrema of the error and the number of steps. What do you notice about every second tap?
:::

::: exercise exr:fltr-lean {level=2 lean=true}
The filter $y[n] = x[n] + a\, y[n-1]$ has the taps $a^n$ for $n \ge 0$. Its response at $\omega = 0$ is their sum. State and prove in Lean that for a real number $x$ with $\lvert x \rvert < 1$ the series $\sum_n x^n$ converges and has the sum $\frac{1}{1 - x}$.
:::

## Talk about it

- Explain to a friend why no filter removes all tones below 100 Hz and keeps all tones above it. What does a filter with an attenuation of 40 dB do in place of this?
- You teach the alternation theorem to a class that knows straight lines but no polynomials of higher degree. Show with the best constant and the best line on two intervals why an error with too few alternations can be made smaller.
- Project: record your voice next to a fan or a power cable. Look at the spectrum, write a specification, and design the shortest filter that you can. Listen to the result, and say which error you hear first when you use fewer taps.
