---
title: Computing zeta
---

The last section used values of $\zeta$ with proved errors. This section says how to get them with little work, and finds the first ten zeros.

## Choosing N and K

::: algorithm alg:anzf-euler-maclaurin (Zeta with a bound for the error)
**Input:** a complex $s \neq 1$ and integers $N \ge 1$, $K \ge 0$ with $\sigma > -2K - 1$.

1. Add $n^{-s}$ for $n = 1, \dots, N - 1$.
2. Add $\frac{N^{1 - s}}{s - 1}$ and $\frac12 N^{-s}$.
3. Let $c_1 = \frac{s}{2} N^{-s - 1}$. For $k = 1, \dots, K$ add $B_{2k} c_k$, and let $c_{k + 1} = \frac{(s + 2k - 1)(s + 2k)}{(2k + 1)(2k + 2) N^2} \, c_k$.
4. Let $E = \frac{|s + 2K + 1|}{\sigma + 2K + 1} \, |B_{2K + 2} \, c_{K + 1}|$.

**Output:** the sum and the bound $E$ for its error, by @thm:anzf-zeta-em.
:::

In the program, `Power(n, s)` is $n^{-s}$.

```go file=examples/T3/zeta/zeta.go region=em
x := float64(N)
for n := 1; n < N; n++ {
    value += Power(float64(n), s)
}
p := Power(x, s)
value += p*complex(x, 0)/(s-1) + p/2
c := p * s / complex(2*x, 0) // the term of index k without its Bernoulli number, here for k = 1
for k := 1; k <= K; k++ {
    value += complex(Bernoulli(2*k), 0) * c
    a := s + complex(float64(2*k-1), 0)
    c *= a * (a + 1) / complex(x*x*float64((2*k+1)*(2*k+2)), 0)
}
m := float64(2*K + 1)
next := math.Abs(Bernoulli(2*K+2)) * cmplx.Abs(c)
bound = next * cmplx.Abs(s+complex(m, 0)) / (real(s) + m)
return value, bound
```

The cost is about $N + K$ steps. The table shows the least $N$ for which the bound at $\frac12 + 100i$ is at most $10^{-10}$.

| $K$ | $1$ | $2$ | $3$ | $5$ | $10$ | $15$ | $20$ | $30$ |
|---|---|---|---|---|---|---|---|---|
| least $N$ | $14831$ | $1125$ | $347$ | $115$ | $45$ | $33$ | $28$ | $24$ |

The first few terms $T_k$ save almost all the work. After that the gain is small, since $N$ cannot go below about $\frac{|t|}{2\pi} = 16$. A good rule is $K$ between $10$ and $20$ and $N$ a little larger than $\frac{|t|}{2}$. The bound counts only the error of the formula. Each of the $N$ terms has also a rounding error, of about $10^{-16}$ in ordinary arithmetic. For $\sigma < 0$ the terms are large, and @eq:anzf-factor with a value at $1 - s$ is better.

## The first zeros

The function $Z$ is real and continuous, and $|Z(t)| = |\zeta(\frac12 + it)|$. So each change of sign of $Z$ is a zero of $\zeta$ on the critical line (@fig:anzf-hardy-z).

::: figure fig:anzf-hardy-z {fig=t3-anzf-hardy-z width=0.95}
The Hardy function $Z(t)$ for $0 \le t \le 50$, with $Z(0) = \zeta(\frac12) = -1.46$. The ten dots are its zeros, and each of them is a change of sign.
:::

::: algorithm alg:anzf-sign-changes (Zeros on the critical line)
**Input:** numbers $0 \le a < b$ and a step $h > 0$.

1. Compute $Z(t) = e^{i\vartheta(t)} \zeta(\frac12 + it)$ at $a, a + h, a + 2h, \dots, b$. Take $\zeta$ from @alg:anzf-euler-maclaurin and $\vartheta$ from @thm:anzf-stirling.
2. For each step where the sign of $Z$ changes, halve the interval. Keep the half on which the sign changes, until the interval is short enough.

**Output:** one zero in each interval with a change of sign. Two zeros in the same interval are missed.
:::

With $h = 0.05$ on $[0, 50]$ the algorithm finds ten zeros:
$$ \begin{array}{ccccc} 14.134725 & 21.022040 & 25.010858 & 30.424876 & 32.935062 \\ 37.586178 & 40.918719 & 43.327073 & 48.005151 & 49.773832 \end{array} $$
A proof of these digits is short. At the two points $5 \cdot 10^{-7}$ to the left and to the right of each number, the values of $Z$ have opposite signs. With $N = 40$ and $K = 10$ the bounds for the errors are smaller than these values, and the program checks this. So each number is right to six places. It is not a proof that there are no other zeros up to $50$. By @prop:anzf-no-low-zero there is none below $14$. That these ten are all needs a count, which comes in Section 7.2.

## The formula of Riemann and Siegel

The Euler-Maclaurin formula costs about $|t|$ steps for one value. At $t = 10^{12}$ this is too much. There is a formula with about $\sqrt{t}$ steps. Let $t > 0$, $m = \lfloor \sqrt{t/2\pi} \rfloor$ and $p = \sqrt{t/2\pi} - m$. Then
$$ Z(t) = 2 \sum_{n \le m} \frac{\cos(\vartheta(t) - t \log n)}{\sqrt n} + (-1)^{m - 1} \Big( \frac{t}{2\pi} \Big)^{-1/4} \, \frac{\cos\big( 2\pi (p^2 - p - \frac1{16}) \big)}{\cos 2\pi p} + O(t^{-3/4}) . $$ {#eq:anzf-riemann-siegel}
We state it without proof [@titchmarsh1986, Chapter 4], [@edwards1974, Chapter 7]. Siegel found it in Riemann's papers and published it in 1932 [@siegel1932]. The table compares the sum, and the sum with the correction, with the true value.

| $t$ | terms | sum | with correction | $Z(t)$ |
|---|---|---|---|---|
| $100$ | $3$ | $2.23945$ | $2.68941$ | $2.69270$ |
| $500$ | $8$ | $1.72369$ | $1.47260$ | $1.47245$ |
| $3000$ | $21$ | $3.42545$ | $3.55975$ | $3.55969$ |

At $t = 100$ three cosines give $Z$ to within $0.004$, where the first method needs about $20$ terms for the same error. At $t = 10^{12}$ the sum has $398942$ terms. The large computations of zeros use this formula. The error bound in it has no simple constant, so for proved digits at small height the first method is better.

::: check chk:anzf-computing
1. You want $\zeta(\frac12 + 2000i)$ to ten digits. Which $N$ and $K$ do you try first?
2. The program finds no change of sign of $Z$ on an interval. Does this prove that $\zeta$ has no zero there?
3. How many terms has the sum in @eq:anzf-riemann-siegel at $t = 1000$?
:::
