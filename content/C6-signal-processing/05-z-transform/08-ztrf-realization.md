---
title: Rounding the coefficients
---

We design a sharp low-pass filter of order 8, round its coefficients to four decimals, and start it. The output grows without bound. What went wrong?

## A sharp filter

The filter lets the frequencies up to $\omega_c = 0.05\pi$ pass. We use the squared gain
$$ |G(i\Omega)|^2 = \frac{1}{1 + e^2\, T_8(\Omega/\Omega_c)^2} , \qquad \Omega_c = \tan\frac{\omega_c}{2} , $$ {#eq:ztrf-chebyshev}
where $T_8$ is the [[chebyshev-polynomial|Chebyshev polynomial]] of degree 8 (@def:bap-chebyshev-t). For $|\Omega| \le \Omega_c$ the squared gain moves between $1$ and $\frac{1}{1 + e^2}$, and outside $T_8$ grows fast. We choose the lower value $-0.5$ dB relative to the gain 1, that is, $1 + e^2 = 10^{0.05}$ and $e = 0.34931$. This is a Chebyshev filter.

Its poles follow from $T_8(\cos u) = \cos 8u$, which holds for complex $u$ too. With $\mu = \frac18 \operatorname{arsinh}\frac1e$ and $\theta_k = \frac{(2k-1)\pi}{16}$ the poles in the left half-plane are
$$ s_k = \Omega_c\, (-\sinh\mu\, \sin\theta_k + i\cosh\mu\, \cos\theta_k) , \qquad k = 1, \dots, 8 . $$ {#eq:ztrf-chebyshev-poles}
Indeed $s_k = i\Omega_c \cos(\theta_k - i\mu)$, and $\cos(8\theta_k - 8i\mu) = \pm i\sinh 8\mu = \pm\frac ie$, so $1 + e^2 T_8^2 = 0$ there. The bilinear transform gives the recursion. All its poles lie near $z = 1$, because the pass band is narrow. The largest modulus is $0.9932$, so the filter is stable.

## Two forms of one filter

::: definition def:ztrf-sections (Direct form, second-order sections) {lean="none: the direct form and the second-order sections are a description of a computation, a cascade of recursions with real coefficients, and not a mathematical statement to state in Lean"}
The *direct form* of a recursion computes @eq:ztrf-recursion as it stands. A **second-order section** is a recursion with $M \le 2$, $N \le 2$ and real coefficients. A filter in sections sends the signal through several sections, one after the other.
:::

By @prop:ztrf-rules[(e)] the transfer function of a chain is the product. Every real recursion can be written in this way, because the real polynomials $A$ and $B$ are products of real factors of degree at most 2.

::: algorithm alg:ztrf-sections (Run a filter in second-order sections)
1. input: a signal $x$ and the sections with the taps $b_0, b_1, b_2$ and the coefficients $a_1, a_2$.
2. for each section: start with $u = v = 0$, and for each sample $x$ in order:
3. | let $y = b_0 x + u$
4. | replace $u$ by $b_1 x + a_1 y + v$, and $v$ by $b_2 x + a_2 y$
5. | the output $y$ is the input of the next section
6. output: the output of the last section.
:::

```go file=examples/C6/ztransform/sections.go region=sections
y := append([]float64(nil), x...)
for _, s := range sections {
    u, v := 0.0, 0.0
    for n, in := range y {
        out := s.B[0]*in + u
        u = s.B[1]*in + s.A[0]*out + v
        v = s.B[2]*in + s.A[1]*out
        y[n] = out
    }
}
return y
```

A section keeps two numbers and needs five multiplications per sample, so order 8 needs $20$, against $17$ in the direct form.

Now round only the numbers $a_j$. (The taps have a common factor, which we keep outside.) In the direct form these are $7.7714, -26.4727, 51.6260, \dots, -0.8353$ with four decimals. The largest pole moves from the modulus $0.9932$ to $1.1839$, and the filter is unstable. In the sections the largest modulus is still $0.9932$. See @fig:ztrf-rounding.

::: figure fig:ztrf-rounding {fig=c6-ztrf-rounding width=1}
The poles of the filter of order 8 near $z = 1$, with a part of the unit circle. Circles: the exact poles. Crosses: the poles after rounding to four decimals. (a) The direct form. Three rounded poles lie outside the circle, and one lies at $1$. (b) The sections. The crosses lie in the circles of the exact poles.
:::

## How far a pole moves

::: proposition prop:ztrf-sensitivity (Motion of a simple root) {lean="none: the motion of a simple root under small changes of the coefficients needs the implicit function theorem for polynomials with a bound in a disc, which Mathlib does not give in this form"}
Let $P(z) = z^N + c_1 z^{N-1} + \dots + c_N$ have the simple root $p$ and the other roots $p_2, \dots, p_N$. There are $\varepsilon_0 > 0$, $\rho > 0$ and $C$ with the following property. If the coefficients change to $c_k + e_k$ with $\varepsilon = \max_k |e_k| \le \varepsilon_0$, then the new polynomial has exactly one root $\tilde p$ with $|\tilde p - p| < \rho$, and
$$ \Big|\, \tilde p - p + \frac{\sum_{k=1}^{N} e_k\, p^{N-k}}{\prod_{j=2}^{N} (p - p_j)} \,\Big| \le C \varepsilon^2 . $$ {#eq:ztrf-sensitivity}
:::

So an error $e$ in one $c_k$ moves the root by about $-e\, p^{N-k}$ divided by the product of the distances to the other roots. For the recursion $c_k = -a_k$, and an error in $a_k$ moves the pole by the same number with the sign $+$. This is the root shift @eq:flp-root-shift with its remainder. The proof is @exr:ztrf-sensitivity.

::: example ex:ztrf-sensitivity (Two forms, two products)
For the filter of order 8 the pole $0.9656 + 0.0304i$ has seven neighbors at small distances, and $1/\prod_j |p - p_j| = 6.4 \cdot 10^6$. Four decimals allow an error of $5 \cdot 10^{-5}$ in each coefficient. Then the first-order term can be larger than $300$, so the estimate says nothing, and the pole can go far. The program finds a stable direct form from nine decimals on. In its section the same pole has one neighbor, its conjugate, at the distance $2 \cdot 0.0304 = 0.0608$. The factor is $16.4$, and the pole moves by less than $0.002$.
:::

The map from the coefficients to the roots has a large [[condition-number|condition number]] when the roots lie close together. So design in factors, store in factors, and run in factors.

::: check chk:ztrf-realization
1. The section $y[n] = 1.8\, y[n-1] - 0.8181\, y[n-2] + x[n]$ has the poles $0.9 \pm 0.09i$. By how much does an error of $0.001$ in $a_2$ move the pole $0.9 + 0.09i$, to first order?
2. Why does the proposition ask for a simple root? Look at $z^2 - e$ for small $e > 0$.
3. How many multiplications per sample do ten sections need, and how many does the direct form of the same filter need?
:::
