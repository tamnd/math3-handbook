---
title: The canonical height
---

The naive height satisfies $h(2P) \approx 4h(P)$ only up to a bounded error. Néron and Tate removed the error by a limit. The result is a height that doubles exactly like a square and does not depend on the model.

## The limit

Let $E$ be an elliptic curve over $\mathbb{Q}$ in the form @eq:mord-integral. Parts (b) and (c) of @thm:mord-height-lemmas give a constant $c_E = \max(\kappa, \kappa'')$ with
$$ |h(2P) - 4h(P)| \leq c_E \quad \text{for all } P \in E(\mathbb{Q}) . $$ {#eq:mord-double-error}
On any other Weierstrass model with rational coefficients the naive height differs from this one by a bounded amount, as shown before @lem:mord-shape. So @eq:mord-double-error holds on every model, with a constant $c_E$ that depends on the model.

::: definition def:mord-canonical (Canonical height)
Let $E$ be an elliptic curve over $\mathbb{Q}$ with the naive height $h$ of a Weierstrass model. The **canonical height** of $P \in E(\mathbb{Q})$ is
$$ \hat{h}(P) = \lim_{n \to \infty} \frac{h(2^nP)}{4^n} . $$
:::

It is also called the Néron-Tate height. Two models give naive heights that differ by a bounded amount, and division by $4^n$ removes it. So $\hat{h}$ depends only on the curve up to isomorphism over $\mathbb{Q}$.

::: proposition prop:mord-canonical-quadratic (The canonical height is a quadratic form)
Let $E$ be an elliptic curve over $\mathbb{Q}$, with $c_E$ as in @eq:mord-double-error.

(a) The limit $\hat{h}(P)$ exists for every $P$, and $|\hat{h}(P) - h(P)| \leq c_E/3$.

(b) $\hat{h}(2P) = 4\hat{h}(P)$, $\hat{h}(-P) = \hat{h}(P)$ and $\hat{h}(P) \geq 0$.

(c) $\hat{h}(P) = 0$ exactly when $P$ has finite order.

(d) $\hat{h}(P + Q) + \hat{h}(P - Q) = 2\hat{h}(P) + 2\hat{h}(Q)$ for all $P, Q$. So $\hat{h}(nP) = n^2\hat{h}(P)$ for every integer $n$, and $\langle P, Q \rangle = \hat{h}(P + Q) - \hat{h}(P) - \hat{h}(Q)$ is bilinear.
:::

::: proof
*Part (a).* Put $a_n = h(2^nP)/4^n$. Apply @eq:mord-double-error to $2^nP$ and divide by $4^{n+1}$:
$$ |a_{n+1} - a_n| \leq \frac{c_E}{4^{n+1}} . $$
For $m > n$ the sum of these steps gives $|a_m - a_n| \leq c_E(4^{-n-1} + 4^{-n-2} + \dots) = c_E/(3 \cdot 4^n)$. So $(a_n)$ is a Cauchy sequence and converges. With $n = 0$ and $m \to \infty$ we get $|\hat{h}(P) - h(P)| \leq c_E/3$.

*Part (b).* The sequence for $2P$ is $h(2^{n+1}P)/4^n = 4a_{n+1}$, so $\hat{h}(2P) = 4\hat{h}(P)$. The points $2^nP$ and $-2^nP$ have the same $x$, so $\hat{h}(-P) = \hat{h}(P)$. Each $a_n \geq 0$, so $\hat{h}(P) \geq 0$.

*Part (c).* If $P$ has finite order, the points $2^nP$ form a finite set, so $h(2^nP)$ is bounded and $\hat{h}(P) = 0$. Conversely, let $\hat{h}(P) = 0$. By (b), $\hat{h}(2^kP) = 0$ for every $k$, and by (a), $h(2^kP) \leq c_E/3$. Only finitely many points have height at most $c_E/3$, by @prop:mord-finite-height applied to $x$. So $2^jP = 2^kP$ for some $j < k$, and $P$ has finite order.

*Part (d).* This needs an approximate parallelogram law for the naive height: $h(P + Q) + h(P - Q) - 2h(P) - 2h(Q)$ is bounded. Its proof counts digits as in @thm:mord-height-lemmas, in the formulas for $x(P + Q) + x(P - Q)$ and $x(P + Q)\,x(P - Q)$ in terms of $x(P)$ and $x(Q)$. We omit it and refer to [@silverman2009, Section VIII.9]. Granting the law, replace $P$ and $Q$ by $2^nP$ and $2^nQ$, divide by $4^n$ and let $n \to \infty$. The bounded error vanishes, and the exact law follows. Induction on $n$ with $Q = P$ gives $\hat{h}(nP) = n^2\hat{h}(P)$. Bilinearity of the pairing follows from the exact law by an algebraic argument given in the same source.
:::

By (d), $\hat{h}$ extends to a positive semidefinite quadratic form on $E(\mathbb{Q}) \otimes \mathbb{R} \cong \mathbb{R}^r$. It is in fact positive definite there, a further result that we do not prove [@silverman2009, Section VIII.9]. If $P_1, \dots, P_r$ generate $E(\mathbb{Q})$ modulo torsion, the determinant of the matrix $(\tfrac12\langle P_i, P_j \rangle)$ is the *regulator* of $E$. The factor $\tfrac12$ makes the diagonal entries $\hat{h}(P_i)$, so for 37a the regulator is $0.0511$. It measures the volume of the lattice of rational points, and it enters the conjecture of Birch and Swinnerton-Dyer.

Some books halve the naive height, since $x$ has degree 2 as a function on $E$. Their canonical height is half of ours, $0.0256$ for the curve of conductor 37.

## Computing the limit

The sequence $h(2^nP)/4^n$ needs only doubling. In exact arithmetic the digits of $2^nP$ grow like $4^n$, so at $n = 12$ the numerator has about 372 000 digits. Two devices keep the work small. Only the $x$-coordinate is needed, and the quartic forms of @eq:mord-phi-psi double it. For the long Weierstrass form, substituting $X = 4x$ into @eq:mord-phi-psi gives $x(2P) = \Phi(x, 1)/\Psi(x, 1)$ with
$$ \Phi = X^4 - b_4X^2Z^2 - 2b_6XZ^3 - b_8Z^4 , \qquad \Psi = 4X^3Z + b_2X^2Z^2 + 2b_4XZ^3 + b_6Z^4 . $$
Second, the common factor of $\Phi(X, Z)$ and $\Psi(X, Z)$ divides the determinant $R$ of their Sylvester matrix, by @eq:mord-sylvester. So the greatest common divisor is taken with the small number $R$, never with the two huge values.

::: algorithm alg:mord-canonical (The canonical height by doubling)
Input: integers $a_1, \dots, a_6$ of a Weierstrass equation, a point $P \neq O$, and a count $n$ of steps.
1. compute $\Phi$, $\Psi$ from $b_2, b_4, b_6, b_8$, and the determinant $R$
2. $X/Z \gets x(P)$ in lowest terms, with $Z > 0$
3. for $k = 0, \dots, n$:
4. record $\log\max(|X|, Z)/4^k$; if $Z = 0$, record 0 from now on
5. $(X, Z) \gets (\Phi(X, Z), \Psi(X, Z))$, divided by its common factor with $R$
6. return the recorded values
:::

The value at step $k$ is within $c_E/(3 \cdot 4^k)$ of $\hat{h}(P)$, by the proof of (a).

```go file=examples/T4/height/canonical.go region=canonical
// Canonical lists h(2^k P)/4^k for k = 0, ..., n. These tend to the
// canonical height of P, and the error at step k is at most c_E/(3 * 4^k).
func Canonical(E *ellcurve.Curve[*big.Rat], P ellcurve.Point[*big.Rat], n int) ([]float64, error) {
    f, err := Duplication(E)
    if err != nil || !E.OnCurve(P) {
        return nil, ErrNotIntegral
    }
    out := make([]float64, 0, n+1)
    if P.Inf {
        return append(out, make([]float64, n+1)...), nil
    }
    R := f.Resultant()
    X, Z := new(big.Int).Set(P.X.Num()), new(big.Int).Set(P.X.Denom())
    scale := 1.0
    for k := 0; k <= n; k++ {
        if Z.Sign() == 0 { // 2^k P = O, so P has finite order
            out = append(out, 0)
            continue
        }
        h := LogAbs(Z)
        if X.Sign() != 0 && X.CmpAbs(Z) > 0 {
            h = LogAbs(X)
        }
        out = append(out, h/scale)
        X, Z = f.DoubleX(X, Z, R)
        scale *= 4
    }
    return out, nil
}
```

::: example ex:mord-canonical-37a (The canonical height on the curve of conductor 37)
For $y^2 + y = x^3 - x$ the quantities are $b_2 = 0$, $b_4 = -2$, $b_6 = 1$ and $b_8 = -1$, so $\Phi = X^4 + 2X^2Z^2 - 2XZ^3 + Z^4$ and $\Psi = 4X^3Z - 4XZ^3 + Z^4$. Their determinant is $R = 1369 = 37^2 = \Delta^2$. For $P = (0, 0)$ the values $h(2^nP)/4^n$ are as follows, rounded to six places.

| $n$ | 0 | 1 | 2 | 3 | 4 | 6 | 8 | 10 | 12 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $h(2^nP)/4^n$ | 0 | 0 | 0.043322 | 0.050295 | 0.051101 | 0.051101 | 0.051111 | 0.051111 | 0.051111 |

So $\hat{h}(P) = 0.051111$ to six places, and more digits give $0.0511114082$.
:::

The convergence is uneven. The values stay near $0.051101$ for three steps and then move up to $0.051111$ (@fig:mord-canonical). Each step adds the error term of @eq:mord-double-error divided by $4^{n+1}$.

::: figure fig:mord-canonical {fig=t4-mord-canonical width=0.85}
The values $h(2^nP)/4^n$ for $P = (0, 0)$ on $y^2 + y = x^3 - x$ and $0 \le n \le 12$, against the limit $\hat{h}(P) = 0.0511114$. From $n = 4$ on, every value lies within $1.1 \times 10^{-5}$ of the limit.
:::

Part (d) explains the parabola of @fig:mord-height-growth: $h(nP) = \hat{h}(nP) + O(1) = 0.0511\,n^2 + O(1)$, with the error bounded by $c_E/3$.

::: check chk:mord-canonical
1. Use @prop:mord-canonical-quadratic and the table to find $\hat{h}(2P)$ and $\hat{h}(3P)$ on the curve of conductor 37.
2. Let $T$ be a point of order 2. Show $\hat{h}(T) = 0$ with part (b) and no other part.
3. If the naive height is halved, what happens to the value $0.0511$?
:::
