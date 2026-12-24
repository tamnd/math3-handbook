---
title: Formulas for the Lie derivative
---

The definition of the Lie derivative needs the flow, and flows are hard to compute. This section gives rules that compute $\mathcal{L}_X$ from the field $X$ only, through derivatives and brackets. It ends with the property that makes the Lie derivative useful: a tensor field does not change along the flow exactly when its Lie derivative is $0$.

## The product rule

::: proposition prop:tlie-product-rule (The product rule) {lean="none: the statement uses the Lie derivative, which this library has not defined yet"}
Let $X$ be a smooth vector field on $M$, let $f$ be a smooth function, and let $A$ and $B$ be smooth covariant tensor fields, with $A$ of order $k$.

1. $\mathcal{L}_X(fA) = (Xf) \, A + f \, \mathcal{L}_X A$.
2. $\mathcal{L}_X(A \otimes B) = (\mathcal{L}_X A) \otimes B + A \otimes (\mathcal{L}_X B)$.
3. For smooth vector fields $Y_1, \dots, Y_k$,
$$ X\big( A(Y_1, \dots, Y_k) \big) = (\mathcal{L}_X A)(Y_1, \dots, Y_k) + \sum_{i=1}^k A(Y_1, \dots, [X, Y_i], \dots, Y_k) . $$ {#eq:tlie-lie-formula}
:::

::: proof
Fix $p$. All the pullbacks below are taken at $p$, for small $t$, and they are smooth in $t$. The derivative of a product that is bilinear or multilinear follows the product rule of calculus, in each finite dimensional space.

1. $(\theta_t^*(fA))_p = f(\theta_t(p)) \, (\theta_t^*A)_p$. The derivative at $t = 0$ is $(Xf)(p) A_p + f(p) (\mathcal{L}_X A)_p$, by @eq:tlie-lie-function.
2. $(\theta_t^*(A \otimes B))_p = (\theta_t^*A)_p \otimes (\theta_t^*B)_p$, by @eq:tlie-pullback-tensor, and $\otimes$ is bilinear.
3. Put $q = \theta_t(p)$. By the definition of $\theta_t^*Y_i$, $d(\theta_t)_p \, (\theta_t^*Y_i)_p = Y_{i, q}$. So
$$ A(Y_1, \dots, Y_k)(\theta_t(p)) = A_q\big( d(\theta_t)_p (\theta_t^*Y_1)_p, \dots \big) = (\theta_t^*A)_p\big( (\theta_t^*Y_1)_p, \dots, (\theta_t^*Y_k)_p \big) . $$
The left side has the derivative $X_p(A(Y_1, \dots, Y_k))$ at $t = 0$. The right side is multilinear in $k + 1$ arguments that depend on $t$. Its derivative is $(\mathcal{L}_X A)_p(Y_1, \dots, Y_k) + \sum_i A_p(\dots, (\mathcal{L}_X Y_i)_p, \dots)$. By @thm:tlie-lie-bracket, $\mathcal{L}_X Y_i = [X, Y_i]$.
:::

Read from right to left, @eq:tlie-lie-formula computes $\mathcal{L}_X A$ with brackets only:
$$ (\mathcal{L}_X A)(Y_1, \dots, Y_k) = X\big( A(Y_1, \dots, Y_k) \big) - \sum_{i=1}^k A(Y_1, \dots, [X, Y_i], \dots, Y_k) . $$
Each vector at $p$ is the value of a smooth vector field, by a bump function as in @sec:tlie-tensor-bundles. So this formula determines $(\mathcal{L}_X A)_p$, and many books take it as the definition. For a covector field it reads $(\mathcal{L}_X \omega)(Y) = X(\omega(Y)) - \omega([X, Y])$.

::: proposition prop:tlie-lie-d (The Lie derivative commutes with d) {lean="none: the statement uses the Lie derivative, which this library has not defined yet"}
For a smooth function $f$ and a smooth vector field $X$, $\mathcal{L}_X(df) = d(\mathcal{L}_X f) = d(Xf)$. In particular, in a chart, $\mathcal{L}_X(dx^i) = dX^i$.
:::

::: proof
For each smooth field $Y$, @eq:tlie-lie-formula gives
$$ (\mathcal{L}_X df)(Y) = X(df(Y)) - df([X, Y]) = X(Yf) - \big( X(Yf) - Y(Xf) \big) = Y(Xf) = d(Xf)(Y) . $$
So $\mathcal{L}_X df$ and $d(Xf)$ agree on each field, and so on each vector. For $f = x^i$ on the chart, $Xx^i = X^i$.
:::

There is a second proof. By @eq:tlie-pullback-rules, $\theta_t^*(df) = d(f \circ \theta_t)$, and the derivative in $t$ at $0$ commutes with the derivatives in the chart.

The product rule and @prop:tlie-lie-d give the formula @eq:tlie-lie-2-tensor again, now without the expansion of the flow. Write $A = \sum_{i, j} A_{ij} \, dx^i \otimes dx^j$. By items 1 and 2,
$$ \mathcal{L}_X A = \sum_{i, j} \Big( (XA_{ij}) \, dx^i \otimes dx^j + A_{ij} \, dX^i \otimes dx^j + A_{ij} \, dx^i \otimes dX^j \Big) . $$
Put $dX^i = \sum_k (\partial X^i/\partial x^k) \, dx^k$ and collect the coefficient of $dx^k \otimes dx^l$. The result is $XA_{kl} + \sum_i A_{il} \, \partial_k X^i + \sum_j A_{kj} \, \partial_l X^j$, which is @eq:tlie-lie-2-tensor.

## Computing the Lie derivative of a metric

The formula and the flow give two ways to compute $\mathcal{L}_X g$, and a program can compare them.

::: algorithm alg:tlie-lie-derivative (The Lie derivative of a metric)
Input: the components $g_{ij}$ of a metric and a field $X$ in a chart, as functions of $\mathbf{x}$. Also a point $\mathbf{x}$, a step $h$ for differences, and a time $t$ with a count $m$ of steps for the flow.

1. Formula. Compute $\partial_k g_{ij}(\mathbf{x})$ and $\partial_i X^k(\mathbf{x})$ by central differences with the step $h$, and put them into @eq:tlie-lie-2-tensor.
2. Flow. For $s = t$ and $s = -t$: compute $\theta_s(\mathbf{x})$ and $\theta_s(\mathbf{x} \pm h\mathbf{e}_i)$ by @alg:vff-flow with $m$ steps; form the matrix $J$ with the columns $(\theta_s(\mathbf{x} + h\mathbf{e}_i) - \theta_s(\mathbf{x} - h\mathbf{e}_i))/(2h)$; put $P_s = J^{\mathsf T} G(\theta_s(\mathbf{x})) J$. Return $(P_t - P_{-t})/(2t)$.

Output: two approximations of the matrix of $(\mathcal{L}_X g)(\mathbf{x})$. The first has the error $O(h^2)$, and the second has the error $O(t^2 + h^2/t)$, with the error of the flow.
:::

```go file=examples/G4/metric/metric.go region=lie
// partial returns the derivative of the function f along the i-th coordinate at x, by a central difference with the
// step h.
func partial(f func(x []float64) float64, x []float64, i int, h float64) float64 {
    xp := append([]float64(nil), x...)
    xm := append([]float64(nil), x...)
    xp[i] += h
    xm[i] -= h
    return (f(xp) - f(xm)) / (2 * h)
}

// LieFormula returns the matrix of L_X g at x from the formula
// (L_X g)_ij = X^k d_k g_ij + g_kj d_i X^k + g_ik d_j X^k,
// with the derivatives of g and X by central differences with the step h.
func LieFormula(g Metric, X flow.Field, x []float64, h float64) [][]float64 {
    n := len(x)
    G, V := g(x), X(x)
    dX := make([][]float64, n) // dX[k][i] = d_i X^k
    for k := 0; k < n; k++ {
        dX[k] = make([]float64, n)
        for i := 0; i < n; i++ {
            dX[k][i] = partial(func(y []float64) float64 { return X(y)[k] }, x, i, h)
        }
    }
    L := make([][]float64, n)
    for i := 0; i < n; i++ {
        L[i] = make([]float64, n)
        for j := 0; j < n; j++ {
            s := 0.0
            for k := 0; k < n; k++ {
                s += V[k] * partial(func(y []float64) float64 { return g(y)[i][j] }, x, k, h)
                s += G[k][j]*dX[k][i] + G[i][k]*dX[k][j]
            }
            L[i][j] = s
        }
    }
    return L
}

// Pullback returns the matrix of (theta_t^* g)_x = J^T g(theta_t(x)) J, where theta_t is the flow of X computed by
// flow.Flow with m steps and J is its Jacobian matrix at x by central differences with the step h.
func Pullback(g Metric, X flow.Field, x []float64, t, h float64, m int) [][]float64 {
    n := len(x)
    J := make([][]float64, n) // J[k][i] = d_i theta^k
    for k := range J {
        J[k] = make([]float64, n)
    }
    for i := 0; i < n; i++ {
        xp := append([]float64(nil), x...)
        xm := append([]float64(nil), x...)
        xp[i] += h
        xm[i] -= h
        p, q := flow.Flow(X, xp, t, m), flow.Flow(X, xm, t, m)
        for k := 0; k < n; k++ {
            J[k][i] = (p[k] - q[k]) / (2 * h)
        }
    }
    G := g(flow.Flow(X, x, t, m))
    P := make([][]float64, n)
    for i := 0; i < n; i++ {
        P[i] = make([]float64, n)
        for j := 0; j < n; j++ {
            s := 0.0
            for k := 0; k < n; k++ {
                for l := 0; l < n; l++ {
                    s += J[k][i] * G[k][l] * J[l][j]
                }
            }
            P[i][j] = s
        }
    }
    return P
}

// LieFlow returns the matrix of L_X g at x from the flow: the central difference
// (theta_t^* g - theta_{-t}^* g) / (2t), which differs from L_X g by O(t^2).
func LieFlow(g Metric, X flow.Field, x []float64, t, h float64, m int) [][]float64 {
    P, Q := Pullback(g, X, x, t, h, m), Pullback(g, X, x, -t, h, m)
    L := make([][]float64, len(x))
    for i := range L {
        L[i] = make([]float64, len(x))
        for j := range L {
            L[i][j] = (P[i][j] - Q[i][j]) / (2 * t)
        }
    }
    return L
}
```

The package `examples/G4/flow` of Chapter 5 provides the flow. The tests check the rotation fields $L_x$, $L_y$ and $L_z$ of $S^2$ in the stereographic chart, which are $uv \, \partial_u + \frac{1}{2}(1 - u^2 + v^2) \, \partial_v$, $\frac{1}{2}(v^2 - u^2 - 1) \, \partial_u - uv \, \partial_v$ and $-v \, \partial_u + u \, \partial_v$. On a grid of $[-2, 2]^2$ the largest entry of $\mathcal{L}_X g$ is about $3 \times 10^{-10}$ by the formula and $2 \times 10^{-8}$ by the flow, for $X = L_x$. For the scaling field both give the value $8(1 - u^2 - v^2)/D^3$ of @sec:tlie-lie-derivative, up to these errors. On the torus of revolution, $\partial_u$ gives $0$, and $\partial_v$ gives $\mathcal{L}_{\partial_v} g = -2b\sin v \, (a + b\cos v) \, du^2$. A test also shows the order of the flow method: for $t = 0.1$, $0.05$ and $0.025$ the errors are about $0.13$, $0.034$ and $0.0085$, so they fall by the factor $4$.

## Invariant tensor fields

The Lie derivative is the derivative of $\theta_t^*A$ at $t = 0$. The group law of the flow gives the derivative at every time.

::: lemma lem:tlie-flow-derivative (The derivative along the flow) {lean="none: the statement uses the Lie derivative, which this library has not defined yet"}
Let $A$ be a smooth covariant tensor field and $X$ a smooth vector field with the flow $\theta \colon \mathcal{D} \to M$. For $(t, p) \in \mathcal{D}$,
$$ \frac{d}{dt} (\theta_t^* A)_p = \big( \theta_t^* (\mathcal{L}_X A) \big)_p . $$ {#eq:tlie-flow-derivative}
:::

::: proof
Let $q = \theta_t(p)$. For small $s$, $\theta_{t + s} = \theta_s \circ \theta_t$ near $p$ by the group law, so $\theta_{t + s}^* = \theta_t^* \theta_s^*$, and
$$ (\theta_{t + s}^* A)_p(v_1, \dots, v_k) = (\theta_s^* A)_q\big( d(\theta_t)_p v_1, \dots, d(\theta_t)_p v_k \big) . $$
The map $B \mapsto B(d(\theta_t)_p \, \cdot, \dots)$ from $T^k(T_q^*M)$ to $T^k(T_p^*M)$ is linear and does not depend on $s$. So the derivative in $s$ at $0$ is $(\mathcal{L}_X A)_q(d(\theta_t)_p v_1, \dots) = (\theta_t^*(\mathcal{L}_X A))_p(v_1, \dots, v_k)$.
:::

A tensor field $A$ is invariant under the flow of $X$ when $\theta_t^* A = A$ on the domain of $\theta_t$, for all $t$.

::: theorem thm:tlie-invariance (Invariant tensor fields) {lean="none: the statement uses the Lie derivative, which this library has not defined yet"}
Let $X$ be a smooth vector field and $A$ a smooth covariant tensor field on $M$. Then $A$ is invariant under the flow of $X$ if and only if $\mathcal{L}_X A = 0$.
:::

::: proof
If $\theta_t^*A = A$ for all $t$, the derivative at $t = 0$ is $0$. Conversely, let $\mathcal{L}_X A = 0$, and fix $p$. The times $t$ with $(t, p) \in \mathcal{D}$ form an open interval $J$ that contains $0$. By @eq:tlie-flow-derivative, the curve $t \mapsto (\theta_t^* A)_p$ in the vector space $T^k(T_p^*M)$ has the derivative $0$ on $J$. So it is constant, and $(\theta_t^* A)_p = (\theta_0^* A)_p = A_p$.
:::

The same proof works for vector fields, with $\mathcal{L}_X Y = [X, Y]$. A field $Y$ is invariant under the flow of $X$ exactly when $[X, Y] = 0$, which is @thm:vff-commuting-flows in another form. For a function, the theorem says that $f$ is constant along the integral curves of $X$ exactly when $Xf = 0$. For a metric $g$, it says that the flow consists of isometries exactly when $\mathcal{L}_X g = 0$. These fields are the subject of the next section.

::: check chk:tlie-formulas
1. Use the product rule to compute $\mathcal{L}_X(x \, dy)$ for the rotation field $X = -y \, \partial_x + x \, \partial_y$ on $\mathbb{R}^2$.
2. Let $Xf = 0$. Show that $\mathcal{L}_X(df) = 0$. Is the converse true?
3. Use @eq:tlie-lie-2-tensor to compute $\mathcal{L}_X(dx^2 + dy^2)$ for $X = x \, \partial_x$ on $\mathbb{R}^2$. Is the flow of $X$ made of isometries?
:::
