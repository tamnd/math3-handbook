---
title: Every equation with constant coefficients
---

## Moving off the zeros

The zeros of the symbol lie at real points $\xi$. Multiplication by an exponential moves the operator away from them. For $\lambda \in \mathbb{R}$, $\eta \in \mathbb{R}^n$ and a distribution $T$, the product rule gives $\partial_l (e^{\lambda\eta \cdot x} T) = e^{\lambda\eta \cdot x} (\partial_l + \lambda\eta_l) T$. We repeat this and get
$$ P(\partial) \big( e^{\lambda\eta \cdot x} T \big) = e^{\lambda\eta \cdot x} \, P(\partial + \lambda\eta) T . $$ {#eq:pfs-shift}
The symbol of $P(\partial + \lambda\eta)$ is $P(2\pi i\xi + \lambda\eta)$. If it had no zero at all, we could divide. In general it has zeros for each $\lambda$, but they form a set of measure $0$. Wagner found a way to live with them [@wagner2009]. He does not take the reciprocal. He takes the quotient $\overline{P}/P$ of modulus $1$, which leaves an error, and combines several values of $\lambda$ so that the errors cancel.

::: lemma lem:pfs-weights (The weights)
Let $\lambda_0, \dots, \lambda_m$ be different real numbers and $a_j = \prod_{l \ne j} \frac{1}{\lambda_j - \lambda_l}$, with $0 \le l \le m$. Then $\sum_{j=0}^m a_j \lambda_j^q = 0$ for $q = 0, \dots, m - 1$, and $\sum_{j=0}^m a_j \lambda_j^m = 1$.
:::

::: proof
Let $Q$ be a polynomial of degree at most $m$. Then $Q(\lambda) = \sum_j Q(\lambda_j) \prod_{l \ne j} \frac{\lambda - \lambda_l}{\lambda_j - \lambda_l}$, because both sides have degree at most $m$ and agree at $m + 1$ points. The coefficient of $\lambda^m$ on the right is $\sum_j a_j Q(\lambda_j)$. Take $Q(\lambda) = \lambda^q$.
:::

For $m = 1$ the weights are $\frac{1}{\lambda_0 - \lambda_1}$ and its negative, so $\sum_j a_j Q(\lambda_j)$ is a difference quotient. In general the sum is a divided difference, a discrete derivative of order $m$. It removes all lower powers.

## The theorem

::: theorem thm:pfs-malgrange (Malgrange-Ehrenpreis theorem)
Let $P$ be a polynomial in $n$ variables with complex coefficients, not the zero polynomial. Then $P(\partial)$ has a fundamental solution $E \in \mathcal{D}'(\mathbb{R}^n)$.

Let $m$ be the degree of $P$ and $P_m = \sum_{|\alpha| = m} a_\alpha z^\alpha$. Choose $\eta \in \mathbb{R}^n$ with $P_m(\eta) \ne 0$, different real numbers $\lambda_0, \dots, \lambda_m$, and the weights $a_j$ of @lem:pfs-weights. Then
$$ E = \frac{1}{\overline{P_m(2\eta)}} \sum_{j=0}^m a_j \, e^{\lambda_j \eta \cdot x} \, T_j , \qquad \hat T_j(\xi) = \frac{\overline{P(2\pi i\xi + \lambda_j\eta)}}{P(2\pi i\xi + \lambda_j\eta)} , $$ {#eq:pfs-wagner}
is a fundamental solution.
:::

The first statement is the **Malgrange-Ehrenpreis theorem**. For the zero polynomial it fails, since $0 \ne \delta$.

::: proof
The plan: we check that the formula has a meaning, compute $P(\partial)$ of each term, and see a polynomial in $\lambda_j$ whose lower powers the weights remove.

*Step 1: $\eta$ exists.* A nonzero polynomial in $n$ real variables has a point where it is not $0$. This holds for $n = 1$, where it has finitely many zeros. For $n > 1$ order it by the powers of $\xi_n$. Some coefficient is a nonzero polynomial in the other variables. Fix these at a point where it is not $0$, and use the case $n = 1$ in $\xi_n$.

*Step 2: the zeros have measure $0$.* Fix $\lambda \in \mathbb{R}$. The function $p(\xi) = P(2\pi i\xi + \lambda\eta)$ is a polynomial in $\xi$. Its part of degree $m$ is $(2\pi i)^m P_m(\xi)$, so $p$ is not the zero polynomial. The zeros in $\mathbb{R}^n$ of a nonzero polynomial have measure $0$. For $n = 1$ they are finitely many. For $n > 1$, by induction, the coefficient of Step 1 is $0$ only for $(\xi_1, \dots, \xi_{n-1})$ in a null set. For all other $(\xi_1, \dots, \xi_{n-1})$ there are finitely many zeros $\xi_n$, and Fubini's theorem gives the measure $0$.

*Step 3: the formula has a meaning.* By Step 2 the quotient $\bar p/p$ is defined almost everywhere. It is measurable and has the modulus $1$. So it is a tempered distribution (@prop:tdis-examples), and it is the transform of exactly one $T_j \in \mathcal{S}'(\mathbb{R}^n)$ by @thm:tdis-isomorphism. The function $e^{\lambda_j\eta \cdot x}$ is smooth, so $e^{\lambda_j\eta \cdot x} T_j$ is a distribution. In general it is not tempered.

*Step 4: one term.* Fix $j$ and write $\lambda = \lambda_j$ and $T = T_j$. By @eq:pfs-symbol the transform of $P(\partial + \lambda\eta)T$ is $p \cdot \frac{\bar p}{p} = \bar p$ almost everywhere. Let $\overline P$ be the polynomial whose coefficients are the conjugates of those of $P$. Since $\xi$, $\lambda$ and $\eta$ are real, $\bar p(\xi) = \overline P(-2\pi i\xi + \lambda\eta)$. This is the symbol of $\overline P(-\partial + \lambda\eta)$, and $\hat\delta = 1$. So $P(\partial + \lambda\eta)T = \overline P(\lambda\eta - \partial)\delta$.

By @eq:pfs-shift, $P(\partial)(e^{\lambda\eta \cdot x}T) = e^{\lambda\eta \cdot x} \, \overline P(\lambda\eta - \partial)\delta$. We move the exponential to the right. By the product rule $e^{\lambda\eta \cdot x} (\lambda\eta_l - \partial_l) S = (2\lambda\eta_l - \partial_l)(e^{\lambda\eta \cdot x} S)$ for each distribution $S$. Also $e^{\lambda\eta \cdot x} \delta = \delta$. Hence
$$ P(\partial) \big( e^{\lambda\eta \cdot x} T \big) = \overline P(2\lambda\eta - \partial) \delta . $$ {#eq:pfs-one-term}

*Step 5: the sum.* The right side is a polynomial in $\lambda$ of degree at most $m$, whose coefficients are distributions. The power $\lambda^m$ comes only from the terms $\overline{a_\alpha} (2\lambda\eta)^\alpha$ with $|\alpha| = m$. So its coefficient is $\overline{P_m(2\eta)} \, \delta$, with $P_m(2\eta) = 2^m P_m(\eta) \ne 0$. We multiply by $a_j$ and add over $j$. By @lem:pfs-weights only the coefficient of $\lambda^m$ remains. So $P(\partial)E = \delta$.
:::

::: figure fig:pfs-shift {fig=n9-pfs-shift width=0.75}
The operator $\frac{d^2}{dx^2} + 1$ with $\eta = 1$. As $\xi$ runs through $\mathbb{R}$, the point $s = 2\pi i\xi + \lambda$ runs through the vertical line $\operatorname{Re} s = \lambda$. The line $\lambda = 0$ contains the two zeros $\pm i$ of $s^2 + 1$. The three lines $\lambda = 1, 2, 3$ avoid them, and their weights are $\frac12$, $-1$ and $\frac12$.
:::

::: example ex:pfs-wagner (Wagner's formula for two operators on the line)
Let $\eta = 1$, and let all $\lambda_j$ be positive. For $\lambda > 0$ and $s = 2\pi i\xi + \lambda$ the function $\frac1s$ is the transform of $H(x)e^{-\lambda x}$.

Take $P(\partial) = \frac{d}{dx}$, with $m = 1$ and $\overline{P_1(2)} = 2$. Then $\bar s = 2\lambda - s$, and $\bar s/s = -1 + \frac{2\lambda}{s}$. So $e^{\lambda x} T = -\delta + 2\lambda H(x)$. The weights remove $-\delta$, and @eq:pfs-wagner gives $E = \frac12 \cdot 2H = H$.

Take $P(\partial) = \frac{d^2}{dx^2} + 1$, with $m = 2$ and $\overline{P_2(2)} = 4$ (@fig:pfs-shift). The conjugate of $s^2 + 1$ is $(2\lambda - s)^2 + 1$, so the quotient is
$$ \frac{(2\lambda - s)^2 + 1}{s^2 + 1} = 1 + \frac{4\lambda^2}{s^2 + 1} - \frac{4\lambda s}{s^2 + 1} . $$
The functions $\frac{1}{s^2 + 1}$ and $\frac{s}{s^2 + 1}$ are the transforms of $e^{-\lambda x} H(x) \sin x$ and $e^{-\lambda x} H(x) \cos x$. So $e^{\lambda x} T = \delta + 4\lambda^2 H(x) \sin x - 4\lambda H(x) \cos x$. Only $\lambda^2$ survives, and $E = H(x) \sin x$. This is the solution of @ex:pfs-oscillator.

If all $\lambda_j$ are negative, we get $-H(-x) \sin x$. The choice of the numbers $\lambda_j$ decides which fundamental solution appears.
:::

By @prop:lcvx-solve every equation $P(\partial)u = f$ with $P \ne 0$ and $f \in C_c^\infty(\mathbb{R}^n)$ has a smooth solution on $\mathbb{R}^n$. The solution need not be tempered. It is known that a tempered fundamental solution always exists. This is a harder theorem of Hörmander and of Łojasiewicz, and we do not use it. Constant coefficients matter: Lewy found an operator of order $1$ with polynomial coefficients in $\mathbb{R}^3$ for which $Lu = f$ has no solution near any point, for some smooth $f$ (@exr:pfs-lewy1957).

::: algorithm alg:pfs-wagner (The weights in Wagner's formula)
Input: different real numbers $\lambda_0, \dots, \lambda_m$. Output: the weights $a_0, \dots, a_m$.

1. For each $j$ start with $a_j = 1$, and divide by $\lambda_j - \lambda_l$ for each $l \ne j$.
2. Check that $\sum_j a_j\lambda_j^q$ is $0$ for $q < m$ and $1$ for $q = m$, up to rounding.
:::

```go file=examples/N9/fourier/fourier.go region=wagner
// Weights returns the numbers a_j, the product of 1/(x_j - x_l) over l != j.
func Weights(x []float64) []float64 {
    a := make([]float64, len(x))
    for j := range x {
        a[j] = 1
        for l := range x {
            if l != j {
                a[j] /= x[j] - x[l]
            }
        }
    }
    return a
}
```

The weights have different signs and can be large, so the numbers $\lambda_j$ should not be close together.

::: check chk:pfs-malgrange
1. What does @eq:pfs-wagner give for $m = 0$, that is $P = c \ne 0$?
2. For $P(\partial) = \partial_t^2 - \Delta$ on $\mathbb{R}^n \times \mathbb{R}$, may we take $\eta = (e_1, 1)$? Give an $\eta$ that is allowed.
3. Where does the proof use that the coefficients are constant?
:::
