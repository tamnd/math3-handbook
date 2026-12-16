---
title: The milestone
---

Chapter 11 and this chapter rest on two theorems of Dahlquist. They look at a linear multistep method from two sides. The first lets $h \to 0$ on a fixed problem. The second fixes $h$ and lets the problem be as stiff as it likes.

| | Equivalence theorem and first barrier | Second barrier |
| --- | --- | --- |
| The question | Do the values converge as $h \to 0$? | Do the values stay bounded for every $h$ on stiff linear problems? |
| The condition | zero-stability: the roots of $\rho$ (@def:lmm-zero-stable) | A-stability: the roots of $\rho - z \sigma$ for all $\operatorname{Re} z \le 0$ (@def:stf-a-stable) |
| What it gives | consistent and zero-stable is the same as convergent (@thm:lmm-equivalence) | a bound for every step, without a limit from $\lambda$ |
| What it forbids | order above $k + 2$ for even $k$, $k + 1$ for odd $k$, $k$ for explicit methods (@thm:lmm-first-barrier) | order above 2, and $C > -\frac{1}{12}$ at order 2 (@thm:stf-second-barrier) |
| What it allows | Adams methods of every order, BDF up to $k = 6$ | the trapezoidal method and BDF2 |

The first theorem is about every problem, and its barrier still leaves high orders. The second is about the class of stiff problems, and its barrier is severe: an A-stable multistep method is no more accurate than the trapezoidal method. Both proofs turn a property of the method into a statement about where the roots of a polynomial lie, and then use complex analysis on these roots.

## Living with the barrier

Stiff solvers in practice use three ways around the second barrier.

1. *Weaker stability.* BDF methods of order 3 to 6 are A($\alpha$)-stable with the angles of @fig:stf-bdf-regions. Many stiff problems have their large eigenvalues near the negative real axis, and for them a sector is enough. The BDF codes that began with C. W. Gear [@gear1971] change the order and the step, and they solve one system of size $n$ with the matrix $I - h \beta_k J$ in each Newton iteration. This makes a step cheap. The limits are the order, at most 5 or 6, and eigenvalues close to the imaginary axis, which leave the sector.
2. *One-step methods.* Implicit Runge-Kutta methods are not linear multistep methods, and the barrier does not apply. Radau IIA with three stages has order 5 and is L-stable. Each step solves a larger system, but the steps can be long, and the method damps the fast components fully. It suits high accuracy and problems with eigenvalues near the imaginary axis.
3. *Low order.* For moderate accuracy the trapezoidal method and BDF2 are often enough, and they are simple to implement and to analyse.

The program of BDF2 with variable steps shows the work of a multistep code. With the step ratio $w = h_n/h_{n - 1}$ the method interpolates $y_{n - 1}$, $y_n$ and $y_{n + 1}$ by a quadratic, and asks that its derivative at $t_{n + 1}$ equals $f(t_{n + 1}, y_{n + 1})$. Each step solves $z = g + c f(t_{n + 1}, z)$ for $z = y_{n + 1}$ by Newton's method, with the start value from linear extrapolation.

```go file=examples/C1/stiff/stiff.go region=bdf-variable
// solve z = g + c f(t, z) by Newton's method from the given z
for it := 0; it < 10; it++ {
    fz := f(t, z)
    res.Evals++
    r := make([]float64, n)
    for i := range r {
        r[i] = -(z[i] - g[i] - c*fz[i])
    }
    J := jac(t, z)
    M := make([][]float64, n) // I - c J
    for i := range M {
        M[i] = make([]float64, n)
        for j := range M[i] {
            M[i][j] = -c * J[i][j]
        }
        M[i][i]++
    }
    d := solve(M, r)
    small := true
    for i := range z {
        z[i] += d[i]
        if math.Abs(d[i]) > 1e-12*(1+ode.Norm(z)) {
            small = false
        }
    }
    if small {
        return z, true
    }
}
```

The three solvers of the volume compare as follows on Robertson's problem @eq:stf-robertson on $[0, 40]$ with the relative tolerance $10^{-6}$. The table gives the accepted steps, the evaluations of $f$, the rejected steps, and the largest relative error of a component at $t = 40$ against a reference solution.

| Solver | Steps | Evaluations of $f$ | Rejected | Relative error |
| --- | --- | --- | --- | --- |
| Radau IIA, 3 stages | 23 | 1026 | 0 | $7.2 \cdot 10^{-8}$ |
| BDF2 | 393 | 987 | 3 | $5.6 \cdot 10^{-5}$ |
| Dormand-Prince | 36140 | 296305 | 13244 | $2.1 \cdot 10^{-2}$ |

The explicit pair does three hundred times the work of the implicit solvers and gives the worst answer. Its error test is relative to $1 + \lvert y_i \rvert$, which does not resolve the small $y_2$, and more than a quarter of its steps are rejected at the stability limit. The two implicit solvers use about the same number of evaluations of $f$. Radau IIA spends them in Newton iterations on few long steps, and BDF2 in many cheap steps of lower order. The counts leave out the Jacobians and the LU factorizations, which dominate for large $n$, and there the cheaper systems of BDF codes pay off.

## What the volume has built

The last chapter used most of the tools of the volume. It took rounding and conditioning from Chapter 1, and Newton's method for the stage equations from Chapter 2. The collocation methods rest on interpolation and quadrature from Chapters 3 and 6, the Newton matrices on Gaussian elimination from Chapter 7, and the stiffness of a system on the eigenvalues of Chapter 9. The methods themselves come from Chapters 10 and 11. The pattern of the volume repeats here: a method is derived from an approximation, its error is proved, its stability is analysed, and a program checks both.

::: check chk:stf-milestone
1. Which of these methods are ruled out by the second barrier: an A-stable 3-step method of order 3, an A($80°$)-stable 3-step method of order 3, an A-stable implicit Runge-Kutta method of order 6?
2. Why does BDF2 need fewer evaluations of $f$ per step than Radau IIA, and why does it need more steps?
3. Name two reasons why the explicit pair in the table rejects so many steps.
:::
