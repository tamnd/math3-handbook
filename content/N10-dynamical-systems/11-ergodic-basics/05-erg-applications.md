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
Let $h$ be the semiconjugacy of @thm:rotn-poincare, with $h \circ f = R_\rho \circ h$, and let $J$ be an invariant integral of $f$. For $\psi \in C(\mathbb{S})$ put $K(\psi) = J(\psi \circ h)$. Then $K$ is positive, $K(1) = 1$, and $K(\psi \circ R_\rho) = J(\psi \circ h \circ f) = K(\psi)$. By @thm:erg-rotation, $K(\psi) = \int_0^1 \psi \, dt$. If $h$ is a homeomorphism, every $\varphi$ is $\psi \circ h$ with $\psi = \varphi \circ h^{-1}$, so $J$ is determined.

Otherwise let $\Omega$ be the Cantor set of @thm:rotn-poincare, the complement of the wandering intervals. Let $\varphi$ vanish outside a closed arc inside a wandering interval $U$. An orbit visits $U$ at most once, so $|A_n \varphi| \le \|\varphi\|/n$, and $J(\varphi) = J(A_n \varphi) \to 0$. The disjoint open arcs of the complement of $\Omega$ are each wandering. If $\varphi \ge 0$ vanishes on $\Omega$, then $\max(\varphi - \eta, 0)$ is a finite sum of such functions, so $J(\max(\varphi - \eta, 0)) = 0$ for every $\eta > 0$ and $J(\varphi) = 0$. Splitting $\varphi = \varphi^+ - \varphi^-$, we get $J(\varphi) \ge 0$ whenever $\varphi \ge 0$ on $\Omega$.

Now fix $\varphi$ and $\varepsilon > 0$. The function $\varphi$ has two values at the ends of each gap of $\Omega$, and only finitely many gaps have values that differ by $\varepsilon$ or more. So there are continuous $\psi^- \le \psi^+$ on $\mathbb{S}$ with $\psi^- \circ h \le \varphi \le \psi^+ \circ h$ on $\Omega$, and $\int (\psi^+ - \psi^-) \, dt \le 2\varepsilon(1 + \|\varphi\|)$ [@katok1995, Chapter 11]. By the last paragraph, $\int \psi^- \, dt \le J(\varphi) \le \int \psi^+ \, dt$. These bounds do not depend on $J$, so $J(\varphi)$ is determined.
:::

For the rotation itself, every orbit visits an arc with a frequency equal to its length, by @sec:erg-weyl applied to $x + n\alpha$, and the discrepancy measures the error. From $x = 0$ and the golden $\alpha$, $N D_N^* = 2.6133$ at $N = 10^5$. So for every $t$ the number of $k < 10^5$ with $k\alpha \bmod 1 < t$ is within $2.62$ of $10^5 t$. An arc $[a, b)$ gets its share $10^5 (b - a)$ up to $5.23$ points.

::: check chk:erg-applications
1. Which leading digit has $2^{10}$, and in which interval does $10 \log_{10} 2 \bmod 1$ lie?
2. Does the sequence $3^n$ obey Benford's law? Does $10^n$?
3. In the proof of @thm:erg-circle-homeo, why can an orbit not visit a wandering interval twice?
:::
