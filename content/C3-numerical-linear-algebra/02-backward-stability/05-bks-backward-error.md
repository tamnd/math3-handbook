---
title: Backward errors of a linear system
---

A program returns $y$ as the solution of $Ax = b$. How good is it? The error $x - y$ is unknown, since $x$ is. But the residual $r = b - Ay$ can be computed, and it answers a different question: for which nearby data is $y$ the exact solution? This section finds the smallest such change in two ways of measuring changes. Both answers are explicit formulas in $r$.

## The normwise backward error

::: definition def:bks-normwise-backward-error (Normwise backward error) {lean="none: a definition for the analysis of rounding errors, as in A2"}
Let $A$ be $n \times n$, $b \in \mathbb{R}^n$ and $y \in \mathbb{R}^n$, and let $E$ and $f$ be a matrix and a vector of tolerances. The **normwise backward error** of $y$ is
$$ \eta_{E, f}(y) = \min \{ \varepsilon : (A + \Delta A) y = b + \Delta b , \ \lVert \Delta A \rVert \le \varepsilon \lVert E \rVert , \ \lVert \Delta b \rVert \le \varepsilon \lVert f \rVert \} . $$ {#eq:bks-eta-def}
We write $\eta(y)$ for the usual choice $E = A$ and $f = b$.
:::

The [[normwise-backward-error|normwise backward error]] measures changes of $A$ relative to $\lVert A \rVert$ and changes of $b$ relative to $\lVert b \rVert$. The choice $f = 0$ allows no change of $b$, and $E = I$ measures absolute changes of $A$. J. Rigal and J. Gaches found the formula [@rigal1967].

::: theorem thm:bks-rigal-gaches (Rigal and Gaches) {lean="none: the theorem is proved over the reals in the text; the book ties no Lean proof to it"}
Let the matrix norm be the operator norm of a vector norm, let $\lVert E \rVert \, \lVert y \rVert + \lVert f \rVert > 0$, and let $r = b - Ay$. Then
$$ \eta_{E, f}(y) = \frac{\lVert r \rVert}{\lVert E \rVert \, \lVert y \rVert + \lVert f \rVert} . $$ {#eq:bks-rigal-gaches}
:::

::: proof
The equation $(A + \Delta A) y = b + \Delta b$ is the same as $r = \Delta A \, y - \Delta b$. Let $\Delta A$ and $\Delta b$ satisfy it with the bounds of @eq:bks-eta-def. Then $\lVert r \rVert \le \lVert \Delta A \rVert \, \lVert y \rVert + \lVert \Delta b \rVert \le \varepsilon (\lVert E \rVert \, \lVert y \rVert + \lVert f \rVert)$. So $\varepsilon$ is at least the right side $\eta$ of @eq:bks-rigal-gaches.

Now we show that $\eta$ is reached. If $y = 0$, take $\Delta A = 0$ and $\Delta b = -r$. Otherwise let $z$ be a dual vector of $y$ (@def:cond-dual-norm), with $z^{\mathsf T} y = \lVert y \rVert$ and $\lVert z \rVert_D = 1$, and let $\sigma = \lVert E \rVert \, \lVert y \rVert + \lVert f \rVert$. Put
$$ \Delta A = \frac{\lVert E \rVert}{\sigma} \, r z^{\mathsf T} , \qquad \Delta b = -\frac{\lVert f \rVert}{\sigma} \, r . $$
Then $\Delta A \, y - \Delta b = (\lVert E \rVert \, \lVert y \rVert + \lVert f \rVert) r / \sigma = r$. By @lem:cond-rank-one, $\lVert \Delta A \rVert = \lVert E \rVert \, \lVert r \rVert \, \lVert z \rVert_D / \sigma = \eta \lVert E \rVert$, and $\lVert \Delta b \rVert = \eta \lVert f \rVert$.
:::

The proof gives the nearest data explicitly: a change of rank one in $A$ and a multiple of $r$ in $b$. A backward stable solver, in the normwise sense, is one that always returns $y$ with $\eta(y) \le c u$. Then @eq:cond-perturbation of Chapter 1 bounds the forward error:
$$ \frac{\lVert x - y \rVert}{\lVert x \rVert} \le \frac{2 \eta(y) \kappa(A)}{1 - \eta(y) \kappa(A)} \qquad (\eta(y) \kappa(A) < 1) . $$ {#eq:bks-eta-forward}

## The componentwise backward error

The normwise measure lets a change hit any entry of $A$, even a zero entry or a tiny one. Rounding errors do not do this: they change each entry by a small relative amount. The componentwise measure respects this.

::: definition def:bks-componentwise-backward-error (Componentwise backward error) {lean="none: a definition for the analysis of rounding errors, as in A2"}
Let $E \ge 0$ be an $n \times n$ matrix and $f \ge 0$ a vector. The **componentwise backward error** of $y$ is
$$ \omega_{E, f}(y) = \min \{ \varepsilon : (A + \Delta A) y = b + \Delta b , \ \lvert \Delta A \rvert \le \varepsilon E , \ \lvert \Delta b \rvert \le \varepsilon f \} , $$ {#eq:bks-omega-def}
or $\infty$ if no such $\varepsilon$ exists. We write $\omega(y)$ for the usual choice $E = \lvert A \rvert$ and $f = \lvert b \rvert$.
:::

With $E = \lvert A \rvert$, a zero entry of $A$ stays zero, so a sparse or structured $A$ keeps its pattern. The [[componentwise-backward-error|componentwise backward error]] has a formula as well, due to W. Oettli and W. Prager [@oettli1964].

::: theorem thm:bks-oettli-prager (Oettli and Prager) {lean="none: the theorem is proved over the reals in the text; the book ties no Lean proof to it"}
Let $r = b - Ay$. Then
$$ \omega_{E, f}(y) = \max_{i} \frac{\lvert r_i \rvert}{(E \lvert y \rvert + f)_i} , $$ {#eq:bks-oettli-prager}
where $0/0$ counts as 0, and a quotient $\xi/0$ with $\xi \ne 0$ counts as $\infty$.
:::

::: proof
As before, the condition is $r = \Delta A \, y - \Delta b$. If $\lvert \Delta A \rvert \le \varepsilon E$ and $\lvert \Delta b \rvert \le \varepsilon f$, then entry by entry
$$ \lvert r \rvert \le \lvert \Delta A \rvert \, \lvert y \rvert + \lvert \Delta b \rvert \le \varepsilon (E \lvert y \rvert + f) . $$
So $\varepsilon$ is at least each quotient in @eq:bks-oettli-prager. If one quotient is $\xi/0$ with $\xi \ne 0$, no $\varepsilon$ exists. Otherwise let $\omega$ be the maximum, let $D_1$ be the diagonal matrix with the entries $d_i = r_i/(E \lvert y \rvert + f)_i$, or $d_i = 0$ when $r_i = 0$, and let $D_2 = \operatorname{diag}(\operatorname{sign} y_j)$, so that $D_2 y = \lvert y \rvert$. Put
$$ \Delta A = D_1 E D_2 , \qquad \Delta b = -D_1 f . $$
Then $\Delta A \, y - \Delta b = D_1 (E \lvert y \rvert + f) = r$, since $d_i (E \lvert y \rvert + f)_i = r_i$ in each row. Also $\lvert \Delta A \rvert \le \lvert D_1 \rvert E \le \omega E$ and $\lvert \Delta b \rvert \le \omega f$.
:::

The partner of $\omega(y)$ is the componentwise condition number of Chapter 1. By @eq:cond-componentwise-bound with $\varepsilon = \omega(y)$,
$$ \frac{\lVert x - y \rVert_\infty}{\lVert x \rVert_\infty} \le \frac{2 \omega(y) \operatorname{cond}(A, x)}{1 - \omega(y) \operatorname{cond}(A)} \qquad (\omega(y) \operatorname{cond}(A) < 1) . $$ {#eq:bks-omega-forward}
Since $\operatorname{cond}(A, x) \le \kappa_\infty(A)$ by @eq:cond-order, a small $\omega(y)$ gives a better guarantee than a small $\eta(y)$.

## Computing the two numbers

::: algorithm alg:bks-backward-error (The backward errors of an approximate solution)
1. $r \leftarrow b - Ay$
2. $\eta \leftarrow \lVert r \rVert_\infty / (\lVert A \rVert_\infty \lVert y \rVert_\infty + \lVert b \rVert_\infty)$
3. $w \leftarrow \lvert A \rvert \, \lvert y \rvert + \lvert b \rvert$
4. $\omega \leftarrow \max_i \lvert r_i \rvert / w_i$, with $0/0 = 0$ and $\xi/0 = \infty$
5. return $\eta$ and $\omega$
:::

The functions `NormwiseBackwardError` and `ComponentwiseBackwardError` of the package `fpa` do lines 1 and 2, and lines 1, 3 and 4.

```go file=examples/C3/fpa/fpa.go region=eta
r := Residual(A, y, b)
return mat.NormInfVec(r) / (A.NormInf()*mat.NormInfVec(y) + mat.NormInfVec(b))
```

```go file=examples/C3/fpa/fpa.go region=omega
r := Residual(A, y, b)
ay := make([]float64, len(y))
for j, v := range y {
    ay[j] = math.Abs(v)
}
den := A.Abs().MulVec(ay)
w := 0.0
for i := range r {
    d := den[i] + math.Abs(b[i])
    switch {
    case r[i] == 0:
    case d == 0:
        return math.Inf(1)
    default:
        w = math.Max(w, math.Abs(r[i])/d)
    }
}
return w
```

The residual is computed in floating point, so it has an error of about $\gamma_{n + 1} (\lvert A \rvert \, \lvert y \rvert + \lvert b \rvert)$ by @prop:bks-dot-order, since each $r_i$ is an inner product of length $n + 1$. Hence for modest $n$ values of $\omega$ near $u$ are only accurate to their order of magnitude. That is enough for a test.

Example: let $A$ have the rows $(1, 2)$ and $(3, 4)$, let $b = (3, 7)$, so that $x = (1, 1)$, and let $y = (1.01, 0.99)$. Then $Ay = (2.99, 6.99)$ and $r = (0.01, 0.01)$. In the $\infty$-norm $\lVert A \rVert_\infty = 7$, so $\eta(y) = 0.01/(7 \cdot 1.01 + 7) = 0.01/14.07 \approx 7.11 \cdot 10^{-4}$. The vector $\lvert A \rvert \, \lvert y \rvert + \lvert b \rvert$ is $(5.99, 13.99)$, so $\omega(y) = 0.01/5.99 \approx 1.67 \cdot 10^{-3}$. The test `TestBackwardErrors` computes both values. The forward error $\lVert x - y \rVert_\infty / \lVert x \rVert_\infty = 0.01$ is within the bound @eq:bks-eta-forward with $\kappa_\infty(A) = 21$.

## A badly scaled system

Gaussian elimination with partial pivoting has a small normwise backward error in practice, but its componentwise backward error can be large. Take
$$ A = \begin{bmatrix} 1 & 1 & \frac12 \\ 1 & e & e \\ \frac12 & e & 2e \end{bmatrix} , \qquad x = (e, 1, 1) , \qquad b = Ax , $$ {#eq:bks-eps-family}
with $e = 10^{-k}$. The last two rows are tiny except in the first column, and elimination mixes them with it. @fig:bks-oettli-prager shows the result: $\eta(y) \le 0.4 u$ for all $k$, while $\omega(y)$ grows like $u/e$. One step of iterative refinement (@def:dls-refinement), in the same precision, brings $\omega$ back to about $u$ for $k \le 8$.

::: figure fig:bks-oettli-prager {fig=c3-bks-oettli-prager width=0.95}
The backward errors of the solution of @eq:bks-eps-family computed by elimination with partial pivoting in double precision, against $e = 10^{-k}$. The normwise $\eta$ stays below $u$. The componentwise $\omega$ rises roughly along the line $u/e$ and reaches $3.8 \cdot 10^{12} u$ at $e = 10^{-14}$. After one step of refinement $\omega$ is about $u$ for $e \ge 10^{-8}$ and grows for smaller $e$.
:::

The test `TestBackwardErrors` records the values: $\omega = 149u$ for $e = 10^{-3}$, $7.54 \cdot 10^6 u$ for $e = 10^{-8}$ and $3.76 \cdot 10^{12} u$ for $e = 10^{-14}$, while $\eta \le 0.394 u$. After one refinement, $\omega \le 0.993 u$ for $e \ge 10^{-8}$. For smaller $e$ one step is no longer enough, and Chapter 3 studies when refinement converges. So a small residual in norm does not prove a small componentwise backward error. The test for a computed answer should match the errors in the data: $\eta$ when the data are known up to a norm, $\omega$ when each entry is known to a relative accuracy.

::: check chk:bks-backward-error
1. For the $2 \times 2$ example, find the $\Delta A$ and $\Delta b$ of the proof of @thm:bks-oettli-prager, and check that $(A + \Delta A) y = b + \Delta b$.
2. Show that $\eta_{A, 0}(y) \ge \eta_{A, b}(y)$ and $\omega(y) \ge \eta(y)$ in the $\infty$-norm. When is $\omega(y) = \infty$?
3. A solver returns $y$ with $\omega(y) = 2u$ for a matrix with $\operatorname{cond}(A, x) = 100$ and $\kappa_\infty(A) = 10^{12}$. What can you say about the error of $y$ in double precision?
:::
