---
title: From a filter to a function
---

So far the scaling function came first and gave the filter. For the construction of new wavelets we go the other way. Let a filter $h$ be given. We look for a $\varphi$ with @eq:wvlt-refinement. If we use @eq:wvlt-refinement-hat again and again, we get
$$ \hat\varphi(\xi) = m_0\Big( \frac{2\pi\xi}{2} \Big) \, m_0\Big( \frac{2\pi\xi}{4} \Big) \cdots m_0\Big( \frac{2\pi\xi}{2^n} \Big) \, \hat\varphi\Big( \frac{\xi}{2^n} \Big) . $$ {#eq:wvlt-iterate}
For $n \to \infty$ the last factor tends to $\hat\varphi(0)$. So the filter determines $\hat\varphi$, up to this constant, as an infinite product.

::: theorem thm:wvlt-cohen (From the filter to the scaling function) {lean="none: Cohen's condition needs the infinite product of the filter response and its convergence in L^2 of the line, which Mathlib does not have"}
Let $h[n]$ be $0$ except for $N_1 \le n \le N_2$, let $\sum_n h[n] = \sqrt2$, and let $h$ be a conjugate mirror filter. Suppose that $m_0(\omega) \ne 0$ for $|\omega| \le \frac\pi2$. Then the product
$$ \Phi(\xi) = \prod_{j=1}^\infty m_0\Big( \frac{2\pi\xi}{2^j} \Big) $$ {#eq:wvlt-product}
converges for every $\xi$, and it is the transform of a function $\varphi \in L^2(\mathbb{R})$ that is $0$ outside $[N_1, N_2]$. This $\varphi$ is the scaling function of a multiresolution analysis, with the filter $h$.
:::

::: proof
*Step 1: the product converges.* The function $m_0$ is a trigonometric polynomial with $m_0(0) = 1$, so $|m_0(\omega) - 1| \le C|\omega|$. Hence $\sum_j |m_0(2\pi\xi/2^j) - 1|$ converges uniformly for $\xi$ in a bounded set. So $\Phi$ is continuous, and $\Phi(\xi) = 0$ only if one of the factors is $0$. By @eq:wvlt-cmf $|m_0| \le 1$, so $|\Phi| \le 1$.

*Step 2: the finite products.* Let $\Phi_n(\xi) = \prod_{j=1}^n m_0(2\pi\xi/2^j)$ for $|\xi| \le 2^{n - 1}$, and $\Phi_n(\xi) = 0$ elsewhere. We show by induction that
$$ \int_{\mathbb{R}} |\Phi_n(\xi)|^2 \, e^{-2\pi i k\xi} \, d\xi = \begin{cases} 1 & k = 0 , \\ 0 & k \ne 0 , \end{cases} \qquad k \in \mathbb{Z} . $$ {#eq:wvlt-finite-products}
For $n = 0$ the function $\Phi_0$ is the indicator of $[-\frac12, \frac12]$, and the claim is clear. Let $n \ge 1$. The factors with $j < n$ and the exponential have the period $2^{n - 1}$ in $\xi$. When $\xi$ grows by $2^{n - 1}$, the argument of the last factor grows by $\pi$. We cut the interval of length $2^n$ into two of length $2^{n - 1}$ and add. By @eq:wvlt-cmf the last factors add up to $1$, and the integral for $n - 1$ remains.

*Step 3: the limit.* By Step 1 $\Phi_n(\xi) \to \Phi(\xi)$ for every $\xi$. Fatou's lemma and @eq:wvlt-finite-products with $k = 0$ give $\int |\Phi|^2 \le 1$. So $\Phi$ is the transform of a function $\varphi \in L^2(\mathbb{R})$. Now we use the hypothesis on the zeros. For $|\eta| \le \frac12$ all points $2\pi\eta/2^j$ lie in $[-\frac\pi2, \frac\pi2]$, so $\Phi(\eta) \ne 0$. By continuity there is a $c > 0$ with $|\Phi(\eta)| \ge c$ for $|\eta| \le \frac12$. For $|\xi| \le 2^{n - 1}$ we have $\Phi(\xi) = \Phi_n(\xi) \, \Phi(2^{-n} \xi)$, and therefore
$$ |\Phi_n(\xi)| \le \frac1c \, |\Phi(\xi)| \qquad \text{for all } \xi \text{ and } n . $$ {#eq:wvlt-domination}
So $\frac{1}{c^2} |\Phi|^2$ is an integrable bound for all $|\Phi_n|^2$. By dominated convergence @eq:wvlt-finite-products holds for $\Phi$ as well. By Plancherel's theorem $\langle \varphi, \varphi(\cdot - k) \rangle$ is $1$ for $k = 0$ and $0$ for $k \ne 0$, so the translates of $\varphi$ are orthonormal.

*Step 4: the support.* The product $\prod_{j=1}^n m_0(2\pi\xi/2^j)$, without a cut, is a finite sum $\sum_q w_q \, e^{-2\pi i q\xi}$. Here $q$ runs over the sums $\sum_{j=1}^n n_j 2^{-j}$ with integers $N_1 \le n_j \le N_2$. So $q$ lies between $(1 - 2^{-n}) N_1$ and $(1 - 2^{-n}) N_2$. Let $u$ be a smooth function with compact support that is $0$ on a neighborhood of $[N_1, N_2]$. The product is at most $1$ in size and tends to $\Phi$, and $\hat u$ is integrable. By @thm:ftr-inversion and dominated convergence
$$ \int_{\mathbb{R}} \varphi(x) \, u(x) \, dx = \int_{\mathbb{R}} \Phi(\xi) \, \hat u(-\xi) \, d\xi = \lim_{n \to \infty} \sum_q w_q \, u(q) = 0 , $$ {#eq:wvlt-support}
because for large $n$ all points $q$ lie in the neighborhood where $u = 0$. So $\varphi = 0$ almost everywhere outside $[N_1, N_2]$.

*Step 5: the end.* From @eq:wvlt-product, $\Phi(\xi) = m_0(\pi\xi) \, \Phi(\frac\xi2)$. This is the refinement equation for $\varphi$. A function in $L^2$ with bounded support is in $L^1$, and $\hat\varphi(0) = \Phi(0) = 1$. So part 3 of @prop:wvlt-refinement gives the multiresolution analysis.
:::

The wavelet $\psi$ of @eq:wvlt-psi is then a finite sum of the functions $\varphi(2x - n)$, so it has a bounded support as well. A few numbers in a computer give an orthonormal basis of $L^2(\mathbb{R})$.

The hypothesis on the zeros of $m_0$ cannot be left out.

::: example ex:wvlt-stretched (A filter that fails)
Let $h[0] = h[3] = \frac{1}{\sqrt2}$, with all other taps $0$. Then $m_0(\omega) = \frac12 (1 + e^{-3i\omega})$, and
$$ |m_0(\omega)|^2 + |m_0(\omega + \pi)|^2 = \cos^2 \tfrac{3\omega}{2} + \sin^2 \tfrac{3\omega}{2} = 1 . $$
So $h$ is a conjugate mirror filter with the sum $\sqrt2$, and as a filter bank it works perfectly. Its $m_0$ is that of Haar at the point $3\omega$. So the product is $\Phi(\xi) = \hat{\mathbf{1}}_{[0, 1)}(3\xi)$ and
$$ \varphi = \tfrac13 \, \mathbf{1}_{[0, 3)} . $$ {#eq:wvlt-stretched}
Here $\lVert \varphi \rVert^2 = \frac13$, and the translates overlap: $\langle \varphi, \varphi(\cdot - 1) \rangle = \frac29$ and $\langle \varphi, \varphi(\cdot - 2) \rangle = \frac19$. They are not orthogonal. The theorem does not apply, since $m_0(\frac\pi3) = 0$ (@fig:wvlt-cohen).
:::

::: figure fig:wvlt-cohen {fig=c6-wvlt-cohen width=0.95}
Left: $|m_0|^2$ on $[-\pi, \pi]$ for the filter $\frac{1}{\sqrt2}(1, 0, 0, 1)$ (solid) and for Haar (dashed). The solid curve has zeros at $\pm\frac\pi3$, inside the marked interval $[-\frac\pi2, \frac\pi2]$. Right: the function $\varphi = \frac13 \mathbf{1}_{[0, 3)}$ of the first filter and its first translate. They overlap on an interval of length $2$.
:::

The condition on $[-\frac\pi2, \frac\pi2]$ is sufficient, and Cohen found one that is necessary as well. Take a finite conjugate mirror filter with the sum $\sqrt2$. The translates of $\varphi$ are orthonormal exactly when there is a compact set $K$ with three properties. It contains a neighborhood of $0$, its translates by $2\pi\mathbb{Z}$ cover $\mathbb{R}$ and overlap only in a null set, and $m_0(2^{-j} \omega) \ne 0$ for all $\omega \in K$ and $j \ge 1$. We state this without proof [@cohen1990; @daubechies1992, Chapter 6]. In the theorem $K = [-\pi, \pi]$.

## Drawing the function

The functions of this chapter have no formulas, but we can compute their values at all points $k 2^{-n}$. The refinement equation gives the values on the grid of step $2^{-s - 1}$ from those on the grid of step $2^{-s}$. This is the **cascade algorithm**.

::: algorithm alg:wvlt-cascade (The cascade)
1. input: a real filter $h[0], \dots, h[L - 1]$ with the sum $\sqrt2$, a list $v$ that belongs to the integers, and a number $n$ of steps
2. for $s = 0, \dots, n - 1$ replace $v$ by the list $v'[k] = \sqrt2 \sum_{l=0}^{L-1} h[l] \, v[k - 2^s l]$, where $v$ is $0$ outside its range
3. output: $v[k]$, which stands for the value at $k 2^{-n}$
:::

```go file=examples/C6/wavelet/wavelet.go region=cascade

// Cascade replaces the list v, which belongs to the integers, by the list
// that belongs to the points k/2^n.
func Cascade(h, v []float64, n int) []float64 {
    for s := range n {
        w := make([]float64, len(v)+(len(h)-1)<<s)
        for l, c := range h {
            for k, y := range v {
                w[k+l<<s] += math.Sqrt2 * c * y
            }
        }
        v = w
    }
    return v
}

```

There are two ways to start. If $v[k] = \varphi(k)$ and $\varphi$ is continuous, then all values are exact, because step 2 is @eq:wvlt-refinement at the points $k 2^{-s-1}$. If $v = (1)$, the start is the box $\mathbf{1}_{[0, 1)}$, and after $n$ steps we have a step function with steps of length $2^{-n}$. The transform of the list is then $2^n \prod_{s=0}^{n-1} m_0(2^s \omega)$. By @eq:wvlt-synthesis-hat the way back @eq:wvlt-up from $a_0 = \delta$ and $d_0 = d_1 = \dots = 0$ gives an $a_n$ with the transform $2^{n/2} \prod_{s=0}^{n-1} m_0(2^s \omega)$, so $v = 2^{n/2} a_n$. Now let $h$ be as in @thm:wvlt-cohen, so that the translates of $\varphi$ are orthonormal. Then $\varphi$ itself has these coefficients $a_0$ and $d_j$. So after $n$ steps
$$ v[k] = 2^{n/2} \langle \varphi_{n, k}, \varphi \rangle = \int_{\mathbb{R}} \varphi(y) \, \varphi\big( 2^{-n} (k + y) \big) \, dy . $$ {#eq:wvlt-cascade-value}
Since $\int \varphi = 1$, this is a mean of the values of $\varphi$ near $k 2^{-n}$. If $\varphi$ is also continuous, the steps converge to it uniformly, because $\varphi$ has bounded support and so is uniformly continuous. For the stretched filter of @ex:wvlt-stretched the translates are not orthonormal, and the steps do not converge to $\varphi$ in this way.

::: example ex:wvlt-cascade-four (The cascade for four taps)
For the filter @eq:wvlt-four $\varphi$ lives on $[0, 3]$. If it is continuous, then $\varphi(0) = \varphi(3) = 0$, and @eq:wvlt-refinement at $x = 1$ and $x = 2$ reads
$$ \varphi(1) = \sqrt2 \, \big( h[0] \varphi(2) + h[1] \varphi(1) \big) , \qquad \varphi(2) = \sqrt2 \, \big( h[2] \varphi(2) + h[3] \varphi(1) \big) . $$
Both equations say $\varphi(2) = (\sqrt3 - 2) \, \varphi(1)$. By @eq:wvlt-orthonormal and $\hat\varphi(0) = 1$ we have $\hat\varphi(k) = 0$ for the integers $k \ne 0$, so by @prop:psum-periodization-coefficients the function $\sum_k \varphi(x - k)$ is constant, with the integral $1$ over a period. So $\varphi(1) + \varphi(2) = 1$, and
$$ \varphi(1) = \frac{1 + \sqrt3}{2} = 1.3660 , \qquad \varphi(2) = \frac{1 - \sqrt3}{2} = -0.3660 . $$ {#eq:wvlt-integers}
One step gives $\varphi(\frac12) = 0.9330$, $\varphi(\frac32) = 0$ and $\varphi(\frac52) = 0.0670$. From these values the cascade is exact. From $v = (1)$ the largest error is $0.193$ after $6$ steps and $0.0205$ after $12$ steps. @fig:wvlt-cascade shows the first six.
:::

::: figure fig:wvlt-cascade {fig=c6-wvlt-cascade width=0.95}
Six steps of the cascade for the filter @eq:wvlt-four, started from the box $\mathbf{1}_{[0, 1)}$. Each step halves the length of the steps, and the integral stays $1$. The thin curve is $\varphi$, computed from its values at the integers.
:::

::: check chk:wvlt-cascade
1. Compute the product @eq:wvlt-product for Haar from the refinement equation of the box.
2. On which interval do $\varphi$ and $\psi$ live for a filter with $h[n] = 0$ except for $0 \le n \le 5$?
3. What does the cascade from $v = (1)$ give after one step for the filter of @ex:wvlt-stretched?
:::
