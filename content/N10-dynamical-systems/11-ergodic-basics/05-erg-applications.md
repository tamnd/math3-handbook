---
title: Applications
---

The powers of $2$ begin $2, 4, 8, 16, 32, 64, 128, 256, 512, 1024$. Their leading digits are not evenly spread: @fig:erg-benford counts them for $n \le 1000$, and the digit $1$ leads $301$ times, the digit $9$ only $45$ times.

::: figure fig:erg-benford {fig=n10-erg-benford panels=1 width=1.0}
The frequencies of the leading digits $d$ of $2^n$, $n = 1, \ldots, 1000$, as bars, and the numbers $\log_{10}(1 + 1/d)$ as dots. The counts are $301, 176, 125, 97, 79, 69, 56, 52, 45$, each within $0.0025 \cdot 1000$ of $1000 \log_{10}(1 + 1/d)$.
:::

::: definition def:erg-benford (Benford's law)
A sequence of positive numbers obeys **Benford's law** when the following holds for each $d = 1, \ldots, 9$. The proportion of its first $N$ terms with the leading decimal digit $d$ tends to $\log_{10}(1 + 1/d)$ as $N \to \infty$.
:::

The numbers $\log_{10}(1 + 1/d)$ add up to $\log_{10} 10 = 1$. They are $0.30103$, $0.17609$, $0.12494$, $0.09691$, $0.07918$, $0.06695$, $0.05799$, $0.05115$ and $0.04576$.

::: proposition prop:erg-benford (Leading digits of powers of two)
The sequence $2^n$, $n \ge 1$, obeys Benford's law.
:::

::: proof
Write $2^n = 10^{m + s}$ with $m$ an integer and $s = n \log_{10} 2 \bmod 1$. The leading digit of $2^n$ is the integer part of $10^s$, so it is $d$ exactly when $\log_{10} d \le s < \log_{10}(d + 1)$. The number $\log_{10} 2$ is irrational: from $\log_{10} 2 = p/q$ with $p, q \ge 1$ we would get $2^q = 10^p$, but $5$ divides $10^p$ and not $2^q$. So $n \log_{10} 2$ is equidistributed modulo $1$ (@sec:erg-weyl), and the proportion of $n \le N$ with $s$ in $[\log_{10} d, \log_{10}(d + 1))$ tends to the length of this interval.
:::

The proof suggests two ways to count, and the package compares them. One keeps $2^n$ exactly; the other reads the digit from $n \log_{10} 2$ in floating point.

::: algorithm alg:erg-benford (Leading digits of the powers of two)
1. input: a bound $N$
2. exact: keep $2^n$ as base $10^9$ limbs; for $n = 1, \ldots, N$ double it with carries, and read the leading digit from the top limb
3. by logarithms: for $n = 1, \ldots, N$ let $s \leftarrow n \log_{10} 2 \bmod 1$, and count the digit $\lfloor 10^s \rfloor$
4. compare the two tables of counts
:::

The function `LeadingDigits` of the package `ergodic` is the exact method.

```go file=examples/N10/ergodic/ergodic.go region=benford
var c [10]int
limbs := []uint64{1}
for n := 1; n <= N; n++ {
    carry := uint64(0)
    for i, v := range limbs {
        v = 2*v + carry
        limbs[i], carry = v%1e9, v/1e9
    }
    if carry > 0 {
        limbs = append(limbs, carry)
    }
    top := limbs[len(limbs)-1] // 1 <= top < 10^9
    for top >= 10 {
        top /= 10
    }
    c[top]++
}
return c
```

For $N = 10^5$ the counts are $30102$, $17611$, $12492$, $9692$, $7919$, $6695$, $5797$, $5116$ and $4576$, against $10^5 \log_{10}(1 + 1/d)$ in the list above. The test checks the limbs against Go's `math/big` for $N = 2000$, and both methods against each other for $N = 10^5$. The logarithm method has one trap. For $n = 1, 2, 3$ the power $2^n$ is itself a digit, so $s$ equals $\log_{10} d$ exactly, and rounding may put $10^s$ slightly below $d$. For $4 \le n \le 10^5$ the fractional part never comes closer than $1.66 \times 10^{-6}$ to any $\log_{10} d$, far above the rounding error of about $10^{-11}$.

The same argument proves more. A circle homeomorphism (@def:rotn-circle-homeomorphism) with an irrational rotation number need not be conjugate to a rotation, by Denjoy's example of Chapter 6. Its averages still behave.

::: theorem thm:erg-circle-homeo (Circle homeomorphisms)
A circle homeomorphism $f$ with an irrational rotation number $\rho$ is uniquely ergodic.
:::

::: proof
Let $h$ be the semiconjugacy of @thm:rotn-poincare, with $h \circ f = R_\rho \circ h$, and let $J$ be an invariant integral of $f$. For $\psi \in C(\mathbb{S})$ put $K(\psi) = J(\psi \circ h)$. Then $K$ is positive, $K(1) = 1$, and $K(\psi \circ R_\rho) = J(\psi \circ h \circ f) = K(\psi)$. By @thm:erg-rotation, $K(\psi) = \int_0^1 \psi \, dt$.

It remains to squeeze a given $\varphi \in C(\mathbb{S})$ between functions $\psi \circ h$. The fibres $h^{-1}(t)$ are disjoint points and closed arcs, so only countably many are arcs. Fix $\varepsilon > 0$, and choose $\delta > 0$ with $|\varphi(x) - \varphi(y)| < \varepsilon$ whenever $x$ and $y$ are within $\delta$. Let $m \ge 2$, and choose $c$ so that the points $s_j = c + j/m$, $0 \le j < m$, have one-point fibres $\{x_j\}$. Since $h$ has a nondecreasing lift, the preimage of the arc $[s_j, s_{j+1}]$ is the arc $I_j$ from $x_j$ to $x_{j+1}$. These $m$ arcs cover the circle and meet only at their ends, so fewer than $1/\delta$ of them are longer than $\delta$.

Let $M_j^+$ and $M_j^-$ be the maximum and the minimum of $\varphi$ on $I_j$. Then $M_j^+ - M_j^- < \varepsilon$, except for fewer than $1/\delta$ values of $j$, where it is at most $2\|\varphi\|$. Take $\psi^+$ piecewise linear, equal to $M_j^+$ on $[s_j + \eta, s_{j+1} - \eta]$ and to $\max(M_{j-1}^+, M_j^+)$ at $s_j$, with $\eta > 0$ so small that $\int_0^1 \psi^+ \, dt \le \frac1m \sum_j M_j^+ + \frac\varepsilon2$. Then $\psi^+ \ge M_j^+$ on $[s_j, s_{j+1}]$, so $\psi^+ \circ h \ge \varphi$ on each $I_j$, that is, everywhere. Build $\psi^-$ likewise from the $M_j^-$, so that $\psi^- \circ h \le \varphi$. By positivity of $J$,
$$ \int_0^1 \psi^- \, dt \le J(\varphi) \le \int_0^1 \psi^+ \, dt , \qquad \int_0^1 (\psi^+ - \psi^-) \, dt \le \varepsilon + \frac{2\|\varphi\|}{m \delta} + \varepsilon . $$
For $m$ large the right side is below $3\varepsilon$. The bounds do not depend on $J$, so $J(\varphi)$ is determined.
:::

For the rotation itself, every orbit visits an arc $[a, b)$ with the frequency $b - a$, by @sec:erg-weyl, and the discrepancy bounds the error. For the golden $\alpha$, $x = 0$ and $N = 10^5$, $N D_N^* = 2.6133$, so the arc gets its share $10^5 (b - a)$ up to $5.23$ points.

::: check chk:erg-applications
1. Which leading digit has $2^{10}$, and in which interval does $10 \log_{10} 2 \bmod 1$ lie?
2. Does the sequence $3^n$ obey Benford's law? Does $10^n$?
3. In the proof of @thm:erg-circle-homeo, why are only countably many fibres $h^{-1}(t)$ arcs?
:::
