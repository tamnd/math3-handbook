---
title: Computing
---

N4 computes $J_n(x)$ by the series for small $x$ and by the recurrence downward for all other $x$, and warns against the recurrence upward (@alg:frob-bessel, @pit:frob-forward-recurrence). With Hankel's expansion we have a third method. This section gives a rule that chooses between the methods before the computation starts, a proof that the way downward works, and the zeros to full precision. The numbers come from the Go package `examples/N23/bessel`.

## Three methods for one function

Let the target be an absolute error of about $10^{-14}$, in arithmetic with 53 binary digits, where one operation has the relative error $2^{-53} \approx 1.1 \cdot 10^{-16}$. For the series and for Hankel's expansion we know the terms, so we can say in advance what happens:

1. *Series.* It is good if $2^{-53}$ times its largest term is at most $10^{-14}$. This is the rounding error of that term. The part that we leave out is no problem, because the series converges.
2. *Hankel's expansion.* By @prop:bsfn-hankel-bound the error after $\ell$ terms is at most $\sqrt{2/(\pi x)} \, |a_\ell(n)| \, x^{-\ell}$ if $\ell \ge n - \frac12$ and $\ell \ge 1$. The expansion is good if this is at most $10^{-14}$ for some $\ell$, and if $2^{-53}$ times each term before it is at most $10^{-14}$ too.
3. *Recurrence downward.* We use it if neither of the two is good.

The choice of the rule is in @fig:bsfn-regions.

::: figure fig:bsfn-regions {fig=n23-bsfn-regions width=0.85}
The three methods for $J_n(x)$ with the target $10^{-14}$, computed by the rule of the text for $0 \le n \le 40$ and $0 < x \le 60$. Below the dashed line $n = x$ the recurrence upward would also do, if $J_0(x)$ and $J_1(x)$ are known.
:::

For $n = 0$ the series is good up to $x = 7.69$, and Hankel's expansion from $x = 14.39$ on. The second number grows about like $n^2$ for large $n$, because the terms with $k < n$ first become large and then cancel. In the program the test for Hankel's expansion runs together with the sum. Here `a` is $a_k(\nu) x^{-k}$, `c` is $\sqrt{2/(\pi x)}$, and `h` is the sum for $H_\nu^{(1)}$.

```go file=examples/N23/bessel/bessel.go region=hankel
a, h, big := 1.0, complex(1, 0), 1.0
ik := complex(0, 1)
for k := 1.0; ; k++ {
    a *= (4*nu*nu - (2*k-1)*(2*k-1)) / (8 * k * x) // a_k(nu) / x^k
    if k >= math.Abs(nu)-0.5 && c*math.Abs(a) <= Tol {
        break // the bound holds and is small enough
    }
    if c*big*unit > Tol || k > 2*x+math.Abs(nu) {
        return 0, 0, false
    }
    h += ik * complex(a, 0)
    ik *= complex(0, 1)
    big = math.Max(big, math.Abs(a))
}
```

The rule counts one rounding, and a sum has many. So we compared the program with the Bessel functions of the standard library of Go, at $6642$ points with $0 \le n \le 40$ and $0 < x < 60$. The largest difference was $3.6 \cdot 10^{-14}$. If $n$ and $x$ are both large, no method of the three is fast. There one uses expansions that hold uniformly for large $n$, and @sec:sdpt-examples shows their simplest case. The general form is in [@olver2026, Section 10.20].

## Why the way downward works

Fix $x > 0$. The method starts at an order $N$ with $f_{N+1} = 0$ and $f_N = 1$, uses $f_{k-1} = \frac{2k}{x} f_k - f_{k+1}$ down to $f_0$, and returns
$$ \frac{f_n}{S_N} , \qquad S_N = f_0 + 2 f_2 + 2 f_4 + \cdots \quad (\text{all orders up to } N) . $$
Its name is *Miller's algorithm* [@olver2026, Section 3.6]. The start is wrong, since $J_{N+1}(x)$ is not 0. We prove that in exact arithmetic $f_n/S_N \to J_n(x)$ as $N \to \infty$.

The sequences $J_k = J_k(x)$ and $Y_k = Y_k(x)$ both satisfy the recurrence (@eq:bsfn-three-term, @rem:bsfn-second). By @eq:bsfn-second-wronskian and @eq:bsfn-derivative
$$ J_{k+1} Y_k - J_k Y_{k+1} = \frac{2}{\pi x} . $$ {#eq:bsfn-step-wronskian}
For large $k$ the first term of the series dominates, so $J_k > 0$ and $J_k \to 0$. We divide by $J_k J_{k+1}$. The quotients $r_k = Y_k/J_k$ satisfy $r_{k+1} = r_k - \frac{2}{\pi x J_k J_{k+1}}$, so they decrease to $-\infty$, from some order on. The solution with $f_{N+1} = 0$ is therefore
$$ f_k = c_N \Big( J_k - \frac{Y_k}{r_{N+1}} \Big) , \qquad c_N \ne 0 . $$ {#eq:bsfn-miller}
For fixed $k$ the second term tends to 0. Take $K$ with $r_K < 0$ and $J_k > 0$ for $k \ge K$, such that $r_k$ decreases from $K$ on. For $K \le k \le N$ we have $|r_k| \le |r_{N+1}|$, so the second term is at most $J_k$ in modulus. The sum $\sum_k |J_k|$ is finite. Hence we may take the limit in the sum $S_N/c_N$ term by term, and
$$ \frac{S_N}{c_N} \to J_0 + 2 J_2 + 2 J_4 + \cdots = 1 . $$
The last equation is @eq:bsfn-generating with $t = 1$. This proves the claim. The error from the wrong start is, apart from the factor $S_N/c_N$, the relative error $r_n/r_{N+1}$, and it decreases extremely fast with $N$.

This is what we proved. About the rounding errors on the way we only report what we saw. The reason for the good results is the same: an error at the order $k$ starts a new mixture of the two solutions, and its part along $Y_k$ dies out on the way down.

::: example ex:bsfn-ten (Ten steps in both directions)
The exact value is $J_{10}(1) = 2.6306151236875 \cdot 10^{-10}$. Downward from the order $N$ the program gives, in arithmetic with 53 binary digits:

| $N$ | $f_{10}/S_N$ | relative error | $r_{10}/r_{N+1}$ |
| --- | --- | --- | --- |
| 10 | $2.6246083461 \cdot 10^{-10}$ | $2.3 \cdot 10^{-3}$ | $2.3 \cdot 10^{-3}$ |
| 12 | $2.6306151053 \cdot 10^{-10}$ | $7.0 \cdot 10^{-9}$ | $7.0 \cdot 10^{-9}$ |
| 14 | $2.6306151236874 \cdot 10^{-10}$ | $1.2 \cdot 10^{-14}$ | $1.1 \cdot 10^{-14}$ |
| 16 | $2.6306151236875 \cdot 10^{-10}$ | $9 \cdot 10^{-17}$ | $1.1 \cdot 10^{-20}$ |

Upward from $J_0(1)$ and $J_1(1)$ we got $1.2 \cdot 10^{-9}$. N4 got $-6.9 \cdot 10^{-9}$ in the same arithmetic. The two starts differ only in the last binary digit of $J_1(1)$.
:::

::: pitfall pit:bsfn-upward (The loss upward is known in advance)
The recurrence upward fails even if every step is exact, because of the rounding of the start. Let $J_1(x)$ have the error $\varepsilon$ and let all else be exact. The error $e_n$ satisfies the recurrence with $e_0 = 0$ and $e_1 = \varepsilon$, so by @eq:bsfn-step-wronskian
$$ e_n = - \frac{\pi x}{2} \big( J_0(x) Y_n(x) - Y_0(x) J_n(x) \big) \, \varepsilon . $$
For $x = 1$ the factor is $2$ at $n = 2$, $3090$ at $n = 6$ and $1.46 \cdot 10^8$ at $n = 10$. A rounding error $\varepsilon = 5 \cdot 10^{-17}$ gives $7 \cdot 10^{-9}$, which is 28 times $J_{10}(1)$. More careful steps do not help. For $n \le x$ the factor is harmless: for all integers $0 \le n \le x \le 60$ it is at most $2.2$. So look at $n$ and $x$ before you choose the direction.
:::

For $Y_n$ the way upward is good, because $Y_n$ is the growing solution. The same rule holds for the modified functions: go upward for $K_n$ and downward for $I_n$. For $I_\nu$ with $\nu > -1$ the series is always good, since all its terms are positive. For $K_\nu$ the program uses the trapezoidal rule in @eq:bsfn-macdonald, which is an excellent method here, because the integrand falls like $e^{-x \cosh t}$.

## Zeros

Newton's method (@alg:newton) for a zero of $J_\nu$ needs no new function, because $J_\nu' = \frac\nu x J_\nu - J_{\nu+1}$. At a zero $j$ of $J_\nu$, Bessel's equation gives $J_\nu''(j) = -J_\nu'(j)/j$. So for a start with a small error $e$ the next error is about $-\frac{e^2}{2j}$. The two terms of McMahon's expansion (@thm:bsfn-mcmahon) are a good start:

| zero | start | step 1 | step 2 | step 3 |
| --- | --- | --- | --- | --- |
| $j_{0,1} = 2.4048255576958$ | $4.4 \cdot 10^{-3}$ | $-4.1 \cdot 10^{-6}$ | $-3.5 \cdot 10^{-12}$ | below $10^{-20}$ |
| $j_{2,1} = 5.1356223018407$ | $2.1 \cdot 10^{-2}$ | $-4.6 \cdot 10^{-5}$ | $-2.1 \cdot 10^{-10}$ | below $10^{-20}$ |
| $j_{5,1} = 8.7714838159600$ | $0.23$ | $-5.7 \cdot 10^{-3}$ | $-1.8 \cdot 10^{-6}$ | $-1.8 \cdot 10^{-13}$ |

The columns show the approximation minus the zero. McMahon's theorem is for fixed $\nu$ and $k \to \infty$, so it promises nothing for $k = 1$. We tested the orders $\nu = -0.9, -0.8, \dots, 15$ and $k = 1, \dots, 40$. In all cases the method found the zero with the right number, in at most 6 steps. For $\nu = 20$ and $k = 1$ it does not: it goes to $j_{20,5} = 41.413$ in place of $j_{20,1} = 25.417$. For larger orders the interlacing of @prop:bsfn-interlacing gives a safe way. The interval from $j_{\nu-1,k}$ to $j_{\nu-1,k+1}$ contains one zero of $J_\nu$, and this is $j_{\nu,k}$. So we go up from a small order in steps of 1, and in each interval Newton's method runs with a bisection as a guard.

## The state of the questions on zeros

This is the state on 27 December 2026. A famous question on the zeros is the conjecture of Pólya for the disc. It says that for each $\lambda > 0$ at most $\frac{\lambda^2}{4}$ of the numbers $j_{|n|,k}$ with $n \in \mathbb{Z}$ and $k \ge 1$ are at most $\lambda$. The number $\frac{\lambda^2}{4}$ is the leading term of the count for large $\lambda$. Filonov, Levitin, Polterovich and Sher proved it, for balls in every dimension too [@filonovlevitinpolterovichsher2023]. Two preprints from the last three months, not refereed, concern the zeros. The first is by Árpád Baricz and Dhivya Prabhu K ([arXiv:2610.09779](https://arxiv.org/abs/2610.09779), version of 7 October 2026). They say that for each $t > 0$ the sum $\sum_k j_{\nu,k}^2 e^{-t j_{\nu,k}^2}$ is monotone in $\nu$. From this they get a conjecture of Ismail and Miller from 1982 on quotients of the functions $I_\nu$. The second is by Speciel ([arXiv:2612.31902](https://arxiv.org/abs/2612.31902), version of 16 December 2026). It announces a short proof of Pólya's conjecture for the disc, and a proof of Rayleigh's formula (@cor:bsfn-rayleigh) from the same idea. We did not check these proofs.

::: check chk:bsfn-computing
1. Which method does the rule choose for $J_0(50)$, for $J_{40}(10)$ and for $J_{30}(35)$? Use @fig:bsfn-regions.
2. You need $J_0(30), J_1(30), \dots, J_{20}(30)$. In which direction can you use the recurrence?
3. How many of the numbers $j_{|n|,k}$ with $n \in \mathbb{Z}$ are at most 4, and what does Pólya's bound say?
:::
