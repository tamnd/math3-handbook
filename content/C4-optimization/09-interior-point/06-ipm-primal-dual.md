---
title: Primal-dual methods in practice
---

The short-step method needs a start near the central path, and its steps are short. The methods in use drop both demands. A **primal-dual interior point method** moves $x$, $y$ and $s$ together by Newton steps on the equations @eq:ipm-relaxed-kkt, keeps $x > 0$ and $s > 0$, and chooses the target $\sigma \mu$ and the step length at each step. The version of S. Mehrotra [@mehrotra1992] is the base of most codes for linear programs.

## Starting from an infeasible point

The first two rows of @eq:ipm-newton-system are linear, so Newton's method solves them in one full step. A shorter step solves a part of them. If $x_+ = x + \alpha_p \Delta x$, then
$$ r_p^+ = b - A x - \alpha_p A \Delta x = (1 - \alpha_p) \, r_p , $$
and in the same way $r_d^+ = (1 - \alpha_d) r_d$ when $y$ and $s$ move by the step $\alpha_d$. So the method can start at any $x > 0$, $s > 0$, such as $x = s = e$ and $y = 0$. The residuals fall by the factors $1 - \alpha_p$ and $1 - \alpha_d$, and they vanish after the first full step. The steps $\alpha_p$ for $x$ and $\alpha_d$ for $(y, s)$ may differ.

## The predictor-corrector method

At a point $(x, y, s)$ the affine step is the solution of @eq:ipm-newton-system with $\sigma = 0$. It aims at the solution of the linear program, and how far it can go tells how much $\mu$ can fall in this step. If it can go far, the target is small. The full affine step gives the products $(x_j + \Delta x_j^a)(s_j + \Delta s_j^a) = \Delta x_j^a \Delta s_j^a$, not $0$, and the corrector step removes this second-order term.

::: algorithm alg:ipm-primal-dual (Mehrotra's predictor-corrector method) {lean="none: the routine works with floating point numbers and a tolerance, and Mathlib has no specification for its output"}
Input: $A$, $b$, $c$, a point with $x > 0$ and $s > 0$, and a tolerance $\varepsilon > 0$.
1. repeat:
2. | compute $r_p$, $r_d$ and $\mu = \langle x, s \rangle / n$; stop if $\mu$, $\lVert r_p \rVert$ and $\lVert r_d \rVert$ are below $\varepsilon$, relative to $b$ and $c$
3. | predictor: solve @eq:ipm-newton-system with $r_c = -XSe$ for the affine step $(\Delta x^a, \Delta y^a, \Delta s^a)$
4. | let $\alpha_p^a$ and $\alpha_d^a$ be the largest steps at most $1$ with $x + \alpha_p^a \Delta x^a \ge 0$ and $s + \alpha_d^a \Delta s^a \ge 0$
5. | set $\mu_a = \langle x + \alpha_p^a \Delta x^a, s + \alpha_d^a \Delta s^a \rangle / n$ and $\sigma = (\mu_a / \mu)^3$
6. | corrector: solve @eq:ipm-newton-system with the same matrix and $r_c = \sigma \mu e - XSe - \Delta X^a \Delta S^a e$
7. | set $\alpha_p$ and $\alpha_d$ to the least of $1$ and $0.99$ times the step to the boundary of $x \ge 0$ and of $s \ge 0$
8. | set $x = x + \alpha_p \Delta x$ and $(y, s) = (y, s) + \alpha_d (\Delta y, \Delta s)$
:::

The two solves share one matrix. In the form of the Link section at the end of this chapter, this is the matrix $A D A^{\mathsf T}$ with $D = XS^{-1}$, and its Cholesky factorization is the main cost of a step. The second solve costs only two triangular solves. The cube in $\sigma = (\mu_a/\mu)^3$ is a rule found by experiment, and it works well over a wide range of problems [@mehrotra1992]. The function `PrimalDual` in `examples/C4/interior/` has the step

```go file=examples/C4/interior/primaldual.go region=mehrotra
rc := make([]float64, n)
for j := range rc {
    rc[j] = -x[j] * s[j]
}
L := Factor(lp.A, x, s)                        // one factorization for both solves
ax, _, as := Newton(lp.A, L, x, s, rp, rd, rc) // the affine step
ap, ad := maxStep(x, ax), maxStep(s, as)
muAff := convex.Dot(step(x, ap, ax), step(s, ad, as)) / float64(n)
sigma := math.Pow(muAff/mu, 3) // the centering parameter
for j := range rc {
    rc[j] = sigma*mu - x[j]*s[j] - ax[j]*as[j]
}
dx, dy, ds := Newton(lp.A, L, x, s, rp, rd, rc) // the corrector step
ap = math.Min(1, 0.99*maxStep2(x, dx))
ad = math.Min(1, 0.99*maxStep2(s, ds))
x, y, s = step(x, ap, dx), step(y, ad, dy), step(s, ad, ds)
```

Here `maxStep` gives the largest step at most $1$, and `maxStep2` the largest step with no upper limit.

## Runs

On the diet problem of Chapter 5 in standard form, with $n = 5$ and the start $x = s = e$, $y = 0$, the duality measures are
$$ \mu_0, \dots, \mu_6 = 1, \ 0.332, \ 4.89 \cdot 10^{-3}, \ 4.89 \cdot 10^{-5}, \ 4.89 \cdot 10^{-7}, \ 4.89 \cdot 10^{-9}, \ 4.89 \cdot 10^{-11} . $$
The first two components of $x$ go from $(1, 1)$ to $(0.963, 1.940)$ and then to $(0.998, 2.0016)$, and the gap $\langle c, x \rangle - \langle b, y \rangle$ at the end is $2.6 \cdot 10^{-10}$. The multipliers $y$ come to $(1, 1, 0)$, the dual solution of Chapter 5 (`TestDiet`). From the third step on, $\mu$ falls by the factor $100$ at each step. This is the effect of the step $0.99$ to the boundary: the step is close to the affine step, which would make $\mu$ almost zero, and the factor $0.01$ remains.

On $100$ random problems with $5$ rows and $10$ columns the method takes from $8$ to $14$ steps. Its optimal values agree with those of the exact simplex method of Chapter 5 to a relative error below $10^{-8}$ (`TestRandomLPs`). @fig:ipm-counts shows how the count grows with the size.

::: figure fig:ipm-counts {fig=c4-ipm-counts width=0.8}
The mean number of steps of Mehrotra's method on $10$ random linear programs with $m$ rows and $2m$ columns, for $m = 10$, $20$, $50$, $100$, $200$ and $400$: $9.8$, $11.7$, $13.2$, $14.2$, $15.4$ and $16.5$. The grey curve $9.8 \sqrt{m/10}$ has the shape of the bound of @thm:ipm-short-step and reaches $62$ at $m = 400$.
:::

The count grows slowly, about like the logarithm of the size, far below the $\sqrt n$ of the bound. No such bound is proved for the method in the form above, and its theory needs safeguards that codes seldom use [@wright1997]. The method returns a point near the optimal face, not a vertex. When a vertex is necessary, a few pivots of the simplex method finish the work.

When N. Karmarkar published a method of this kind in 1984 [@karmarkar1984], with a bound that is polynomial in the size of the problem, the simplex method had been the standard practical method since 1947. In the following decade, primal-dual methods of the kind above became competitive with the simplex method on large problems.

::: check chk:ipm-primal-dual
For "minimize $x_1 + 2 x_2$ subject to $x_1 + x_2 = 1$, $x \ge 0$" from $x = s = e$ and $y = 0$, compute $r_p$ and $r_d$ and the affine step. Show that the full affine step lands on the solution, and find $\sigma$. What does step 7 of @alg:ipm-primal-dual then do?
:::
