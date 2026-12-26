---
title: The logarithmic derivative
---

On a disc where $f$ has no zero, $f = e^{g}$ for a holomorphic $g$, and $g' = f'/f$. So the quotient $f'/f$ is the derivative of a logarithm of $f$, even where no logarithm of $f$ exists on the whole domain. It turns products into sums, and its poles mark the zeros and the poles of $f$.

## Definition and rules

::: definition def:argp-log-derivative (Logarithmic derivative)
Let $f$ be meromorphic on an open set $U$ (@def:laur-meromorphic), and not identically $0$ on any component of $U$. The **logarithmic derivative** of $f$ is the meromorphic function $f'/f$ on $U$.
:::

::: lean def:argp-log-derivative
:::

The quotient $f'/f$ is holomorphic at each point where $f$ is holomorphic and not $0$. Its other singular points lie among the zeros and the poles of $f$. These form a set with no limit point in $U$, by @prop:cif-zeros-isolated on each component and by the definition of a meromorphic function.

The rules follow from the rules for derivatives. For $f$ and $g$ meromorphic and not $0$,
$$ \frac{(fg)'}{fg} = \frac{f'}{f} + \frac{g'}{g} , \qquad \frac{(f/g)'}{f/g} = \frac{f'}{f} - \frac{g'}{g} , \qquad \frac{(f^n)'}{f^n} = n \, \frac{f'}{f} \quad (n \in \mathbb{Z}) . $$ {#eq:argp-log-rules}
If $f = e^{g}$, then $f'/f = g'$. For a polynomial $p(z) = c (z - z_1) \cdots (z - z_n)$, with the zeros repeated by their order, the first rule gives
$$ \frac{p'(z)}{p(z)} = \sum_{j = 1}^{n} \frac{1}{z - z_j} . $$ {#eq:argp-polynomial-log}
The constant $c$ has no effect. For a rational function, the zeros of the denominator add the terms $-1/(z - b)$.

## Residues of the logarithmic derivative

::: proposition prop:argp-log-derivative-residues (Residues of $f'/f$) {lean="none: this library has only the points where f is not zero, not the residues at zeros and poles"}
Let $f$ be meromorphic on $U$ and not identically $0$ near $a \in U$.

1. If $f$ has a zero of order $m$ at $a$, then $f'/f$ has a simple pole at $a$ with the residue $m$.
2. If $f$ has a pole of order $m$ at $a$, then $f'/f$ has a simple pole at $a$ with the residue $-m$.
3. If $f$ is holomorphic at $a$ with $f(a) \ne 0$, then $f'/f$ is holomorphic at $a$.
:::

::: proof
In each case $f(z) = (z - a)^k g(z)$ on a disc about $a$, with $k \in \mathbb{Z}$ and $g$ holomorphic with no zero on the disc. For a zero of order $m$ this is @prop:cif-factor with $k = m$. For a pole of order $m$ it is @thm:laur-pole-order with $k = -m$. In the third case $k = 0$ and $g = f$. By @eq:argp-log-rules,
$$ \frac{f'(z)}{f(z)} = \frac{k}{z - a} + \frac{g'(z)}{g(z)} , $$
and $g'/g$ is holomorphic on the disc. So $\operatorname{Res}(f'/f, a) = k$ (@def:res-residue).
:::

::: example ex:argp-log-derivative (Three logarithmic derivatives)
For $f(z) = \sin z$, the logarithmic derivative is $\cot z$. Each zero $k\pi$ of $\sin z$ is simple, so $\cot z$ has a simple pole with the residue $1$ at each $k\pi$. For $f(z) = z^2/(z - 1)^3$, the rules give $f'/f = 2/z - 3/(z - 1)$, with the residues $2$ and $-3$. For $f(z) = e^{z^2}$ the logarithmic derivative is $2z$, which has no pole, since $f$ has no zero.
:::

## The logarithmic derivative as the change of a logarithm

Let $\gamma \colon [\alpha, \beta] \to U$ be a piecewise smooth curve on which $f$ is holomorphic and has no zero. Then $f \circ \gamma$ is a piecewise smooth curve that avoids $0$, and $(f \circ \gamma)'(t) = f'(\gamma(t)) \gamma'(t)$ by the chain rule. Hence
$$ \int_\gamma \frac{f'(z)}{f(z)} \, dz = \int_\alpha^\beta \frac{(f \circ \gamma)'(t)}{f(\gamma(t))} \, dt = \int_{f \circ \gamma} \frac{dw}{w} . $$ {#eq:argp-substitution}
The integral of $f'/f$ along $\gamma$ is the integral of $dw/w$ along the image curve. In the proof of @thm:cint-index-integer, the integral $h(t)$ of $dw/w$ along a curve is a logarithm of the curve that moves continuously with $t$, up to a constant. So
$$ \int_\gamma \frac{f'}{f} \, dz = \log |f(\gamma(\beta))| - \log |f(\gamma(\alpha))| + i \, \Delta_\gamma \arg f , $$ {#eq:argp-change}
where $\Delta_\gamma \arg f$ is the change of a continuous choice of the argument of $f(\gamma(t))$.

For a closed curve the first two terms cancel, and the integral is $i$ times the change of the argument. This change is a multiple of $2\pi$, since $f$ returns to its first value. The next section shows that this multiple counts the zeros minus the poles inside the curve.

## Power sums of the roots of a polynomial

For $|z| > \max_j |z_j|$, each term of @eq:argp-polynomial-log is a geometric series:
$$ \frac{p'(z)}{p(z)} = \sum_{j = 1}^{n} \frac{1}{z} \cdot \frac{1}{1 - z_j/z} = \sum_{k = 0}^{\infty} \frac{s_k}{z^{k + 1}} , \qquad s_k = \sum_{j = 1}^{n} z_j^k . $$ {#eq:argp-power-series}
So the Laurent coefficients of $p'/p$ at $\infty$ are the power sums $s_k$ of the roots. The coefficient $s_0 = n$ counts the roots. For $p(z) = z^3 - 1$ we get $p'/p = 3z^2/(z^3 - 1) = 3 z^{-1} (1 - z^{-3})^{-1} = 3 z^{-1} + 3 z^{-4} + \dots$, so $s_0 = 3$, $s_1 = s_2 = 0$ and $s_3 = 3$. The roots are the cube roots of unity, and each has the cube $1$. @sec:argp-counting computes the same sums for the zeros of a function that is not a polynomial.

::: check chk:argp-log-derivative
1. Find the logarithmic derivative of $f(z) = (z - 2)^3 e^{z}/(z + 1)$, and its residues.
2. Find the residue of $\tan z$ at $\pi/2$ by writing $\tan z = -(\cos z)'/\cos z$.
3. Let $p(z) = z^2 - 2z + 5$. Find $s_1$ and $s_2$ for its roots from @eq:argp-power-series, without solving for the roots.
:::
