---
title: The exact law of the final size
---

@cor:epst-final-index gives the final size as the first crossing of two random staircases. What is the law $P_k = P(T = k)$, $k = 0, \dots, n$, in terms of $n$, $m$, $\lambda$ and the law $L$?

The answer uses the Laplace transform $\varphi(\theta) = E e^{-\theta I}$ at $n + 1$ points. Since $I < \infty$ with probability 1, the variable $e^{-\theta I}$ is positive, so $\varphi(\theta) > 0$ for every $\theta \ge 0$.

## A martingale in the infectious times

The first tool is an identity of Wald's type. It holds for thresholds of any law, as long as they are independent of the infectious times.

::: lemma lem:epst-wald (A Wald identity for the final size) {lean="none: the optional stopping theorem for discrete martingales is in Mathlib, but the stopping time here is not formalized in this handbook"}
Let $\ell \ge 0$ and $m \ge 1$ be integers and let $c > 0$. Let $0 \le Q_{(1)} \le \dots \le Q_{(\ell)}$ be random, let $Q_{(\ell+1)} = \infty$, and let $I_1, I_2, \dots$ be independent of the $Q_{(j)}$, independent and with the law $L$. Let $W_k = I_1 + \dots + I_k$ and
$$ T' = \min \{ k \ge 0 : Q_{(k+1)} > c \, W_{k+m} \} . $$
Then for every $\theta \ge 0$
$$ E\big[ e^{-\theta W_{T'+m}} \varphi(\theta)^{-(T'+m)} \big] = 1 . $$
:::

::: proof
Let $\mathcal G_k$ be the $\sigma$-algebra of $Q_{(1)}, \dots, Q_{(\ell)}$ and $I_1, \dots, I_k$. Let $M_k = e^{-\theta W_k} \varphi(\theta)^{-k}$, with $M_0 = 1$. As $I_{k+1}$ is independent of $\mathcal G_k$,
$$ E[M_{k+1} \mid \mathcal G_k] = M_k \, \frac{E e^{-\theta I_{k+1}}}{\varphi(\theta)} = M_k , $$
so $(M_k)$ is a martingale for $(\mathcal G_k)$. Let $\tau = T' + m$. For $k \ge m$,
$$ \{ \tau \le k \} = \bigcup_{j=0}^{k-m} \{ Q_{(j+1)} > c W_{j+m} \} \in \mathcal G_k , $$
since each $W_{j+m}$ with $j + m \le k$ is a function of $I_1, \dots, I_k$. For $k < m$ the event is empty. So $\tau$ is a stopping time. As $Q_{(\ell+1)} = \infty$, we have $T' \le \ell$ and $\tau \le \ell + m$. The optional stopping theorem for bounded stopping times, part 1 of @thm:mart-optional-stopping, gives $E M_\tau = E M_0 = 1$.
:::

## The system of equations

::: theorem thm:epst-final-law (Exact law of the final size) {lean="none: the proof uses the Sellke construction, whose law rests on a theorem in continuous time with no Lean form in this handbook"}
Let $P_k = P(T = k)$ for the final size $T$ of the standard epidemic with $n$, $m$, $\lambda$ and $L$. For $\ell = 0, 1, \dots, n$ let $\theta_\ell = \lambda (n - \ell)/n$. Then
$$ \sum_{k=0}^{\ell} \binom{n-k}{\ell-k} \frac{P_k}{\varphi(\theta_\ell)^{k+m}} = \binom{n}{\ell} , \qquad \ell = 0, 1, \dots, n . $$ {#eq:epst-final-law}
The system is triangular with nonzero numbers on the diagonal, so it determines $P_0, \dots, P_n$.
:::

The proof looks at a set $\mathcal S$ of $\ell$ susceptible persons and asks for the probability that all infected persons lie in $\mathcal S$. On this event the epidemic behaves as if only the persons of $\mathcal S$ were there, while the others have thresholds above the final pressure. The lemma, applied to the epidemic in $\mathcal S$, turns this into one equation for each $\ell$. A sum over all sets $\mathcal S$ of size $\ell$ gives the system.

::: proof
By @thm:epst-sellke and @cor:epst-final-index we may work with the Sellke construction, with labelled thresholds $Q_1, \dots, Q_n$. Let $\mathcal I$ be the set of infected persons, which has $T$ elements, those with the $T$ smallest thresholds.

1\. The epidemic in a set. Fix a set $\mathcal S \subset \{1, \dots, n\}$ with $\ell$ elements. Let $Q^{\mathcal S}_{(1)} < \dots < Q^{\mathcal S}_{(\ell)}$ be the ordered thresholds of the persons of $\mathcal S$, with $Q^{\mathcal S}_{(\ell+1)} = \infty$. Let
$$ T_{\mathcal S} = \min \Big\{ k \ge 0 : Q^{\mathcal S}_{(k+1)} > \frac{\lambda}{n} W_{k+m} \Big\} , \qquad A_{\mathcal S} = \frac{\lambda}{n} W_{T_{\mathcal S} + m} . $$
These are functions of the thresholds in $\mathcal S$ and of the $I_j$. Note that the rate stays $\lambda/n$, with the full $n$.

2\. We show that $\{ \mathcal I \subset \mathcal S \} = \{ \min_{i \notin \mathcal S} Q_i > A_{\mathcal S} \}$, and that $T = T_{\mathcal S}$ on this event. For $\mathcal S$ of all $n$ persons, both sides are the whole space, with the minimum over the empty set equal to $\infty$. So let $\ell < n$.

First let $\min_{i \notin \mathcal S} Q_i > A_{\mathcal S}$. For $k < T_{\mathcal S}$ we have $Q^{\mathcal S}_{(k+1)} \le (\lambda/n) W_{k+m} \le A_{\mathcal S}$. So the $T_{\mathcal S}$ smallest thresholds of $\mathcal S$ lie below all thresholds outside $\mathcal S$, and $Q_{(j)} = Q^{\mathcal S}_{(j)}$ for $j \le T_{\mathcal S}$. Also $Q_{(T_{\mathcal S}+1)} = \min(Q^{\mathcal S}_{(T_{\mathcal S}+1)}, \min_{i \notin \mathcal S} Q_i) > A_{\mathcal S} = (\lambda/n) W_{T_{\mathcal S}+m}$. So the rule of @cor:epst-final-index holds for $k < T_{\mathcal S}$ and fails at $k = T_{\mathcal S}$. Hence $T = T_{\mathcal S}$, and $\mathcal I \subset \mathcal S$.

Next let $\mathcal I \subset \mathcal S$. The $T$ smallest thresholds belong to persons of $\mathcal S$, so $Q_{(j)} = Q^{\mathcal S}_{(j)}$ for $j \le T$. The number $Q^{\mathcal S}_{(T+1)}$ is a threshold outside the $T$ smallest, or $\infty$, so $Q^{\mathcal S}_{(T+1)} \ge Q_{(T+1)} > (\lambda/n) W_{T+m}$. Hence $T_{\mathcal S} = T$ and $A_{\mathcal S} = (\lambda/n) W_{T+m} < Q_{(T+1)}$. Every $i \notin \mathcal S$ is not infected, so $Q_i \ge Q_{(T+1)} > A_{\mathcal S}$.

3\. One equation. The thresholds outside $\mathcal S$ are independent of $(T_{\mathcal S}, A_{\mathcal S})$, and their minimum is the minimum of $n - \ell$ independent exponential variables of rate 1, with the tail $e^{-(n - \ell) a}$. By part 2, for each $k$,
$$ P(T = k, \ \mathcal I \subset \mathcal S) = E\big[ 1\{T_{\mathcal S} = k\} \, e^{-(n - \ell) A_{\mathcal S}} \big] = E\big[ 1\{T_{\mathcal S} = k\} \, e^{-\theta_\ell W_{k+m}} \big] . $$
Apply @lem:epst-wald to the $\ell$ thresholds of $\mathcal S$, with $c = \lambda/n$ and $\theta = \theta_\ell$. Its stopping time is $T_{\mathcal S}$, and $T_{\mathcal S} \le \ell$. So
$$ 1 = \sum_{k=0}^{\ell} \varphi(\theta_\ell)^{-(k+m)} E\big[ 1\{T_{\mathcal S} = k\} e^{-\theta_\ell W_{k+m}} \big] = \sum_{k=0}^{\ell} \varphi(\theta_\ell)^{-(k+m)} P(T = k, \ \mathcal I \subset \mathcal S) . $$

4\. The sum over the sets. Add the equations of part 3 over the $\binom{n}{\ell}$ sets $\mathcal S$ with $\ell$ elements. If $T = k$, the number of these sets that contain $\mathcal I$ is $\binom{n-k}{\ell-k}$, the number of ways to add $\ell - k$ persons to $\mathcal I$. So $\sum_{\mathcal S} P(T = k, \mathcal I \subset \mathcal S) = \binom{n-k}{\ell-k} P_k$, which gives @eq:epst-final-law.

5\. The row $\ell$ contains $P_0, \dots, P_\ell$, and the number in front of $P_\ell$ is $\varphi(\theta_\ell)^{-(\ell+m)} > 0$. So the rows for $\ell = 0, 1, \dots$ give $P_0, P_1, \dots$ in turn.
:::

The row $\ell = n$ has $\theta_n = 0$ and $\varphi(0) = 1$, and it says $P_0 + \dots + P_n = 1$. The row $\ell = 0$ says $P_0 = \varphi(\lambda)^m$. So the probability that nobody is infected is the probability that each of the $m$ first persons escapes its contacts with all $n$ persons. Each makes contacts at the total rate $\lambda$, and this is $E e^{-\lambda I} = \varphi(\lambda)$ for one person. For $m = 1$ the system is the recursion of Britton and Pardoux [@brittonpardoux2018, Theorem 3.1.2, page 47], in another arrangement.

## A household by hand

::: example ex:epst-household (A household of three)
Let $n = 2$ and $m = 1$: one infected person comes into a household with two susceptible persons. The rows $\ell = 0, 1, 2$ of @eq:epst-final-law have $\theta_0 = \lambda$, $\theta_1 = \lambda/2$ and $\theta_2 = 0$:
$$ \frac{P_0}{\varphi(\lambda)} = 1 , \qquad \frac{2 P_0}{\varphi(\lambda/2)} + \frac{P_1}{\varphi(\lambda/2)^2} = 2 , \qquad P_0 + P_1 + P_2 = 1 . $$
So $P_0 = \varphi(\lambda)$ and
$$ P_1 = 2 \varphi(\lambda/2) \big( \varphi(\lambda/2) - \varphi(\lambda) \big) . $$
For the exponential law of mean 1 and $\lambda = 2$, so $R_0 = 2$, we have $\varphi(\theta) = 1/(1 + \theta)$, and
$$ P_0 = \frac13 , \qquad P_1 = 2 \cdot \frac12 \Big( \frac12 - \frac13 \Big) = \frac16 , \qquad P_2 = \frac12 . $$
For the constant time $I = 1$ and $\lambda = 2$ we have $\varphi(\theta) = e^{-\theta}$, and
$$ P_0 = e^{-2} = 0.1353 , \qquad P_1 = 2(e^{-2} - e^{-3}) = 0.1711 , \qquad P_2 = 0.6936 . $$
The two laws have the same $R_0$. The constant law makes a full outbreak more likely, since the first person is then never infectious for a short time only.
:::

@exr:epst-household-list finds the same numbers by a list of all cases, without the theorem.

## Rational numbers and a long triangle

The system is easy to solve, but it is dangerous in floating point numbers. Row $\ell$ gives $P_\ell$ as a difference of terms of the size $\binom{n}{\ell}$, multiplied by $\varphi(\theta_\ell)^{\ell+m}$, which is small. The numbers cancel, and each row multiplies the rounding errors of the rows before it. Britton and Pardoux [@brittonpardoux2018, page 47] warn that the recursion can be numerically unstable when $n$ is large. For an exponential law with a rational mean and a rational $\lambda$, the numbers $1/\varphi(\theta_\ell) = 1 + \theta_\ell E I$ are rational, and the program below solves the system with exact fractions.

```go file=examples/C23/stochastic/stochastic.go region=exactlaw
// ExactLaw solves the triangular system of the exact law in rational arithmetic and returns
// P_0, ..., P_n. The function w must give w(l) = 1/phi(lambda (n-l)/n) as a rational number.
func ExactLaw(n, m int, w func(l int) *big.Rat) []*big.Rat {
    p := make([]*big.Rat, n+1)
    for l := 0; l <= n; l++ {
        wl := w(l)
        pw := new(big.Rat).SetInt64(1) // wl^(k+m), from k = 0
        for i := 0; i < m; i++ {
            pw.Mul(pw, wl)
        }
        s := new(big.Rat).SetInt(binom(n, l))
        for k := 0; k < l; k++ {
            t := new(big.Rat).SetInt(binom(n-k, l-k))
            s.Sub(s, t.Mul(t.Mul(t, p[k]), pw))
            pw.Mul(pw, wl)
        }
        p[l] = s.Quo(s, pw) // now pw = wl^(l+m)
    }
    return p
}
```

For $n = 60$, $m = 1$ and the exponential law of mean 1, the program gives the following numbers for three values of $\lambda = R_0$. In each case the fractions add up to exactly 1, and none is negative.

| $R_0$ | $P_0$ | $P(T \le 5)$ | $E T$ | $P_{60}$ |
| --- | --- | --- | --- | --- |
| 0.8 | 0.5556 | 0.8629 | 2.422 | $3.33 \cdot 10^{-13}$ |
| 1.5 | 0.4 | 0.6135 | 12.525 | $3.94 \cdot 10^{-6}$ |
| 3 | 0.25 | 0.3345 | 37.045 | 0.047 |

@fig:epst-triangle shows the whole laws on a logarithmic scale. For $R_0 = 3$ the law has two humps already for $n = 60$: small outbreaks near $k = 0$ and large ones near $k = 55$. @sec:epst-threshold shows that this shape sharpens as $n$ grows.

::: figure fig:epst-triangle {fig=c23-epst-triangle width=0.8}
The exact law $P(T = k)$ for $n = 60$, $m = 1$ and exponential infectious times, on a logarithmic scale, for $R_0 = 0.8$, $1.5$ and $3$, computed with exact fractions from @eq:epst-final-law.
:::

In floating point numbers of double precision the same system fails. Take $R_0 = 2$, $m = 1$ and the exponential law, and test that the numbers add up to 1 within $10^{-6}$ and that none is below $-10^{-9}$. The numbers pass these tests for $n = 40$. For $n = 100$ the numbers reach $\pm 2.2 \cdot 10^{9}$, and for $n = 200$ they reach $\pm 5.4 \cdot 10^{66}$. @exr:epst-float asks you to find where it fails.

::: pitfall pit:epst-float (A formula that is exact and useless)
An exact formula does not give exact numbers. A system in which each row subtracts large terms can lose all digits. Before you trust such numbers, test that they add up to 1 and that none is negative, or use exact fractions, as the tests of the package do.
:::

::: check chk:epst-exact-law
1. For $n = m = 1$, what do the rows of @eq:epst-final-law say? Explain the value of $P_0$ without the theorem.
2. Why is the stopping time $T'$ of @lem:epst-wald at most $\ell$, and why does the proof need this bound?
3. In part 3 of the proof of @thm:epst-final-law, why are the thresholds outside $\mathcal S$ independent of $T_{\mathcal S}$ and $A_{\mathcal S}$?
:::
