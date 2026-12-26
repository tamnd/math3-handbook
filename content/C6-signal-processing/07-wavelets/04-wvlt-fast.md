---
title: The fast algorithm
---

Let $\varphi$ and $\psi$ be as in @thm:wvlt-mallat-meyer, with the filters $h$ and $g$. For $f \in L^2(\mathbb{R})$ let
$$ a_j[k] = \langle \varphi_{j, k}, f \rangle , \qquad d_j[k] = \langle \psi_{j, k}, f \rangle . $$ {#eq:wvlt-coefficients}
The numbers $a_j$ describe $f$ at the scale $j$, and $d_j$ are the details that lead to the scale $j + 1$. To compute them we need no integrals beyond the first scale, and we never need the functions $\varphi$ and $\psi$ themselves.

::: theorem thm:wvlt-fast (Fast wavelet transform) {lean="none: the fast wavelet transform needs the scaling functions and wavelets of a multiresolution analysis, which Mathlib does not have"}
For all $j$, $k$, $n \in \mathbb{Z}$,
$$ a_j[k] = \sum_n \overline{h[n]} \, a_{j + 1}[2k + n] , \qquad d_j[k] = \sum_n \overline{g[n]} \, a_{j + 1}[2k + n] , $$ {#eq:wvlt-down}
$$ a_{j + 1}[n] = \sum_k h[n - 2k] \, a_j[k] + \sum_k g[n - 2k] \, d_j[k] . $$ {#eq:wvlt-up}
:::

::: proof
The first formula of @eq:wvlt-two-scale, at the scale $j$, is $\varphi_{j, k} = \sum_n h[n] \, \varphi_{j + 1, 2k + n}$. The inner product with $f$ gives the first sum in @eq:wvlt-down, and $\psi_{j, k}$ gives the second in the same way. By @lem:wvlt-unitary the map from $(a_j, d_j)$ to the right side of @eq:wvlt-up is unitary. Its inverse is its adjoint, which is the map @eq:wvlt-down. So it sends $(a_j, d_j)$ back to $a_{j + 1}$.
:::

For Haar these are @eq:wvlt-haar-step and @eq:wvlt-haar-back. The process that repeats @eq:wvlt-down on the averages is the **fast wavelet transform**. In the words of @def:smpl-resampling, @eq:wvlt-down is a filter with the taps $\overline{h[-n]}$ followed by downsampling, where every second value is dropped. The way back is upsampling, where zeros are inserted, followed by the filters $h$ and $g$ (@fig:wvlt-tree).

::: figure fig:wvlt-tree {fig=c6-wvlt-tree width=0.95}
Three steps of the transform. Each box is a filter, here $\bar h[n] = \overline{h[-n]}$ or $\bar g[n] = \overline{g[-n]}$, and each circle with $\downarrow 2$ keeps every second value. The details leave the tree at once, and the averages go on. A record of $N$ samples gives $\frac N2 + \frac N4 + \frac N8$ details and $\frac N8$ averages.
:::

*The cost.* Let the filters have $L$ taps, and let a record have $N$ samples. One step computes $N$ numbers, $\frac N2$ averages and $\frac N2$ details, with less than $2L$ operations for each. The next step starts from $\frac N2$ numbers. In all this is less than
$$ 2LN \Big( 1 + \frac12 + \frac14 + \dots \Big) = 4LN $$ {#eq:wvlt-cost}
operations. The fast Fourier transform needs about $5 N \log_2 N$. For $L = 4$ and $N = 2^{20}$ this is $100N$ against $16N$.

*The ends of a record.* A record $x[0], \dots, x[N - 1]$ with even $N$ has no values to the right of its end. The simplest way is to continue it with the period $N$. Then @eq:wvlt-down gives sequences with the period $\frac N2$, and @eq:wvlt-pair holds for the discrete transforms at the points $\omega = \frac{2\pi k}{N}$. So one step is an orthogonal matrix of size $N$, and the energy is kept. The price is a false jump if $x[0]$ and $x[N - 1]$ differ. A continuation by reflection has no such jump, but it needs the symmetric filters of @sec:wvlt-lifting.

::: algorithm alg:wvlt-fast (Fast wavelet transform of a record)
1. input: a real record $x$ of length $N$, a real filter $h[0], \dots, h[L - 1]$, and a number $s$ of steps such that $2^s$ divides $N$
2. set $a = x$, and $g[n] = (-1)^n h[1 - n]$ for $2 - L \le n \le 1$
3. for $i = 1, \dots, s$: let $M$ be the length of $a$; for $0 \le k < \frac M2$ set $a'[k] = \sum_n h[n] \, a[(2k + n) \bmod M]$ and $d_i[k] = \sum_n g[n] \, a[(2k + n) \bmod M]$; replace $a$ by $a'$
4. output: $a, d_s, \dots, d_1$
5. the way back: for $i = s, \dots, 1$ start from the zero record of length $M$, twice the length of $a$, add $h[n] \, a[k] + g[n] \, d_i[k]$ at the place $(2k + n) \bmod M$ for all $k$, $n$, and call the result $a$
:::

```go file=examples/C6/wavelet/wavelet.go region=step

// Step sends a record of even length M to its averages and its details.
func Step(x, h []float64) (a, d []float64) {
    M, L := len(x), len(h)
    a, d = make([]float64, M/2), make([]float64, M/2)
    for k := range a {
        for n, c := range h {
            a[k] += c * x[(2*k+n)%M]
            // g[1-n] = -(-1)^n h[n], read at the place 2k + 1 - n
            d[k] += sign(n+1) * c * x[(2*k+1-n+L*M)%M]
        }
    }
    return a, d
}

// Back undoes Step.
func Back(a, d, h []float64) []float64 {
    M, L := 2*len(a), len(h)
    x := make([]float64, M)
    for k := range a {
        for n, c := range h {
            x[(2*k+n)%M] += c * a[k]
            x[(2*k+1-n+L*M)%M] += sign(n+1) * c * d[k]
        }
    }
    return x
}

```

::: example ex:wvlt-four-taps (One step with four taps and back)
Take the four-tap filter of Daubechies, which @sec:wvlt-daubechies constructs:
$$ h = \tfrac{1}{4\sqrt2} \big( 1 + \sqrt3, \ 3 + \sqrt3, \ 3 - \sqrt3, \ 1 - \sqrt3 \big) = (0.482963, \ 0.836516, \ 0.224144, \ -0.129410) . $$ {#eq:wvlt-four}
Then $(g[-2], g[-1], g[0], g[1]) = (h[3], -h[2], h[1], -h[0])$. For the block signal $x = (3, 5, 4, 8, 13, 11, 7, 5)$ with the period $8$,
$$ a[0] = 3 h[0] + 5 h[1] + 4 h[2] + 8 h[3] = 5.4928 . $$
One step gives
$$ a = (5.4928, \ 10.1143, \ 16.4022, \ 7.5887) , \qquad d = (-1.9319, \ -2.0266, \ 3.2513, \ -0.7071) . $$
The energies are $459.09$ and $18.91$, with the sum $478$. The way back gives $x[2] = h[2] a[0] + h[0] a[1] + g[0] d[1] + g[-2] d[2] = 1.2312 + 4.8849 - 1.6953 - 0.4208 = 4.0000$. On the ramp $(0, 1, \dots, 7)$ the details are $(-2.83, 0, 0, 0)$. The filter sees only the false jump at the end, because $g$ is orthogonal to straight lines. For Haar all four details of the ramp are $-0.71$.
:::

*The start.* The algorithm needs $a_J$ at the finest scale. In practice we have samples $f(2^{-J} k)$. If $\int \varphi = 1$ and $f$ is continuous, then $\varphi_{J, k}$ is short and
$$ a_J[k] = 2^{-J/2} \int_{\mathbb{R}} \overline{\varphi(y)} \, f\big( 2^{-J} (y + k) \big) \, dy \approx 2^{-J/2} f(2^{-J} k) . $$ {#eq:wvlt-start}
So the samples, up to one factor, take the place of $a_J$.

## Filter banks

The algorithm makes sense for sequences, without any functions. A pair of filters with downsampling, together with a pair for the way back, is a **filter bank**. When does it return every signal exactly? Let the analysis filters be $\tilde h$, $\tilde g$ and the synthesis filters $h$, $g$, all finite, and put
$$ \begin{aligned} a[k] &= \sum_n \overline{\tilde h[n - 2k]} \, x[n] , \qquad d[k] = \sum_n \overline{\tilde g[n - 2k]} \, x[n] , \\ y[n] &= \sum_k h[n - 2k] \, a[k] + \sum_k g[n - 2k] \, d[k] . \end{aligned} $$ {#eq:wvlt-bank}
Let $m_0$, $m_1$, $\tilde m_0$, $\tilde m_1$ be the transforms of $h$, $g$, $\tilde h$, $\tilde g$, divided by $\sqrt2$.

::: proposition prop:wvlt-perfect-reconstruction (Perfect reconstruction) {lean="none: the conditions for perfect reconstruction need the filter bank with up and down sampling as maps of l^2 and their responses on the circle, which the Lean files do not develop"}
The bank @eq:wvlt-bank gives $y = x$ for all $x \in \ell^2(\mathbb{Z})$ exactly when, for all $\omega$,
$$ \begin{aligned} m_0(\omega) \, \overline{\tilde m_0(\omega)} + m_1(\omega) \, \overline{\tilde m_1(\omega)} &= 1 , \\ m_0(\omega) \, \overline{\tilde m_0(\omega + \pi)} + m_1(\omega) \, \overline{\tilde m_1(\omega + \pi)} &= 0 . \end{aligned} $$ {#eq:wvlt-perfect}
:::

::: proof
Before the downsampling the first branch has the transform $u(\omega) = \sqrt2 \, \overline{\tilde m_0(\omega)} \, \hat x(\omega)$. Keeping the values at even places gives $\hat a(2\omega) = \frac12 \big( u(\omega) + u(\omega + \pi) \big)$, and the same holds for $d$. The way back gives $\hat y(\omega) = \sqrt2 \, m_0(\omega) \hat a(2\omega) + \sqrt2 \, m_1(\omega) \hat d(2\omega)$. Together
$$ \hat y(\omega) = A(\omega) \, \hat x(\omega) + B(\omega) \, \hat x(\omega + \pi) , $$ {#eq:wvlt-alias}
where $A$ and $B$ are the left sides of the two equations @eq:wvlt-perfect. If $A = 1$ and $B = 0$, then $y = x$. Conversely, let $y = x$ for all $x$. The unit impulse at $0$ gives $A + B = 1$. The impulse at $1$ has $\hat x(\omega + \pi) = -\hat x(\omega)$, so it gives $A - B = 1$. Hence $A = 1$ and $B = 0$.
:::

The first condition says that no frequency is changed. In the second, $\hat x(\omega + \pi)$ is the part of the signal that downsampling folds to the wrong frequency. Each branch has such an error, and the errors of the two branches must cancel. With $\tilde h = h$ and $\tilde g = g$ the two conditions say that the columns of $M(\omega)$ are orthonormal. So a conjugate mirror filter always gives perfect reconstruction, with or without a scaling function.

::: check chk:wvlt-fast
1. A record has $1024$ samples and the filter $8$ taps. Bound the number of operations for a full transform.
2. One step sends $x = \delta$ to $(a, d)$. Find $a$ and $d$ for the filter @eq:wvlt-four, without the period.
3. Analysis: keep the even samples as $a$ and the odd ones as $d$. Which filters are these, and what is the way back?
:::
