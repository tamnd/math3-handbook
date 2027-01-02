---
title: Newton's method of Kleinman
---

You have a law $u = K_0 x$ that stabilizes, but it is not optimal. By @lem:lqrg-lyapunov its price is $(x^0)^{\mathsf T} P_0 x^0$, where $P_0$ solves a linear equation. If $P_0$ were the optimal matrix, the optimal gain would be $-R^{-1} B^{\mathsf T} P_0$. So take this gain, compute its price, and repeat. Each step solves a linear equation, and no quadratic equation appears. Kleinman showed in 1968 that this works, and that it is Newton's method for @eq:lqrg-are.

## The iteration

The data are as in @sec:lqrg-infinite. For a symmetric $X$ put $K_X = -R^{-1} B^{\mathsf T} X$. For each gain $K$ and each symmetric $X$,
$$ (A + BK)^{\mathsf T} X + X (A + BK) = \operatorname{Ric}(X) - Q - K^{\mathsf T} R K + (K - K_X)^{\mathsf T} R (K - K_X) . $$ {#eq:lqrg-any-gain}
To check it, expand the last term with $R K_X = -B^{\mathsf T} X$: it equals $K^{\mathsf T} R K + K^{\mathsf T} B^{\mathsf T} X + X B K + X G X$, and the right side becomes $A^{\mathsf T} X + X A + K^{\mathsf T} B^{\mathsf T} X + X B K$.

::: definition def:lqrg-kleinman (Kleinman iteration) {lean="none: Mathlib has no control systems"}
Let $K_0$ be a gain with $A + B K_0$ Hurwitz. The **Kleinman iteration** defines, for $i = 0, 1, 2, \dots$, the matrix $P_i$ as the solution of
$$ (A + B K_i)^{\mathsf T} P_i + P_i (A + B K_i) = -(Q + K_i^{\mathsf T} R K_i) , $$ {#eq:lqrg-kleinman}
and the next gain $K_{i+1} = K_{P_i} = -R^{-1} B^{\mathsf T} P_i$.
:::

For the iteration to make sense, each $A + B K_i$ must be Hurwitz, so that @lem:lqrg-lyapunov gives exactly one $P_i$. The theorem shows this.

::: theorem thm:lqrg-kleinman (Kleinman's iteration converges) {lean="none: Mathlib has no control systems"}
Let $Q \succeq 0$, $R \succ 0$, and let $A + B K_0$ be Hurwitz. Let $P$ be the matrix of @thm:lqrg-infinite.

1. Each $A + B K_i$ is Hurwitz, and $P_0 \succeq P_1 \succeq P_2 \succeq \dots \succeq P$.
2. The $P_i$ converge to a solution $P_\infty \succeq P$ of @eq:lqrg-are.
3. If $(Q, A)$ is detectable, then $P_\infty = P$, and there is a constant $c$ that depends on the data and on $K_0$ such that $\|P_{i+1} - P\| \le c \, \|P_i - P\|^2$ for all $i$.
:::

The plan of the proof has four points.

- With @eq:lqrg-any-gain, the new gain satisfies a Lyapunov equation with the old matrix $P_i$ and a right side that is negative semidefinite, so it stabilizes.
- The difference $P_i - P_{i+1}$ solves a Lyapunov equation with a positive semidefinite right side, so the sequence decreases; each $P_i$ is a price, so it stays above $P$.
- The limit of the defining equations is @eq:lqrg-are.
- The error $\Delta_i = P_i - P$ solves a Lyapunov equation whose right side is quadratic in $\Delta_{i-1}$.

::: proof
Put $F_i = A + B K_i$ and $D_i = K_i - K_{i+1}$.

Step 1: an identity. Let $F_i$ be Hurwitz. By @lem:lqrg-lyapunov, $P_i$ exists and $P_i \succeq 0$. Apply @eq:lqrg-any-gain with $X = P_i$ and $K = K_i$, and compare with @eq:lqrg-kleinman: this gives $\operatorname{Ric}(P_i) = -D_i^{\mathsf T} R D_i$. Apply @eq:lqrg-any-gain with $X = P_i$ and $K = K_{i+1} = K_{P_i}$:
$$ F_{i+1}^{\mathsf T} P_i + P_i F_{i+1} = -Q - K_{i+1}^{\mathsf T} R K_{i+1} - D_i^{\mathsf T} R D_i . $$ {#eq:lqrg-kleinman-identity}

Step 2: the new gain stabilizes. Let $F_{i+1} v = \lambda v$ with $v \ne 0$ and $\operatorname{Re} \lambda \ge 0$. Multiply @eq:lqrg-kleinman-identity by $v^*$ and $v$:
$$ 2 \operatorname{Re} \lambda \; v^* P_i v = -v^* Q v - |R^{1/2} K_{i+1} v|^2 - |R^{1/2} D_i v|^2 . $$
The left side is at least $0$ and the right side at most $0$, so $D_i v = 0$. Then $F_i v = F_{i+1} v + B D_i v = \lambda v$, against $F_i$ Hurwitz. So $F_{i+1}$ is Hurwitz, and by induction all $F_i$ are Hurwitz.

Step 3: the sequence decreases. Subtract @eq:lqrg-kleinman for $i + 1$ from @eq:lqrg-kleinman-identity:
$$ F_{i+1}^{\mathsf T} (P_i - P_{i+1}) + (P_i - P_{i+1}) F_{i+1} = -D_i^{\mathsf T} R D_i . $$
By @lem:lqrg-lyapunov, $P_i - P_{i+1} \succeq 0$.

Step 4: the lower bound. By @lem:lqrg-lyapunov, $(x^0)^{\mathsf T} P_i x^0$ is the price of the law $u = K_i x$. By @thm:lqrg-infinite this is at least $(x^0)^{\mathsf T} P x^0$. So $P_i \succeq P$. This proves part 1.

Step 5: the limit. For each $\xi$, $\xi^{\mathsf T} P_i \xi$ decreases and is bounded below, so it converges. As in step 4 of the proof of @thm:lqrg-infinite, each entry converges. Let $P_\infty$ be the limit. Then $P_\infty \succeq P$ and $K_{i+1} \to K_\infty = K_{P_\infty}$. Let $i \to \infty$ in @eq:lqrg-kleinman for $i + 1$. The limit equation is @eq:lqrg-any-gain with $X = P_\infty$ and $K = K_{P_\infty}$, in which the left side equals $-Q - K^{\mathsf T} R K$. So $\operatorname{Ric}(P_\infty) = 0$. This proves part 2.

Step 6: detectability. By @thm:lqrg-detectable, $P$ is the only positive semidefinite solution, so $P_\infty = P$. Put $\Delta_i = P_i - P \succeq 0$ and $K = K_P$. Since $\operatorname{Ric}(P) = 0$ and $K_{i+1} - K = -R^{-1} B^{\mathsf T} \Delta_i$, @eq:lqrg-any-gain with $X = P$ gives $F_{i+1}^{\mathsf T} P + P F_{i+1} = -Q - K_{i+1}^{\mathsf T} R K_{i+1} + \Delta_i G \Delta_i$. Subtract this from @eq:lqrg-kleinman for $i + 1$:
$$ F_{i+1}^{\mathsf T} \Delta_{i+1} + \Delta_{i+1} F_{i+1} = -\Delta_i G \Delta_i . $$ {#eq:lqrg-newton-error}

Step 7: the quadratic bound. Let $M_{i+1}$ solve $F_{i+1} M + M F_{i+1}^{\mathsf T} = -I$. By @lem:lqrg-lyapunov for $F_{i+1}^{\mathsf T}$, $M_{i+1} \succeq 0$. By @eq:lqrg-newton-error,
$$ \operatorname{tr} \Delta_{i+1} = -\operatorname{tr} \bigl( \Delta_{i+1} (F_{i+1} M_{i+1} + M_{i+1} F_{i+1}^{\mathsf T}) \bigr) = -\operatorname{tr} \bigl( (F_{i+1}^{\mathsf T} \Delta_{i+1} + \Delta_{i+1} F_{i+1}) M_{i+1} \bigr) = \operatorname{tr} (\Delta_i G \Delta_i M_{i+1}) . $$
For $U, W \succeq 0$ we have $W^{1/2} U W^{1/2} \preceq \|U\| W$, so $\operatorname{tr}(U W) \le \|U\| \operatorname{tr} W \le n \|U\| \|W\|$. The norm of a positive semidefinite matrix is its largest eigenvalue, which is at most its trace. So
$$ \|\Delta_{i+1}\| \le \operatorname{tr} \Delta_{i+1} \le n \, \|G\| \, \|M_{i+1}\| \, \|\Delta_i\|^2 . $$
It remains to bound $\|M_{i+1}\|$. The gains converge, so $F_i \to F_\infty = A - GP$, which is Hurwitz by @thm:lqrg-detectable. For a Hurwitz $F$ the linear map $M \mapsto F M + M F^{\mathsf T}$ is invertible by @cor:tp-sylvester. Its matrix depends continuously on $F$, and by Cramer's rule so does the inverse. So $M_{i+1} \to M_\infty$, and $c = n \|G\| \sup_i \|M_{i+1}\|$ is finite.
:::

Why is this Newton's method? The derivative of $\operatorname{Ric}$ at $X$ in the direction $E$ is $(A - GX)^{\mathsf T} E + E (A - GX)$. Newton's step from $P_{i-1}$ solves $\operatorname{Ric}(P_{i-1}) + (A - G P_{i-1})^{\mathsf T} (Y - P_{i-1}) + (Y - P_{i-1})(A - G P_{i-1}) = 0$ for $Y$. Here $A - G P_{i-1} = F_i$, and the terms without $Y$ on the left add up to $Q + P_{i-1} G P_{i-1} = Q + K_i^{\mathsf T} R K_i$. So the step is @eq:lqrg-kleinman, and $Y = P_i$. Part 3 is the quadratic rate that Newton's method has in many other problems.

::: example ex:lqrg-kleinman-scalar (Newton for one state)
Let $x' = x + u$ with $q = 3$ and $r = 1$. The only solution $p \ge 0$ of $2p - p^2 + 3 = 0$ is $p = 3$. Start with $k_0 = -2$, so $A + B k_0 = -1$. The equation @eq:lqrg-kleinman reads $2 (1 + k_i) p_i = -(3 + k_i^2)$, and $k_{i+1} = -p_i$. So
$$ p_i = \frac{p_{i-1}^2 + 3}{2 (p_{i-1} - 1)} , $$
which is Newton's method for $-p^2 + 2p + 3 = 0$. The values are $p_0 = 3.5$, $p_1 = 3.05$, $p_2 = 3.000609756$ and $p_3 = 3.0000000929$. The errors $0.5$, $0.05$, $6.1 \cdot 10^{-4}$ and $9.3 \cdot 10^{-8}$ decrease, as part 1 says. They satisfy $p_i - 3 = (p_{i-1} - 3)^2 / (2 (p_{i-1} - 1))$, so each is between a fifth and a quarter of the square of the one before.
:::

For the broom of @ex:lqrg-broom with $\rho = 1$, start from the gains of @ex:stbz-cart-gains for the roots $-1, -1, -2, -2$. @fig:lqrg-newton shows the error. After four steps it is $2 \cdot 10^{-10}$, and then the rounding of the Lyapunov solver stops the decrease.

::: figure fig:lqrg-newton {fig=c24-lqrg-newton width=0.7}
The Frobenius norm of $P_i - P$ in Kleinman's iteration, in a logarithmic scale. Dots: the broom on the cart with $Q = \operatorname{diag}(1, 0, 1, 0)$ and $R = 1$, from the gains of Chapter 4 for the roots $-1, -1, -2, -2$. Circles: $x' = x + u$ with $q = 3$ from $k_0 = -2$. The number of correct digits doubles at each step until the rounding level.
:::

```go file=examples/C24/lqr/lqr.go region=kleinman
// Kleinman runs the iteration of thm:lqrg-kleinman from a gain K0 for which
// A + B K0 is Hurwitz. Step i solves the Lyapunov equation
// (A + B K_i)^T P_i + P_i (A + B K_i) = -(Q + K_i^T R K_i) and puts
// K_{i+1} = -R^{-1} B^T P_i. It returns P_0, ..., P_{steps-1}.
func Kleinman(a, b, q, r, k0 linsys.Matrix, steps int) []linsys.Matrix {
    k := k0
    var ps []linsys.Matrix
    for i := 0; i < steps; i++ {
        f := lin(1, a, 1, linsys.Mul(b, k))
        m := lin(1, q, 1, linsys.Mul(linsys.Mul(linsys.Transpose(k), r), k))
        p := lyapunov.LyapunovSolve(f, m)
        ps = append(ps, p)
        k = Gain(b, r, p)
    }
    return ps
}
```

## When a hypothesis is missing

The start must stabilize. For $x' = x + u$ with $q = 3$, take $k_0 = 0$, so $A + B k_0 = 1$. The equation @eq:lqrg-kleinman still has a solution, $p_0 = -1.5$, but it is not a price. The same formula then gives $p_1 = -1.05$ and $p_2 = -1.00061$, and the values converge to the other root $-1$ of the quadratic. This solution is negative, and $A - G(-1) = 2$.

Without detectability the limit is not $P$. For $x' = x + u$ with $q = 0$ and $k_0 = -2$ we get $p_0 = 4 / 2 = 2$ and $k_1 = -2$ again. The iteration stays at the stabilizing solution $2$, while $P = 0$.

::: check chk:lqrg-kleinman
1. For $x' = u$ with $q = r = 1$ and $k_0 = -2$, compute $p_0$ and $p_1$. What is the limit?
2. Step 4 of the proof uses no computation. Why is the price of the law $u = K_i x$ at least $(x^0)^{\mathsf T} P x^0$?
3. In @ex:lqrg-kleinman-scalar, show from the formula that $p_i > 3$ for all $i$ when $p_0 > 3$.
:::
