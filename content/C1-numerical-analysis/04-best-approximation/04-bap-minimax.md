---
title: Minimax approximation
---

The error curve of @fig:bap-opening has six extreme points of equal size and alternating sign. Here is a smaller case that we can check by hand. The best constant for $f(x) = x^2$ on $[-1, 1]$ is $\frac{1}{2}$: the error $x^2 - \frac{1}{2}$ is $\frac{1}{2}$ at $\pm 1$ and $-\frac{1}{2}$ at $0$, and any other constant makes one of these values larger. The same error alternates at three points, and we shall see that this makes $\frac{1}{2}$ also the best line. This section proves that such alternation is the mark of the best approximation in the max norm.

## Definition and the alternation condition

::: definition def:bap-minimax (Minimax approximation)
Let $f \in C[a, b]$ and $n \ge 0$. A polynomial $p^* \in \mathcal{P}_n$ with $\lVert f - p^* \rVert_\infty = E_n(f)$ is a **minimax approximation** of degree $n$ to $f$. The name comes from $E_n(f) = \min_{p} \max_{x} \lvert f(x) - p(x) \rvert$.
:::

::: lean def:bap-minimax
:::

By @thm:bap-existence a minimax approximation exists. We say that $e = f - p$ equioscillates at $m$ points if there are points $a \le x_1 < x_2 < \dots < x_m \le b$ and a sign $\sigma = \pm 1$ with
$$ e(x_i) = \sigma \, (-1)^{i} \, \lVert e \rVert_\infty \qquad (i = 1, \dots, m) . $$ {#eq:bap-alternation}

::: theorem thm:bap-equioscillation (Equioscillation theorem) {lean="none: Mathlib has no theory of best uniform approximation by polynomials, and the proof is long"}
Let $f \in C[a, b]$ and $p \in \mathcal{P}_n$. Then $p$ is a minimax approximation of degree $n$ to $f$ if and only if $f - p$ equioscillates at $n + 2$ points of $[a, b]$. The minimax approximation is unique.
:::

This is the **equioscillation theorem**, also called Chebyshev's alternation theorem.

::: proof
Put $e = f - p$ and $E = \lVert e \rVert_\infty$. If $E = 0$, then $f = p \in \mathcal{P}_n$ and all three claims hold, so let $E > 0$.

*Sufficiency.* Let $e$ equioscillate at $x_1 < \dots < x_{n + 2}$, and suppose that some $q \in \mathcal{P}_n$ has $\lVert f - q \rVert_\infty < E$. At each $x_i$,
$$ (q - p)(x_i) = e(x_i) - (f - q)(x_i) , $$
and since $\lvert (f - q)(x_i) \rvert < E = \lvert e(x_i) \rvert$, the sign of $(q - p)(x_i)$ is the sign of $e(x_i)$. These signs alternate at $n + 2$ points, so $q - p \in \mathcal{P}_n$ has $n + 1$ zeros and $q = p$, which is false.

*Necessity.* Let $p$ be a minimax approximation. Since $e$ is uniformly continuous, we can cut $[a, b]$ into closed intervals $I_1, \dots, I_N$, in order, on each of which $e$ varies by less than $E/2$. Call $I_j$ marked if $\lvert e \rvert$ reaches $E$ on it. On a marked interval $\lvert e \rvert > E/2$, so $e$ has one sign there, and two marked intervals with opposite signs cannot touch. Group the marked intervals into maximal runs in which the sign does not change, and let $k$ be the number of runs. If $k \ge n + 2$, one point of $\lvert e \rvert = E$ from each run gives the alternation, so suppose $k \le n + 1$. Between two consecutive runs there is an unmarked interval, and we choose a point $z_i$ inside it, $i = 1, \dots, k - 1$. The polynomial
$$ q(x) = \pm (z_1 - x)(z_2 - x) \cdots (z_{k - 1} - x) $$
has degree $k - 1 \le n$, and with the right sign it has the sign of $e$ on every marked interval. On the union of the marked intervals $\lvert q \rvert \ge \mu > 0$, and on the unmarked intervals $\lvert e \rvert \le E' < E$, both by the extreme value theorem. For $0 < \varepsilon < E/(2 \lVert q \rVert_\infty)$ consider $p + \varepsilon q$. On a marked interval $\varepsilon \lvert q \rvert < E/2 < \lvert e \rvert$ with the same sign, so $\lvert e - \varepsilon q \rvert = \lvert e \rvert - \varepsilon \lvert q \rvert \le E - \varepsilon \mu$. On an unmarked one $\lvert e - \varepsilon q \rvert \le E' + \varepsilon \lVert q \rVert_\infty$, which is less than $E$ for small $\varepsilon$. So $\lVert f - (p + \varepsilon q) \rVert_\infty < E$, which contradicts the choice of $p$.

*Uniqueness.* Let $p$ and $q$ be minimax approximations. Then $r = (p + q)/2$ is one too, since $\lVert f - r \rVert_\infty \le \frac{1}{2} \lVert f - p \rVert_\infty + \frac{1}{2} \lVert f - q \rVert_\infty = E$. By necessity $f - r$ equioscillates at $n + 2$ points $x_i$. At each, $\frac{1}{2} \bigl( (f - p)(x_i) + (f - q)(x_i) \bigr) = \pm E$ with both terms of size at most $E$, so both equal $\pm E$ and $p(x_i) = q(x_i)$. Thus $p - q \in \mathcal{P}_n$ has $n + 2$ zeros, and $p = q$.
:::

A non-example: equioscillation at fewer points is not enough. For $f = x^2$ on $[0, 1]$ the error of the line $p = x$ is $x^2 - x$, which takes its extreme value $-\frac{1}{4}$ at one point only. The line $x - \frac{1}{8}$ gives the error $x^2 - x + \frac{1}{8}$, equal to $\frac{1}{8}, -\frac{1}{8}, \frac{1}{8}$ at $0, \frac{1}{2}, 1$, so it is the minimax line and $E_1(x^2) = \frac{1}{8}$ on $[0, 1]$.

## A lower bound

The sufficiency argument proves more: any alternation of sign, even with unequal sizes, gives a lower bound for $E_n(f)$.

::: proposition prop:bap-de-la-vallee-poussin (Lower bound of de la Vallée Poussin) {lean="none: the proof needs the best uniform approximation E_n of f, which Mathlib does not have"}
Let $p \in \mathcal{P}_n$, and let $a \le x_1 < \dots < x_{n + 2} \le b$ be points at which $f - p$ is nonzero with alternating signs. Then
$$ \min_{i} \lvert f(x_i) - p(x_i) \rvert \le E_n(f) \le \lVert f - p \rVert_\infty . $$
:::

::: proof
The right inequality is the definition of $E_n(f)$. If $q \in \mathcal{P}_n$ had $\lVert f - q \rVert_\infty < \min_i \lvert (f - p)(x_i) \rvert$, the argument of sufficiency would again give $q - p$ alternating signs at $n + 2$ points, so $q = p$, which is false.
:::

For $e^{x}$ on $[-1, 1]$ and $n = 1$, choose the line with $e^{x_i} - (a + b x_i) = (-1)^{i} h$ at $x_0, x_1, x_2 = -1, 0, 1$. Then $b = \sinh 1$ and $h = (e + e^{-1} - 2)/4 = 0.2715$, and the largest error of this line is $0.2861$, at $x = \log \sinh 1$. So $0.2715 \le E_1(e^{x}) \le 0.2861$. The true value is $0.2788$, with the alternation points $-1$, $0.1614$ and $1$ of @fig:bap-norms.

## Examples

*Powers.* The error $x^{n + 1} - p$ for $p \in \mathcal{P}_n$ is a monic polynomial of degree $n + 1$, so by @thm:bap-chebyshev-minimal the best $p$ is $x^{n + 1} - 2^{-n} T_{n + 1}$, with $E_n(x^{n + 1}) = 2^{-n}$ on $[-1, 1]$. The error $2^{-n} T_{n + 1}$ equioscillates at the $n + 2$ extreme points of $T_{n + 1}$, and the uniqueness in @thm:bap-equioscillation shows that $2^{-n} T_{n + 1}$ is the only monic polynomial of least norm.

*Even functions.* If $f$ is even on $[-1, 1]$ and $p$ is its minimax approximation, then $p(-x)$ is one too, since $\lvert f(x) - p(-x) \rvert = \lvert f(-x) - p(-x) \rvert$. By uniqueness $p$ is even.

*The absolute value.* For $f = \lvert x \rvert$ and $n = 2$ the candidate $x^2 + \frac{1}{8}$ has the error $\lvert x \rvert - x^2 - \frac{1}{8}$, which equals $-\frac{1}{8}, \frac{1}{8}, -\frac{1}{8}, \frac{1}{8}, -\frac{1}{8}$ at $-1, -\frac{1}{2}, 0, \frac{1}{2}, 1$ and stays between these values. That is five points, so $x^2 + \frac{1}{8}$ is the minimax approximation of degree 2 and also of degree 3, with $E_2 = E_3 = \frac{1}{8}$. For degree 6, @fig:bap-equioscillation shows the error of the minimax approximation, computed by the algorithm below.

::: figure fig:bap-equioscillation {fig=c1-bap-equioscillation width=0.9}
The error $\lvert x \rvert - p^*(x)$ of the minimax approximation of degree 6 to $\lvert x \rvert$ on $[-1, 1]$. It equioscillates at nine points (dots), $0$, $\pm 0.1954$, $\pm 0.5726$, $\pm 0.8831$ and $\pm 1$, more than the $n + 2 = 8$ that @thm:bap-equioscillation requires, with $E_6 = 0.045929$.
:::

The products $n E_n(\lvert x \rvert)$ for $n = 2, 4, 6, 8, 10$ are $0.250$, $0.270$, $0.276$, $0.278$ and $0.278$. So $E_n(\lvert x \rvert)$ falls like $1/n$ only, slowly, because of the corner at $0$.

## The Remez algorithm

The equioscillation theorem turns the search for $p^*$ into a search for $n + 2$ points. The **Remez algorithm** [@remez1934] alternates between the points and the polynomial.

1. Choose a reference $a \le x_0 < x_1 < \dots < x_{n + 1} \le b$, for example the $n + 2$ extreme points of $T_{n + 1}$ mapped to $[a, b]$.
2. Solve the linear system $p(x_i) + (-1)^{i} E = f(x_i)$, $i = 0, \dots, n + 1$, for the $n + 1$ coefficients of $p$ and the levelled error $E$.
3. Find the zeros of $f - p$ between consecutive reference points, and in each of the $n + 2$ intervals they define, a point where $\lvert f - p \rvert$ is largest. These points form the new reference.
4. Stop when $\lVert f - p \rVert_\infty - \lvert E \rvert$ is small compared with $\lVert f - p \rVert_\infty$; otherwise return to step 2.

The system of step 2 is nonsingular: if $p(x_i) + (-1)^{i} E = 0$ for all $i$ with $E \ne 0$, then $p$ has alternating signs at $n + 2$ points and so $n + 1$ zeros, so $p = 0$ and then $E = 0$. After step 2, $f - p$ has the alternating values $(-1)^{i} E$ at the reference, so @prop:bap-de-la-vallee-poussin gives
$$ \lvert E \rvert \le E_n(f) \le \lVert f - p \rVert_\infty $$ {#eq:bap-remez-bracket}
at every step. The algorithm certifies its own accuracy. For $f$ twice differentiable it converges quadratically once the reference is near the optimal one [@trefethen2019, Chapter 10].

The Go function follows these steps. It uses the Chebyshev basis on $[a, b]$ for $p$, finds the zeros by bisection and the extreme points by sampling and golden section search:

```go file=examples/C1/approx/remez.go region=remez
for it := 0; it < steps; it++ {
    // solve p(x_i) + (-1)^i E = f(x_i), i = 0, ..., n+1, for p and E
    A := make([][]float64, m)
    r := make([]float64, m)
    for i, x := range ref {
        A[i] = append(ChebyshevT(n, s(x)), float64(1-2*(i%2)))
        r[i] = f(x)
    }
    sol := solve(A, r)
    c, lev = sol[:n+1], sol[n+1]
    e := func(x float64) float64 { return f(x) - Clenshaw(c, s(x)) }
    // e changes sign between neighbouring points of the reference: one zero in each gap
    z := []float64{a}
    for i := 0; i+1 < m; i++ {
        z = append(z, bisect(e, ref[i], ref[i+1]))
    }
    z = append(z, b)
    // the new reference: the point of largest |e| between neighbouring zeros
    maxErr = 0
    for i := range ref {
        ref[i] = argmaxAbs(e, z[i], z[i+1])
        maxErr = math.Max(maxErr, math.Abs(e(ref[i])))
    }
    if maxErr-math.Abs(lev) <= rel*maxErr {
        break
    }
}
```

@fig:bap-remez shows three steps for $f(x) = \sqrt{x + 1}$ on $[-1, 1]$ with $n = 4$. The square root has an infinite slope at $-1$, so the first error is far from level there. The brackets @eq:bap-remez-bracket are $[0.0224, 0.0798]$, $[0.04808, 0.05407]$ and $[0.04904, 0.04907]$, and the run ends with $E_4 = 0.049059$.

::: figure fig:bap-remez {fig=c1-bap-remez width=0.95}
Three steps of the Remez algorithm for $\sqrt{x + 1}$ of degree 4 on $[-1, 1]$, starting from the extreme points of $T_5$. Each panel shows the error $f - p$ (accent), the levelled error $\pm \lvert E \rvert$ (dashed) and the reference (dots). (a) $\lvert E \rvert = 0.0224$, largest error $0.0798$. (b) $0.04808$ against $0.05407$. (c) $0.04904$ against $0.04907$.
:::

::: pitfall pit:bap-levelled
The levelled error $E$ of a step is a lower bound for $E_n(f)$, not the error of the step's polynomial. Report the bracket @eq:bap-remez-bracket, and remember that the upper end is only as good as the search for the largest error in step 3. A coarse search that misses a peak gives a false bracket.
:::

::: check chk:bap-minimax
1. Show that the best constant approximation to $f \in C[a, b]$ is $(\max f + \min f)/2$.
2. The error of some line for $f$ on $[0, 1]$ takes the values $0.1$, $-0.12$, $0.09$ at $0$, $0.5$, $1$. What does this say about $E_1(f)$?
3. Why does the Remez algorithm need $n + 2$ reference points and not $n + 1$?
:::
