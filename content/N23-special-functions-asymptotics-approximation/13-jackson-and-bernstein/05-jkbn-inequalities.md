---
title: The inequalities of Bernstein and Markov
---

## A formula for the derivative

For inverse theorems we need a bound in the other direction. How large can the derivative of a polynomial be, if the polynomial is at most 1? Marcel Riesz found a formula for $T'$ from which one can read the answer [@rieszm1914].

::: theorem thm:jkbn-riesz (Formula of M. Riesz) {lean="none: Mathlib has no such formula; the proof comes with the Lean file of the volume"}
Let $n \ge 1$, let $T$ be a trigonometric polynomial of degree at most $n$ with real or complex coefficients, and let $t_k = \frac{(2k-1)\pi}{2n}$. Then for all real $t$
$$ T'(t) = \sum_{k=1}^{2n} (-1)^{k+1} w_k \, T(t + t_k) , \qquad w_k = \frac{1}{4n \sin^2 \frac{t_k}{2}} , \qquad \sum_{k=1}^{2n} w_k = n . $$ {#eq:jkbn-riesz}
:::

This is the **interpolation formula of M. Riesz**.

::: proof
The numbers $t_1, \dots, t_{2n}$ are the zeros of $\cos nt$ in $[0, 2\pi)$. Let
$$ \ell_k(t) = \frac{(-1)^k}{2n} \cos nt \, \cot \frac{t - t_k}{2} = \frac{1}{2n} \sin n(t - t_k) \, \cot \frac{t - t_k}{2} . $$
The two forms agree because $n t_k = k\pi - \frac\pi2$. Since $\sin nu \cot \frac u2 = 1 + 2 \sum_{j=1}^{n-1} \cos ju + \cos nu$, the function $\ell_k$ is a trigonometric polynomial of degree $n$. It is 1 at $t_k$ and 0 at the other $t_j$.

So $R = T - \sum_k T(t_k) \, \ell_k$ is 0 at all $t_k$. Then $R(t) - R(0) \cos nt$ has these $2n$ zeros and also the zero $0$. Its degree is at most $n$, so it is 0. The derivative of $\cos nt$ at $0$ is 0. Hence $T'(0) = \sum_k T(t_k) \, \ell_k'(0)$, and the first form of $\ell_k$ gives
$$ \ell_k'(0) = \frac{(-1)^k}{2n} \cdot \frac{-1}{2 \sin^2 (t_k / 2)} = (-1)^{k+1} w_k . $$
This is the formula for $t = 0$. We apply it to $s \mapsto T(t + s)$ to get it for all $t$. With $T(t) = \sin nt$ and $t = 0$ it says $n = \sum_k (-1)^{k+1} w_k \sin n t_k = \sum_k w_k$.
:::

::: example ex:jkbn-riesz-one (Small degrees)
For $n = 1$ the points are $\frac\pi2$ and $\frac{3\pi}{2}$, with $w_1 = w_2 = \frac12$. So
$$ T'(t) = \tfrac12 \Big( T \Big( t + \frac\pi2 \Big) - T \Big( t - \frac\pi2 \Big) \Big) $$
for $T(t) = a + b \cos t + c \sin t$. This looks like a numerical derivative with a large step, but it is exact. For $n = 4$ the weights are $1.6421$, $0.2025$, $0.0904$ and $0.0650$, and then the same numbers in the opposite order. Most of the sum 4 is at the two points next to $t$, as @fig:jkbn-riesz shows.
:::

::: figure fig:jkbn-riesz {fig=n23-jkbn-riesz width=0.85}
The formula of M. Riesz for $n = 4$. At the distance $t_k$ from $t$ stands the factor $(-1)^{k+1} w_k$ of $T(t + t_k)$. The absolute values add up to 4.
:::

The next listing is the formula in Go. The package compares it with the exact derivative for random coefficients.

```go file=examples/N23/jackson/jackson.go region=riesz
func RieszDerivative(f func(float64) float64, n int, t float64) float64 {
    sum := 0.0
    for k := 1; k <= 2*n; k++ {
        tk := float64(2*k-1) * math.Pi / float64(2*n)
        s := math.Sin(tk / 2)
        w := 1 / (4 * float64(n) * s * s)
        if k%2 == 0 {
            w = -w
        }
        sum += w * f(t+tk)
    }
    return sum
}
```

## Bernstein's inequality

::: theorem thm:jkbn-bernstein (Bernstein's inequality) {lean="none: Mathlib has no such inequality for trigonometric polynomials; the proof comes with the Lean file of the volume"}
Let $T$ be a trigonometric polynomial of degree at most $n$ with real or complex coefficients. Then $\lVert T' \rVert \le n \, \lVert T \rVert$. Equality holds for $\sin nt$.
:::

::: proof
For $n = 0$ both sides are 0. For $n \ge 1$, @eq:jkbn-riesz gives $|T'(t)| \le \sum_k w_k \lVert T \rVert = n \lVert T \rVert$.
:::

This is **Bernstein's inequality for trigonometric polynomials**. The substitution $x = \cos \theta$ brings it to the interval.

::: corollary cor:jkbn-bernstein-interval (Bernstein's inequality on an interval) {lean="none: Mathlib has no such inequality; the proof comes with the Lean file of the volume"}
Let $p$ be a real or complex polynomial of degree at most $n$, and let $\lVert p \rVert$ be the maximum of $|p|$ on $[-1, 1]$. Then for $|x| < 1$
$$ |p'(x)| \le \frac{n}{\sqrt{1 - x^2}} \, \lVert p \rVert . $$
:::

::: proof
Let $T(\theta) = p(\cos \theta)$. Its degree is at most $n$, and $T'(\theta) = -p'(\cos \theta) \sin \theta$. So $|p'(\cos \theta)| \, |\sin \theta| \le n \lVert p \rVert$.
:::

Inside the interval the derivative has the size $n$. At the ends the bound is infinite, and there we need another one.

## Markov's inequality

::: lemma lem:jkbn-schur (From a weight to the ends) {lean="none: Mathlib has no such lemma; it comes with the Lean file of the volume"}
Let $n \ge 1$, and let $q$ be a polynomial of degree at most $n - 1$ with $|q(x)| \sqrt{1 - x^2} \le 1$ on $[-1, 1]$. Then $|q(x)| \le n$ on $[-1, 1]$.
:::

::: proof
Let $x_k = \cos \frac{(2k-1)\pi}{2n}$ for $1 \le k \le n$. These are the zeros of $T_n$.

*In the middle.* Let $|x| \le x_1$. Then $\sqrt{1 - x^2} \ge \sin \frac{\pi}{2n} \ge \frac1n$, because $\sin u \ge \frac{2u}{\pi}$ for $0 \le u \le \frac\pi2$. So $|q(x)| \le n$.

*Near the ends.* Let $x_1 < x \le 1$; the other end is similar. Interpolation of $q$ at the zeros of $T_n$ gives
$$ q(x) = \sum_{k=1}^n \frac{q(x_k)}{T_n'(x_k)} \cdot \frac{T_n(x)}{x - x_k} , \qquad |T_n'(x_k)| = \frac{n}{\sqrt{1 - x_k^2}} . $$
So $|q(x_k) / T_n'(x_k)| \le \frac1n$. All numbers $\frac{T_n(x)}{x - x_k}$ are positive, and their sum is $T_n'(x)$. Hence $|q(x)| \le \frac1n T_n'(x) = U_{n-1}(x)$. With $x = \cos \theta$ this is $\frac{\sin n\theta}{\sin \theta}$, and $|\sin n\theta| \le n |\sin \theta|$ by induction on $n$.
:::

::: theorem thm:jkbn-markov (Markov) {lean="none: Mathlib has bounds for derivatives of polynomials at points outside the interval; the proof comes with the Lean file of the volume"}
Let $p$ be a real or complex polynomial of degree at most $n$. On $[-1, 1]$ we have $\lVert p' \rVert \le n^2 \lVert p \rVert$. Equality holds for $T_n$.
:::

::: proof
Let $n \ge 1$ and $\lVert p \rVert > 0$. By @cor:jkbn-bernstein-interval the polynomial $q = \frac{p'}{n \lVert p \rVert}$ satisfies the condition of @lem:jkbn-schur. So $|p'| \le n^2 \lVert p \rVert$. For $T_n$ we have $T_n'(1) = n U_{n-1}(1) = n^2$.
:::

A. A. Markov found this inequality, and his brother V. A. Markov found the best bound for all higher derivatives [@markoff1916]. It is $\lVert p^{(k)} \rVert \le T_n^{(k)}(1) \, \lVert p \rVert$, which we state without a proof. Together they are the **Markov brothers' inequality**. Outside the interval the bound with $T_n^{(k)}$ is a part of @thm:chba-growth. @fig:jkbn-markov shows the two bounds for the derivative of $T_6$.

::: figure fig:jkbn-markov {fig=n23-jkbn-markov width=0.8}
The absolute value $|T_6'(x)|$ on $[-1, 1]$ (solid), below Bernstein's bound $\frac{6}{\sqrt{1 - x^2}}$ (dashed) and Markov's bound $36$ (dotted). The curve touches the first bound at 6 points, and it reaches the second one only at $\pm 1$.
:::

Both inequalities are needed. The smaller of the two bounds is Markov's only for $1 - x^2 < \frac{1}{n^2}$, that is, close to the ends.

::: check chk:jkbn-inequalities
1. Let $T \in \mathcal{T}_{10}$ with $|T| \le 3$. How large can $|T'|$ be?
2. Let $p$ be a polynomial of degree 10 with $|p| \le 1$ on $[-1, 1]$. Which bound for $|p'(0)|$ do you get from Bernstein, and which from Markov?
3. Why does the proof of @thm:jkbn-markov not use Bernstein's bound near $x = 1$?
:::
