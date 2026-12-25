---
title: The conjecture
---

By @thm:bsdm-continuation the function $L(E, s)$ is entire. Section 12.1 suggested that a curve of rank $r$ has a zero of order $r$ at $s = 1$. This section states the conjecture and tests it on the four curves.

## The analytic rank

::: definition def:bsdm-analytic-rank (Analytic rank)
Let $E$ be an elliptic curve over $\mathbb{Q}$. The **analytic rank** $r_{\mathrm{an}}$ of $E$ is the order of vanishing of $L(E, s)$ at $s = 1$: the least $k \ge 0$ with $L^{(k)}(E, 1) \ne 0$.
:::

The order is finite, since $L(E, s)$ is not the zero function: by @prop:bsdm-convergence it tends to $a_1 = 1$ as $s \to +\infty$ along the reals.

The root number fixes the parity of $r_{\mathrm{an}}$. Put $s = 1 + u$ in @eq:bsdm-functional-equation. It reads $\Lambda(E, 1 + u) = w(E)\,\Lambda(E, 1 - u)$, so $\Lambda(E, 1 + u)$ is an even function of $u$ when $w(E) = 1$ and an odd one when $w(E) = -1$. Its Taylor series at $u = 0$ then has only even or only odd powers. The factor $(\sqrt{N}/2\pi)^s\Gamma(s)$ is holomorphic and nonzero at $s = 1$, so $\Lambda$ and $L$ vanish to the same order there. Hence
$$ w(E) = (-1)^{r_{\mathrm{an}}} . $$ {#eq:bsdm-parity}
In particular $L(E, 1) = 0$ whenever $w(E) = -1$. For 37a and 5077a the root number is $-1$, so $L(E, 1) = 0$ without any computation.

## The statement

Birch and Swinnerton-Dyer stated the conjecture for curves with complex multiplication, where the continuation of $L(E, s)$ was known [@birch1965]. Today it is stated for every curve over $\mathbb{Q}$. Its two parts form the **Birch and Swinnerton-Dyer conjecture**.

::: remark rem:bsdm-weak (The weak form)
For every elliptic curve $E$ over $\mathbb{Q}$, the rank of $E(\mathbb{Q})$ equals the analytic rank $r_{\mathrm{an}}$.
:::

The strong form needs four more quantities. The real period $\Omega_E$ is the integral of $|\omega|$ over $E(\mathbb{R})$ for a minimal equation (@def:ctor-real-period). The regulator $R_E$ is the determinant of $(\tfrac12\langle P_i, P_j \rangle)$ for generators $P_1, \dots, P_r$ of $E(\mathbb{Q})$ modulo torsion (Chapter 4), and $R_E = 1$ when $r = 0$. The Tamagawa number $c_p$ is the index $[E(\mathbb{Q}_p) : E_0(\mathbb{Q}_p)]$, where $E_0(\mathbb{Q}_p)$ is the subgroup of points that reduce to nonsingular points [@silverman2009, Chapter VII]. It is 1 at good primes. The last is the Tate-Shafarevich group Ш$(E)$, whose 2-torsion Chapter 5 built from 2-coverings. T16 defines the full group by Galois cohomology. Its finiteness is not known in general, so the strong form assumes it.

::: remark rem:bsdm-strong (The strong form)
Let $E$ be an elliptic curve over $\mathbb{Q}$ of rank $r$. Then Ш$(E)$ is finite, of some order $m$, and
$$ \frac{L^{(r)}(E, 1)}{r!} = \frac{m \cdot \Omega_E \cdot R_E \cdot \prod_{p \mid N} c_p}{(\#E(\mathbb{Q})_{\mathrm{tors}})^2} . $$ {#eq:bsdm-strong}
:::

Both forms are remarks because they are not theorems. Section 12.6 lists what is proved. For the four curves of Section 12.1 every Tamagawa number is 1 [@cremona1997]. Then @eq:bsdm-strong predicts $L^{(r)}(E, 1)/r! = m\,\Omega_E R_E/(\#E(\mathbb{Q})_{\mathrm{tors}})^2$, and the computed values give $m$.

## Computing the leading coefficient

The Euler product is useless at $s = 1$, but the integral @eq:bsdm-lambda-integral gives fast series. At $s = 1$ the factor $(\sqrt{N}/2\pi)^s\Gamma(s)$ is $A = \sqrt{N}/2\pi$, and
$$ A\,L(E, 1) = \Lambda(E, 1) = (1 + w)\int_1^\infty g(t)\,dt = (1 + w)\sum_{n \ge 1} a_n \frac{e^{-2\pi n/\sqrt{N}}}{2\pi n/\sqrt{N}} . $$
Dividing by $A$,
$$ L(E, 1) = (1 + w)\sum_{n \ge 1} \frac{a_n}{n}e^{-2\pi n/\sqrt{N}} . $$ {#eq:bsdm-l-one}
For $N = 11$ the factor $e^{-2\pi n/\sqrt{N}}$ falls by $e^{-1.89}$ at each step, and 25 terms give twenty digits.

When $w = -1$ we differentiate @eq:bsdm-lambda-integral instead. Its derivative at $s = 1$ is $2\int_1^\infty g(t)\log t\,dt$. Since $L(E, 1) = 0$, the product rule gives $\Lambda'(E, 1) = A\,L'(E, 1)$. Integration by parts gives $\int_1^\infty e^{-xt}\log t\,dt = E_1(x)/x$, with $E_1$ as below, since $\log 1 = 0$ kills the boundary term. So
$$ L'(E, 1) = 2\sum_{n \ge 1} \frac{a_n}{n}E_1\Bigl(\frac{2\pi n}{\sqrt{N}}\Bigr) , \qquad E_1(x) = \int_1^\infty \frac{e^{-xt}}{t}\,dt . $$ {#eq:bsdm-l-prime}
The same steps work for every $r$. Suppose $w = (-1)^r$ and $L^{(k)}(E, 1) = 0$ for $k < r$. Then $\Lambda^{(r)}(E, 1) = A\,L^{(r)}(E, 1)$, since every other term of the Leibniz rule contains a lower derivative of $L$. Differentiating @eq:bsdm-lambda-integral $r$ times gives $2\int_1^\infty g(t)(\log t)^r\,dt$. One integration by parts turns $(\log t)^r$ into $r(\log t)^{r - 1}/(xt)$, so
$$ \frac{L^{(r)}(E, 1)}{r!} = 2\sum_{n \ge 1}\frac{a_n}{n}G_r\Bigl(\frac{2\pi n}{\sqrt{N}}\Bigr) , \qquad G_r(x) = \frac{1}{(r - 1)!}\int_1^\infty e^{-xt}(\log t)^{r - 1}\frac{dt}{t} . $$ {#eq:bsdm-leading}
For $r = 1$ this is @eq:bsdm-l-prime, and with $G_0(x) = e^{-x}$ it covers @eq:bsdm-l-one too.

::: algorithm alg:bsdm-l-value (The leading coefficient at s = 1)
Input: a minimal Weierstrass equation; its conductor $N$; an order $r \ge 0$ with $w = (-1)^r$.
1. $M \gets \lfloor 45\sqrt{N}/2\pi \rfloor + 1$, so that $e^{-2\pi M/\sqrt{N}} < e^{-45}$
2. compute $a_1, \dots, a_M$ from $a_p$ by @alg:bsdm-ap and @prop:bsdm-local-factor
3. $S \gets 0$
4. for $n = 1, \dots, M$ with $a_n \ne 0$:
5. | $x \gets 2\pi n/\sqrt{N}$
6. | $S \gets S + (a_n/n)\,G_r(x)$, with $G_r(x)$ by Simpson's rule after the change $t = e^u$
7. return $2S$, which is $L^{(r)}(E, 1)/r!$ when $L$ vanishes to order at least $r$
:::

The change $t = e^u$ gives $G_r(x) = \frac{1}{(r - 1)!}\int_0^\infty e^{-xe^u}u^{r - 1}\,du$, with a smooth integrand that dies off fast. The function `Leading` implements the algorithm.

```go file=examples/T4/lseries/lvalue.go region=lvalue
// Leading returns 2 * sum of (a_n/n) G_r(2 pi n/sqrt N) over n >= 1, where
// G_0(x) = exp(-x) and G_r(x) is the integral of exp(-xt) (log t)^(r-1)/t
// over [1, infinity), divided by (r - 1)!. When the root number is
// (-1)^r and L(E, s) vanishes to order at least r at s = 1, this is
// L^(r)(E, 1)/r!. For r = 0 it is L(E, 1), and for r = 1 it is L'(E, 1).
func Leading(c ecfp.Curve, N int64, r int) float64 {
    M := terms(N)
    a := Coefficients(c, M)
    fact := 1.0
    for i := 2; i < r; i++ {
        fact *= float64(i)
    }
    s := 0.0
    for n := 1; n <= M; n++ {
        if a[n] == 0 {
            continue
        }
        x := 2 * math.Pi * float64(n) / math.Sqrt(float64(N))
        g := math.Exp(-x)
        if r > 0 {
            g = tail(x, -1, r-1) / fact
        }
        s += float64(a[n]) / float64(n) * g
    }
    return 2 * s
}
```

The algorithm cannot prove that the lower derivatives vanish. By @eq:bsdm-parity the order of vanishing $r$ satisfies $(-1)^r = w$. For 389a, with $w = 1$, $L(E, 1) = 0$ follows from an exact computation with modular symbols [@cremona1997, Chapter 2], and then $L'(E, 1) = 0$ by parity. For 5077a, with $w = -1$, parity gives $L(E, 1) = 0$. That $L'(E, 1) = 0$ was proved by Buhler, Gross and Zagier with the theorem of Section 12.6, and then $L''(E, 1) = 0$ by parity, while numerically we see only a value below $10^{-15}$.

## The check on the curve of conductor 37

::: proposition prop:bsdm-37-check (The strong form for 37a, numerically)
Let $E$ be $y^2 + y = x^3 - x$ and $P = (0, 0)$. Then $L(E, 1) = 0$, and to ten decimal places
$$ L'(E, 1) = 0.3059997738 = \Omega_E \cdot \hat{h}(P) , $$
with $\Omega_E = 5.9869172925$ and $\hat{h}(P) = 0.0511114082$. If $E(\mathbb{Q})$ is generated by $P$, the strong form holds for $E$ with $m = 1$, to this accuracy.
:::

::: proof
The root number is $w = -1$, so $L(E, 1) = 0$ by @eq:bsdm-parity. Apply @eq:bsdm-l-prime with $N = 37$ and the 44 terms of step 1. The divisors of $n$ pair up as $d$ and $n/d$, so $d(n) \le 2\sqrt{n}$ and $|a_n| \le d(n)\sqrt{n} \le 2n$. Each omitted term is then at most $4E_1(x) \le 4e^{-x}/x$, with $x = 2\pi n/\sqrt{37} > 45$. The omitted terms form a geometric tail of size below $10^{-20}$. The program gives $L'(E, 1) = 0.3059997738$, with rounding errors far below the tenth place.

The real period is the value of Chapter 8. Chapter 4 found $\hat{h}(P) = 0.0511114082$, and for $r = 1$ the regulator is the $1 \times 1$ determinant $\tfrac12\langle P, P \rangle = \hat{h}(P)$. The product is $5.9869172925 \times 0.0511114082 = 0.3059997738$. The torsion of $E(\mathbb{Q})$ is trivial and $c_{37} = 1$ [@cremona1997]. So @eq:bsdm-strong holds with $m = 1$.
:::

The proposition is a computation, not a proof. The theorems of Section 12.6 prove that 37a has rank 1 and finite Ш$(E)$, but not its order.

## Four curves

The program gives the following numbers, with $r$ the rank of Section 12.1, $L^* = L^{(r)}(E, 1)/r!$ and $T = \#E(\mathbb{Q})_{\mathrm{tors}}$.

| Curve | $r$ | $w$ | $L^*$ | $\Omega_E$ | $R_E$ | $T$ | $\Omega_E R_E/T^2$ |
|-----|---|---|----------|----------|----------|---|----------|
| 11a3 | 0 | $+1$ | 0.2538418609 | 6.3460465214 | 1 | 5 | 0.2538418609 |
| 37a | 1 | $-1$ | 0.3059997738 | 5.9869172925 | 0.0511114082 | 1 | 0.3059997738 |
| 389a | 2 | $+1$ | 0.7593165003 | 4.9804251217 | 0.1524601779 | 1 | 0.7593165003 |
| 5077a | 3 | $-1$ | 1.7318499001 | 4.1516879831 | 0.4171435588 | 1 | 1.7318499001 |

The regulators come from the generators of Section 12.1, with $\langle P, Q \rangle = \hat{h}(P + Q) - \hat{h}(P) - \hat{h}(Q)$. They are not 0. In every row the column $L^*$ and the last column agree to ten digits, so @eq:bsdm-strong predicts $m = 1$.

@fig:bsdm-l-graph plots $L(E, s)$ near $s = 1$ with the function `Value`, which evaluates @eq:bsdm-lambda-integral.

::: figure fig:bsdm-l-graph {fig=t4-bsdm-l-graph width=0.85}
The values $L(E, s)$ for real $s$ from $0.7$ to $1.5$, for the curves 11a3, 37a, 389a and 5077a of ranks 0, 1, 2 and 3. Each graph has a zero of order equal to the rank at $s = 1$. It crosses the axis for ranks 1 and 3, touches it for rank 2, and stays above it for rank 0.
:::

::: check chk:bsdm-conjecture
1. A curve has $w(E) = 1$ and $L(E, 1) \ne 0$. What does the weak form predict for its rank?
2. For 11a3, compute $\Omega_E/25$ and compare it with $L(E, 1)$.
3. Why does the term $n = 1$ dominate @eq:bsdm-l-one when $N$ is small?
:::
