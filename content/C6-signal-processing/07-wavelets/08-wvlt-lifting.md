---
title: Symmetry and lifting
---

The filters of @thm:wvlt-daubechies for $p \ge 2$ are not symmetric, and the functions in @fig:wvlt-daubechies lean to one side. For an image this is a drawback. A symmetric filter treats left and right in the same way, and it can continue a record by reflection at its ends. But symmetry and orthonormal translates do not go together.

::: proposition prop:wvlt-symmetric (Symmetric filters) {lean="none: the case of the symmetric real conjugate mirror filter needs a computation with the Fourier series of the filter and its polynomial factors, which has no short proof from Mathlib"}
Let $h$ be a real conjugate mirror filter with finitely many taps and the sum $\sqrt2$. If $h[M - n] = h[n]$ for some integer $M$ and all $n$, then $h$ has exactly two nonzero taps, and both are $\frac{1}{\sqrt2}$.
:::

So such a filter is that of Haar, possibly stretched and moved, as in @ex:wvlt-stretched. The idea of the proof is that for odd $M$ the taps at odd places are the taps at even places in the reverse order. Then @eq:wvlt-cmf fixes the size of one trigonometric polynomial at every frequency. @exr:wvlt-symmetric gives the steps.

## Two filter pairs

The way out is to use one pair of filters for the analysis and another for the synthesis. @prop:wvlt-perfect-reconstruction allows this. Let $h$ and $\tilde h$ be finite filters with
$$ m_0(\omega) \, \overline{\tilde m_0(\omega)} + m_0(\omega + \pi) \, \overline{\tilde m_0(\omega + \pi)} = 1 , $$ {#eq:wvlt-two-filters}
and put $g[n] = (-1)^n \overline{\tilde h[1 - n]}$ and $\tilde g[n] = (-1)^n \overline{h[1 - n]}$. Then @eq:wvlt-m1 holds with $\tilde m_0$ for $m_1$ and with $m_0$ for $\tilde m_1$, and both equations of @eq:wvlt-perfect follow. For $\tilde h = h$ we are back at conjugate mirror filters.

::: definition def:wvlt-biorthogonal (Biorthogonal wavelets) {lean="none: Mathlib has no dilation and translation operators on L^2 of the line, so biorthogonal wavelets have no short definition there"}
Two functions $\psi, \tilde\psi \in L^2(\mathbb{R})$ are a pair of **biorthogonal wavelets** if
$$ \langle \tilde\psi_{j, k}, \psi_{j', k'} \rangle = \begin{cases} 1 & (j, k) = (j', k') , \\ 0 & \text{otherwise} , \end{cases} \qquad f = \sum_{j, k} \langle \tilde\psi_{j, k}, f \rangle \, \psi_{j, k} \quad \text{for all } f \in L^2(\mathbb{R}) . $$ {#eq:wvlt-biorthogonal}
Here the series converges in $L^2(\mathbb{R})$, in every order of its terms.
:::

The wavelet $\tilde\psi$ measures the signal, and $\psi$ builds it. The energy of the coefficients is no longer exactly the energy of $f$.

::: example ex:wvlt-five-three (The pair with 5 and 3 taps)
The equation @eq:wvlt-bezout for $p = 2$ is $(1 - y)^2 (1 + 2y) + y^2 (3 - 2y) = 1$. We used it with one factor and its conjugate. Now we give $1 - y$ to $m_0$ and $(1 - y)(1 + 2y)$ to $\tilde m_0$. Both are real and even. With $2 \cos \omega = e^{i\omega} + e^{-i\omega}$ the taps are
$$ h = \tfrac{\sqrt2}{4} \, (1, 2, 1) , \qquad \tilde h = \tfrac{\sqrt2}{8} \, (-1, 2, 6, 2, -1) , $$ {#eq:wvlt-five-three}
both with the middle at $n = 0$, and @eq:wvlt-two-filters holds. The synthesis function $\varphi$ is the hat of @ex:wvlt-hat, moved to the middle. The two wavelets are symmetric about $\frac12$, and each has two vanishing moments.
:::

Cohen, Daubechies and Feauveau found when such filters give biorthogonal wavelets, and they built symmetric pairs with any number of vanishing moments. The pair @eq:wvlt-five-three is one of theirs [@cohendaubechiesfeauveau1992].

## Lifting

There is a simple way to build filter banks that cannot fail. Split a sequence $x$ into its even and odd samples, $e[k] = x[2k]$ and $o[k] = x[2k + 1]$. In a smooth signal the even neighbors predict each odd sample well. So we keep the error of the prediction, and then use it to correct the even samples:
$$ d = o - P(e) , \qquad s = e + U(d) . $$ {#eq:wvlt-lifting}

::: proposition prop:wvlt-lifting (Lifting)
Let $P$ and $U$ be any maps from the set of all sequences to itself. Then $x \mapsto (s, d)$ in @eq:wvlt-lifting is one to one and onto, with the inverse
$$ e = s - U(d) , \qquad o = d + P(e) . $$ {#eq:wvlt-lifting-back}
If $P$ and $U$ send sequences of integers to sequences of integers, then the map is also one to one and onto between sequences of integers.
:::

::: lean prop:wvlt-lifting
:::

The proof is that each step is undone by the same step with the other sign, because it changes only one half of the data by a function of the other half (@exr:wvlt-lifting). This is the **lifting scheme** of Sweldens. The maps $P$ and $U$ need not be linear, so they may contain rounding.

If $P$ is the mean of the two even neighbors and $U$ a quarter of the sum of the two neighboring details, we get
$$ d[k] = x[2k + 1] - \frac{x[2k] + x[2k + 2]}{2} , \qquad s[k] = x[2k] + \frac{d[k - 1] + d[k]}{4} . $$ {#eq:wvlt-lifting-five-three}
Put $d$ into the second formula. Then $s$ has the taps $\frac18 (-1, 2, 6, 2, -1)$, the filter $\tilde h$ of @eq:wvlt-five-three up to the factor $\sqrt2$. The taps of $d$ are $(-\frac12, 1, -\frac12)$, the filter $\tilde g$ up to the factor $-\sqrt2$. So this is, up to these factors, the transform of the pair with 5 and 3 taps. It needs fewer operations than the two filters, and no second place in the memory.

::: algorithm alg:wvlt-lifting (Integer transform with 5 and 3 taps)
1. input: integers $x[0], \dots, x[N - 1]$ with even $N$
2. set $x[N] = x[N - 2]$; for $0 \le k < \frac N2$ set $d[k] = x[2k + 1] - \lfloor (x[2k] + x[2k + 2])/2 \rfloor$
3. set $d[-1] = d[0]$; for $0 \le k < \frac N2$ set $s[k] = x[2k] + \lfloor (d[k - 1] + d[k] + 2)/4 \rfloor$
4. output: $s$ and $d$
5. the way back: first $x[2k] = s[k] - \lfloor (d[k - 1] + d[k] + 2)/4 \rfloor$ for all $k$, then $x[2k + 1] = d[k] + \lfloor (x[2k] + x[2k + 2])/2 \rfloor$
:::

```go file=examples/C6/wavelet/wavelet.go region=lift

// Lift computes the integer transform with 5 and 3 taps. A shift to the
// right by one bit is a division by 2, rounded down.
func Lift(x []int) (s, d []int) {
    N := len(x)
    s, d = make([]int, N/2), make([]int, N/2)
    for k := range d {
        d[k] = x[2*k+1] - predict(x, k)
    }
    for k := range s {
        s[k] = x[2*k] + correct(d, k)
    }
    return s, d
}

// Unlift undoes Lift.
func Unlift(s, d []int) []int {
    x := make([]int, 2*len(s))
    for k := range s {
        x[2*k] = s[k] - correct(d, k)
    }
    for k := range d {
        x[2*k+1] = d[k] + predict(x, k)
    }
    return x
}

func predict(x []int, k int) int {
    right := min(2*k+2, len(x)-2)
    return (x[2*k] + x[right]) >> 1
}

func correct(d []int, k int) int {
    return (d[max(k-1, 0)] + d[k] + 2) >> 2
}

```

::: example ex:wvlt-lifting (The block signal in integers)
For $x = (3, 5, 4, 8, 13, 11, 7, 5)$ and $x[8] = x[6] = 7$ the details are
$$ d = \big( 5 - 3 , \ 8 - \lfloor \tfrac{17}{2} \rfloor , \ 11 - 10 , \ 5 - 7 \big) = (2, 0, 1, -2) . $$
The corrections $\lfloor (d[k - 1] + d[k] + 2)/4 \rfloor$ are $1$, $1$, $0$, $0$. So $s = (4, 5, 13, 7)$. Step 5 subtracts the same corrections and gets the even samples $3$, $4$, $13$, $7$ back. Then it adds the same predictions $3$, $8$, $10$, $7$ and gets the odd samples. Nothing is lost by the rounding.
:::

The picture format JPEG 2000 uses this transform for compression without loss. The method is general: every finite filter bank with perfect reconstruction is a product of lifting steps, up to constant factors and moves. Daubechies and Sweldens proved this in 1998, with Euclid's algorithm for polynomials in $e^{i\omega}$ and $e^{-i\omega}$ [@mallat2009, Section 7.8].

::: check chk:wvlt-lifting
1. For which $M$ is the Haar filter $h[0] = h[1] = \frac{1}{\sqrt2}$ symmetric? Can $M$ be even for another filter in @prop:wvlt-symmetric?
2. In @eq:wvlt-lifting let $P(e) = e$ and $U(d) = \frac d2$. Which transform is this?
3. Undo @alg:wvlt-lifting for $s = (4, 5)$ and $d = (2, 0)$.
:::
